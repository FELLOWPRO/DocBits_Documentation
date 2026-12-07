# Mapowanie pól ZUGFeRD + Swiss QR Code

## Przegląd

Wiele szwajcarskich faktur to pliki PDF zawierające zarówno dane ZUGFeRD XML, jak i Swiss QR Code. DocBits odczytuje oba źródła i łączy je tak, aby dane płatności, takie jak IBAN, kwota i referencja płatnicza, były kompletne, nawet gdy XML pozostawia pole puste. Wartości z XML nigdy nie są nadpisywane.

Ta strona pomaga zrozumieć, które źródło wypełnia które pole, oraz co sprawdzić, gdy brakuje pola płatności lub pochodzi ono z nieoczekiwanego źródła.

## Wymagania wstępne

* Włącz **Ustawienia → Przetwarzanie dokumentów → Moduł → Bar-Code / QR Code Extraction**. Bez tego DocBits nie odczytuje kodu QR i używany jest tylko ZUGFeRD XML. Zob. [Bar-Code / QR Code Extraction](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* Faktura musi być plikiem PDF z osadzonym ZUGFeRD XML i szwajcarskim kodem QR Bill. Informacje o samym kodzie QR znajdziesz w [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Jak to działa

1. **Ekstrakcja ZUGFeRD XML:** DocBits najpierw wyodrębnia pola z osadzonego ZUGFeRD XML.
2. **Wykrywanie Swiss QR Code:** Usługa barcode wykrywa i parsuje kod Swiss QR.
3. **Scalanie:** Puste pola są wypełniane danymi ze Swiss QR. Pola, które mają już wartość, są zachowywane.
4. **Możliwość prześledzenia:** Pełne dane kodu QR są zapisywane wraz z dokumentem w `qr_code_data`, dzięki czemu możesz sprawdzić, skąd pochodzi wartość.

## Tabela mapowania pól

### Mapowanie Swiss QR Code → pola DocBits

| Pole Swiss QR | Pole DocBits | Opis |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN wierzyciela (np. CH9300762011...) |
| Amount | `total_amount` | Kwota płatności (np. 1234.56) |
| Currency | `currency` | Kod waluty (CHF lub EUR) |
| Reference | `payment_reference` / `esr_reference` | Referencja QR lub numer ESR |
| Creditor.Name | `supplier_name` | Nazwa firmy dostawcy |
| Creditor.AddressLine1 | `supplier_address` | Adres (ulica) |
| Creditor.PostalCode | `supplier_plz` | Kod pocztowy |
| Creditor.City | `supplier_city` | Miasto |
| Creditor.Country | `supplier_country` | Kod kraju (CH) |
| Debtor.Name | `company_name` | Nazwa firmy odbiorcy |
| Debtor.AddressLine1 | `company_street` | Adres odbiorcy (ulica) |
| Debtor.PostalCode | `company_plz` | Kod pocztowy odbiorcy |
| Debtor.City | `company_city` | Miasto odbiorcy |

## Przykład: przykładowa faktura

### Dokument wejściowy

*   **PDF**: faktura z osadzonym ZUGFeRD 1.0 XML + kodem kreskowym Swiss QR Code

### Dane wyodrębnione ze Swiss QR Code

<details>

<summary>Pokaż wyodrębnione dane QR (techniczne)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Wyniki ekstrakcji pól

Kolumna **Metoda** pokazuje, w jaki sposób uzyskano każdą wartość (zob. kody poniżej).

| Pole | Wartość | Źródło | Metoda |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Kody metod ekstrakcji

Każde wyodrębnione pole zapisuje, w jaki sposób uzyskano jego wartość:

| Kod metody | Opis |
| :--- | :--- |
| **ED** | Dokument elektroniczny: wartość pochodzi z ustrukturyzowanego XML (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | Wartość pochodzi z kodu Swiss QR. |
| **OCR** | Wartość została odczytana z wydrukowanej strony przez rozpoznawanie tekstu. |
| **ML** | Wartość została znaleziona przez ekstrakcję opartą na uczeniu maszynowym. |

## Priorytet scalania

1.  **ZUGFeRD XML** ma najwyższy priorytet (dane strukturalne, wiarygodne)
2.  **Swiss QR Code** wypełnia puste pola (gwarantowana dokładność danych płatniczych)
3.  **OCR/ML** używane dla pól niewystępujących w źródłach elektronicznych

## Obsługiwane warianty Swiss QR Code

*   Format Swiss QR Bill (ISO 20022)
*   Format QR-IBAN (zaczyna się od 30, 31)
*   Standardowy format IBAN
*   Z referencją strukturalną (QRR, SCOR) lub bez niej

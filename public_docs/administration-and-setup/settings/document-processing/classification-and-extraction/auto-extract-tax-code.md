# Automatyczny odczyt kodu podatkowego

Gdy to ustawienie jest włączone, DocBits automatycznie wypełnia pole kodu podatkowego na ekranie walidacji, dzięki czemu osoby weryfikujące nie muszą wybierać go dla każdej faktury. Kod jest wyznaczany na podstawie typu dokumentu (faktura kosztowa lub faktura zamówienia), tego, czy faktura pokazuje kwotę podatku, stawki podatku oraz kraju dostawcy w porównaniu z krajem Twojej firmy.

## Warunki wstępne

* Dla typu dokumentu skonfigurowano **pole kodu podatkowego**. Bez niego nie ma czego wypełniać.
* Kody podatkowe w Twoim ERP odpowiadają kodom z poniższej tabeli. Tabela pokazuje kody używane przez logikę automatyczną; przed poleganiem na wyniku sprawdź je względem własnej konfiguracji.

## Gdzie to włączyć

1. Przejdź do **Settings → Document Processing → Classification and Extraction** (grupa na pasku bocznym **Document Processing**).
2. Na zakładce **General** rozwiń **Extraction** i włącz **Auto extract tax code**.

<figure><img src="../../../../.gitbook/assets/s150-auto_extract_tax_code_1.png" alt="Sekcja Extraction w ustawieniach Classification and Extraction z przełącznikiem Auto extract tax code"><figcaption><p>Przełącznik <strong>Auto extract tax code</strong> w ustawieniach Extraction.</p></figcaption></figure>

## Jak wyznaczany jest kod podatkowy

* **Faktura kosztowa** to faktura bez numeru PO. **Faktura zamówienia** to faktura z numerem PO.
* Kraj dostawcy jest brany z dwóch pierwszych znaków numeru podatkowego lub z kraju adresu dostawcy.
* „Kraj firmy” to kraj Twojej własnej firmy; „kraj UE” i „kraj spoza UE” są sprawdzane względem tabeli krajów w ERP.
* Wartość tekstowa („LD”, „ED”, „ID”, „IG”) jest łączona ze stawką podatku, zaokrągloną do najwyższej wartości bezwzględnej na fakturze.

| Typ faktury | Kwota podatku na fakturze | Kraj dostawcy | Kod podatkowy | Wartość tekstowa |
| --- | --- | --- | --- | --- |
| Faktura kosztowa | Tak | Kraj firmy | NAGDH | LD + % |
| Faktura kosztowa | Nie | Kraj firmy | NAGD0 | LD + % |
| Faktura kosztowa | Nie | Inny kraj UE | EUDH | ED 0 % |
| Faktura kosztowa | Nie | Kraj spoza UE | IMGD | ID 0 % |
| Faktura zamówienia | Tak | Kraj firmy | NAHGH | IG + % |
| Faktura zamówienia | Nie | Kraj firmy | NAHG0 | IG + % |
| Faktura zamówienia | Tak | Inny kraj UE | EUGH | ED 0 % |
| Faktura zamówienia | Tak | Kraj spoza UE | IMHG | IG 0 % |

{% hint style="info" %}
Powyższe kody to te, których używa logika automatyczna. To, czy można je zmieniać dla organizacji, nie jest tu opisane; jeśli Twoje ERP używa innych kodów podatkowych, skontaktuj się z pomocą techniczną.
{% endhint %}

Osoby weryfikujące nadal mogą zmienić kod podatkowy na ekranie walidacji przed zatwierdzeniem dokumentu.

**Powiązane instrukcje** · [Classification And Extraction](README.md)

---
description: Obsługa dokumentów elektronicznych BRAZIL CT-E w DocBits
---

# 🇧🇷 BRAZIL CT-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Brazylia ma kilka rodzin dokumentów o różnych schematach: NF-e (towary, model 55), NFC-e (detal, model 65), CT-e (transport, model 57) i NFS-e (usługi). Wybierz stronę odpowiadającą kodowi modelu lub przestrzeni nazw Twojego pliku. Przegląd kraju: [Brazylia](brazil.md).
{% endhint %}

| Właściwość           | Wartość                                                   |
| -------------------- | --------------------------------------------------------- |
| **Kraj / Region**    | Brazylia                                                  |
| **Typy dokumentów**  | Faktura transportowa (Conhecimento de Transporte Eletrônico) |
| **Format**           | XML                                                       |
| **Standard**         | CT-e 3.0 (elektroniczny list przewozowy dla frachtu/transportu) |
| **Język**            | `pt_BR`                                                   |

CT-e (Conhecimento de Transporte Eletrônico, `<mod>57</mod>`) to brazylijski elektroniczny dokument transportowy wystawiany przez firmy logistyczne i spedycyjne. Dokumentuje usługę transportową, wartość ładunku, gminy początkową i docelową (`cMunIni` / `cMunFim`) oraz cenę frachtu (`vTPrest`). W przeciwieństwie do NF-e, CT-e używa `cteProc` jako elementu głównego i odwołuje się do powiązanych dokumentów NF-e.

## Gdzie to znaleźć

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz typ dokumentu i otwórz **E-dokument**. Zobaczysz tam trzy kroki, które DocBits wykonuje dla tego formatu (Transformacja, Ścieżki ekstrakcji, Podgląd). Zobacz [Dokumenty elektroniczne i konfiguracja EDI](../README.md).

## Co zapewnia DocBits

| Komponent        | Status         |
| ---------------- | -------------- |
| Podgląd          | ✅ Obsługiwane |
| Ekstrakcja pól   | ✅ Obsługiwane |
| Transformacja    | ✅ Obsługiwane |

To są kroki, które DocBits zapewnia dla tego formatu. Nie certyfikują one podpisu cyfrowego ani akceptacji przez organ podatkowy lub sieć. Przetestuj reprezentatywne pliki własnych partnerów handlowych przed uruchomieniem produkcyjnym.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/brazil-cte-preview.png" alt="Podgląd Brazil CT-e w DocBits"><figcaption><p>Domyślny podgląd DocBits dla dokumentu BRAZIL CT-E</p></figcaption></figure>

## Mapowanie pól

Tabele pokazują, skąd DocBits odczytuje każdą wartość w pliku XML (kolumna XPath). Większości czytelników wystarczą pierwsza i ostatnia kolumna: pole DocBits i uwaga.
### Pola nagłówka

| Pole DocBits    | Źródłowy XPath                                         | Uwagi                              |
| --------------- | ------------------------------------------------------ | ---------------------------------- |
| `invoice_id`    | `//*[local-name()='ide']/*[local-name()='nCT']`        | Numer CT-e                         |
| `invoice_date`  | `//*[local-name()='ide']/*[local-name()='dhEmi']`      | ISO 8601 z przesunięciem BRT       |
| `currency`      | Stały: `BRL`                                           | Zawsze real brazylijski            |
| `total_amount`  | `//*[local-name()='vPrest']/*[local-name()='vTPrest']` | Całkowita wartość usługi frachtowej |
| `net_amount`    | `//*[local-name()='vPrest']/*[local-name()='vRec']`    | Kwota do otrzymania                |
| `tax_amount`    | `//*[local-name()='ICMS']//*[local-name()='vICMS']`    | ICMS od usługi transportowej       |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']`     | Nazwa przewoźnika (transportadora) |
| `supplier_id`   | `//*[local-name()='emit']/*[local-name()='CNPJ']`      | CNPJ przewoźnika                   |
| `buyer_name`    | `//*[local-name()='dest']/*[local-name()='xNome']`     | Nazwa odbiorcy (destinatário)      |
| `buyer_id`      | `//*[local-name()='dest']/*[local-name()='CNPJ']`      | CNPJ odbiorcy                      |

> CT-e nie zawiera tabeli pozycji — usługa transportowa jest pojedynczą opłatą na poziomie dokumentu.

## Reguła klasyfikacji

DocBits wykrywa dokumenty BRAZIL CT-E na podstawie:

```
http://www.portalfiscal.inf.br/cte
```

w przestrzeni nazw XML (element główny `<cteProc>`).

## Powiązane

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL NFS-E](brazil-nfse.md)
* [Obsługiwane dokumenty elektroniczne](./)

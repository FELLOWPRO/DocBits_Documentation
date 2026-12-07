---
description: Obsługa dokumentu elektronicznego ZATCA TAX INVOICE w DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
ZATCA to organ podatkowy Arabii Saudyjskiej (Zakat, Tax and Customs Authority). DocBits odczytuje, wyświetla w podglądzie i mapuje pliki XML ZATCA UBL 2.1. Nie podpisuje faktur, nie zatwierdza ich (clearance) w ZATCA ani nie raportuje ich do ZATCA; te kroki pozostają po stronie systemu wystawcy. Cztery oznaczenia ZATCA i kontrolę konfiguracji opisano w przewodniku krajowym: [Arabia Saudyjska](saudi-arabia.md).
{% endhint %}

| Właściwość          | Wartość                    |
| ------------------- | -------------------------- |
| **Kraj/Region**     | Arabia Saudyjska           |
| **Typy dokumentów** | Standardowa faktura VAT    |
| **Format**          | UBL 2.1 XML                |
| **Standard**        | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice to standardowa faktura VAT business-to-business (B2B) w saudyjskim systemie e-fakturowania. Wymaga pełnej identyfikacji nabywcy i sprzedawcy (w tym numerów rejestracyjnych VAT) oraz szczegółowych pozycji z wyliczeniem VAT. Wystawca musi ją zatwierdzić (clearance) przez platformę ZATCA, zanim udostępni ją nabywcy.

Uproszczone faktury business-to-consumer korzystają zamiast tego z [ZATCA SIMPLIFIED](zatca-simplified.md).

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/zatca-tax-invoice-preview.png" alt="Podgląd faktury ZATCA Tax Invoice w DocBits"><figcaption><p>Domyślny podgląd DocBits dla saudyjskiej faktury ZATCA Tax Invoice</p></figcaption></figure>

## Powiązane

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Przewodnik krajowy: Arabia Saudyjska](saudi-arabia.md)
* [Obsługiwane dokumenty elektroniczne](./)

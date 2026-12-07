---
description: Obsługa dokumentu elektronicznego ZATCA REPORTING w DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
ZATCA to organ podatkowy Arabii Saudyjskiej (Zakat, Tax and Customs Authority). DocBits odczytuje, wyświetla w podglądzie i mapuje pliki XML ZATCA UBL 2.1. Nie podpisuje faktur, nie zatwierdza ich (clearance) w ZATCA ani nie raportuje ich do ZATCA; te kroki pozostają po stronie systemu wystawcy. Cztery oznaczenia ZATCA i kontrolę konfiguracji opisano w przewodniku krajowym: [Arabia Saudyjska](saudi-arabia.md).
{% endhint %}

| Właściwość          | Wartość                             |
| ------------------- | ----------------------------------- |
| **Kraj/Region**     | Arabia Saudyjska                    |
| **Typy dokumentów** | Faktura raportowana                 |
| **Format**          | UBL 2.1 XML                         |
| **Standard**        | ZATCA Reporting (integracja fazy 2) |

ZATCA Reporting to oznaczenie faktur obsługiwanych w procesie fazy 2 (integracja), w którym faktury są przesyłane do platformy ZATCA. „Faktura raportowana” opisuje status przetwarzania faktury, a nie osobny typ faktury.

## Czym różni się od pozostałych wariantów

* Faktury uproszczone (business-to-consumer, zob. [ZATCA SIMPLIFIED](zatca-simplified.md)) są raportowane do ZATCA po wystawieniu, w ciągu 24 godzin.
* Faktury standardowe (business-to-business, zob. [ZATCA TAX INVOICE](zatca-tax-invoice.md)) są zatwierdzane (clearance) przez platformę ZATCA, zanim zostaną udostępnione nabywcy.

DocBits odczytuje XML raportowanej faktury i wyodrębnia jej pola. DocBits nie sprawdza, czy faktura została faktycznie zatwierdzona lub zaraportowana.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Podgląd faktury ZATCA Reporting w DocBits"><figcaption><p>Domyślny podgląd DocBits dla saudyjskiej faktury ZATCA Reporting</p></figcaption></figure>

## Powiązane

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Przewodnik krajowy: Arabia Saudyjska](saudi-arabia.md)
* [Obsługiwane dokumenty elektroniczne](./)

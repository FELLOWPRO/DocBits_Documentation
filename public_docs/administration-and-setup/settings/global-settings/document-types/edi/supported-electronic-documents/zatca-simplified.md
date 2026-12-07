---
description: Obsługa dokumentu elektronicznego ZATCA SIMPLIFIED w DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
ZATCA to organ podatkowy Arabii Saudyjskiej (Zakat, Tax and Customs Authority). DocBits odczytuje, wyświetla w podglądzie i mapuje pliki XML ZATCA UBL 2.1. Nie podpisuje faktur, nie zatwierdza ich (clearance) w ZATCA ani nie raportuje ich do ZATCA; te kroki pozostają po stronie systemu wystawcy. Cztery oznaczenia ZATCA i kontrolę konfiguracji opisano w przewodniku krajowym: [Arabia Saudyjska](saudi-arabia.md).
{% endhint %}

| Właściwość          | Wartość                      |
| ------------------- | ---------------------------- |
| **Kraj/Region**     | Arabia Saudyjska             |
| **Typy dokumentów** | Uproszczona faktura VAT      |
| **Format**          | UBL 2.1 XML                  |
| **Standard**        | ZATCA Simplified Tax Invoice |

ZATCA Simplified Tax Invoice jest stosowana w transakcjach B2C w Arabii Saudyjskiej, w których łączna kwota (wraz z VAT) nie przekracza 1 000 SAR. W przeciwieństwie do standardowych faktur VAT faktury uproszczone nie wymagają identyfikacji nabywcy, ale muszą zawierać kod QR z zakodowanymi w formacie TLV danymi sprzedawcy, kwotą VAT i znacznikiem czasu. Faktury uproszczone są raportowane do ZATCA po wystawieniu, w ciągu 24 godzin; faktury standardowe są zatwierdzane (clearance) przed udostępnieniem (zob. [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Podgląd faktury ZATCA Simplified w DocBits"><figcaption><p>Domyślny podgląd DocBits dla saudyjskiej faktury ZATCA Simplified</p></figcaption></figure>

## Powiązane

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Przewodnik krajowy: Arabia Saudyjska](saudi-arabia.md)
* [Obsługiwane dokumenty elektroniczne](./)

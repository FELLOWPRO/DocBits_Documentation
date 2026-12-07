---
description: Obsługa dokumentu elektronicznego ZATCA FATOORAH w DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
ZATCA to organ podatkowy Arabii Saudyjskiej (Zakat, Tax and Customs Authority). DocBits odczytuje, wyświetla w podglądzie i mapuje pliki XML ZATCA UBL 2.1. Nie podpisuje faktur, nie zatwierdza ich (clearance) w ZATCA ani nie raportuje ich do ZATCA; te kroki pozostają po stronie systemu wystawcy. Cztery oznaczenia ZATCA i kontrolę konfiguracji opisano w przewodniku krajowym: [Arabia Saudyjska](saudi-arabia.md).
{% endhint %}

| Właściwość          | Wartość                                           |
| ------------------- | ------------------------------------------------- |
| **Kraj/Region**     | Arabia Saudyjska                                  |
| **Typy dokumentów** | Faktura (Fatoorah)                                |
| **Format**          | UBL 2.1 XML                                       |
| **Standard**        | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

„Fatoorah” to nazwa platformy i programu e-fakturowania ZATCA w Arabii Saudyjskiej, a nie osobny typ faktury. Faza 1 (generowanie e-faktur) stała się obowiązkowa w grudniu 2022 r.; faza 2 (integracja) wymaga raportowania w czasie rzeczywistym do platformy ZATCA.

## Kiedy używać tego wpisu

Użyj `ZATCA FATOORAH` dla faktur UBL 2.1 od saudyjskich dostawców, które DocBits rozpoznaje pod tym oznaczeniem. Rodzaj faktury zależy od wariantu: dla standardowych faktur (business-to-business) użyj [ZATCA TAX INVOICE](zatca-tax-invoice.md), dla faktur uproszczonych (business-to-consumer) [ZATCA SIMPLIFIED](zatca-simplified.md), a dla wariantu faktur raportowanych [ZATCA REPORTING](zatca-reporting.md). Jeśli nie masz pewności, które oznaczenie pasuje do Twoich plików, przetestuj reprezentatywny plik i sprawdź wynik w **Ustawienia → Typy dokumentów → E-Doc**.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/zatca-fatoorah-preview.png" alt="Podgląd faktury ZATCA Fatoorah w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury ZATCA Fatoorah</p></figcaption></figure>

## Powiązane

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Przewodnik krajowy: Arabia Saudyjska](saudi-arabia.md)
* [Obsługiwane dokumenty elektroniczne](./)

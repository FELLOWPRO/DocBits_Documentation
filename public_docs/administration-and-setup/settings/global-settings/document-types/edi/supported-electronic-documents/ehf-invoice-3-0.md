---
description: Obsługa dokumentów elektronicznych EHF INVOICE 3.0 w DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Wybierz mapowanie dla rzeczywistego dokumentu biznesowego. Zamówienie ani awizo wysyłki nie są fakturą. Przegląd kraju: [Norwegia](norway.md).
{% endhint %}

| Właściwość           | Wartość                                           |
| -------------------- | ------------------------------------------------- |
| **Kraj / Region**    | Norwegia                                          |
| **Typy dokumentów**  | Faktura, nota kredytowa                           |
| **Format**           | UBL 2.1 XML                                       |
| **Standard**         | EHF Invoice 3.0 (oparty na Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 to norweski standard e-fakturowania, utrzymywany przez Agencję ds. Zarządzania Publicznego i e-Administracji (Difi). Wersja 3.0 jest zgodna z Peppol BIS Billing 3.0, dzięki czemu norweskie e-faktury są interoperacyjne w europejskiej sieci Peppol.

## Gdzie to znaleźć

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz typ dokumentu i otwórz **E-Doc**. Zobaczysz tam trzy kroki, które DocBits wykonuje dla tego formatu (Transformation, Extraction Paths, Preview). Zobacz [Dokumenty elektroniczne i konfiguracja EDI](../README.md).

## Co zapewnia DocBits

| Komponent        | Status         |
| ---------------- | -------------- |
| Podgląd          | ✅ Obsługiwane |
| Ekstrakcja pól   | ✅ Obsługiwane |
| Transformacja    | ✅ Obsługiwane |

Są to kroki, które DocBits udostępnia dla tego formatu. Nie poświadczają one podpisu cyfrowego ani akceptacji przez organ podatkowy lub sieć. Przed uruchomieniem produkcyjnym przetestuj reprezentatywne pliki od własnych partnerów handlowych.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Podgląd EHF Invoice 3.0 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla norweskiej faktury EHF Invoice 3.0</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)

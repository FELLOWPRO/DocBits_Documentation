---
description: Obsługa dokumentu elektronicznego INVOICENOW w DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Sprawdź singapurskie identyfikatory profilu. Profil krajowy i ogólny Peppol BIS mogą używać tej samej składni UBL, lecz różnych reguł biznesowych. Przegląd kraju: [Singapur](singapore.md).
{% endhint %}

| Właściwość           | Wartość                 |
| -------------------- | ----------------------- |
| **Kraj / Region**    | Singapur                |
| **Typy dokumentów**  | Faktura, Nota kredytowa |
| **Format**           | UBL 2.1 XML (Peppol)    |
| **Standard**         | InvoiceNow (IMDA)       |

InvoiceNow to krajowa inicjatywa e-fakturowania Singapuru, zbudowana na sieci Peppol i prowadzona przez IMDA (Infocomm Media Development Authority). Umożliwia firmom wymianę ustrukturyzowanych faktur elektronicznych za pośrednictwem punktów dostępowych Peppol w formacie UBL 2.1.

## InvoiceNow SG

DocBits ma także wpis **InvoiceNow SG**. Jest to singapurska lokalizacja standardu Peppol BIS Billing: rozszerza bazowy model Peppol o singapurskie reguły biznesowe, obsługę GST i wymogi identyfikacji UEN (Unique Entity Number). Oba wpisy używają UBL 2.1 XML, tego samego podglądu i tego samego zestawu komponentów, dlatego opisano je na tej stronie. Sprawdź identyfikatory profilu singapurskiego w swoim pliku, aby ustalić, który wpis ma zastosowanie.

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

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Podgląd faktury InvoiceNow w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury InvoiceNow z Singapuru</p></figcaption></figure>

## Powiązane

* [Singapur](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Obsługiwane dokumenty elektroniczne](./)

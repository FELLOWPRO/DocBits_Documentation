---
description: Obsługa dokumentu elektronicznego INDONESIA E-FAKTUR w DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Wpis nie podaje numeru wydania. Potwierdź rzeczywistą zawartość XML; drukowana faktura ani obraz kodu QR nie potwierdzają obsługi XML. Przegląd kraju: [Indonezja](indonesia.md).
{% endhint %}

| Właściwość           | Wartość                                    |
| -------------------- | ------------------------------------------ |
| **Kraj / Region**    | Indonezja                                  |
| **Typy dokumentów**  | Faktura podatkowa (Faktur Pajak)           |
| **Format**           | XML/CSV                                    |
| **Standard**         | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur to indonezyjski system elektronicznych faktur podatkowych prowadzony przez Dyrekcję Generalną ds. Podatków (DJP). Jest obowiązkowy dla wszystkich podatników PKP (Pengusaha Kena Pajak) i obejmuje numer seryjny NSFP (Nomor Seri Faktur Pajak), identyfikatory podatkowe NPWP oraz obliczenia PPN (VAT).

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Podgląd faktury Indonesia E-Faktur w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Indonesia E-Faktur</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)

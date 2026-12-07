---
description: Obsługa dokumentów elektronicznych FATTURAPA w DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Oznaczenie rodziny nie certyfikuje każdego wydania FatturaPA ani przesyłania przez SDI. Sprawdź schemat źródłowy i wymagania odbiorcy. Przegląd kraju: [Włochy](italy.md).
{% endhint %}

| Właściwość           | Wartość                                  |
| -------------------- | ---------------------------------------- |
| **Kraj / Region**    | Włochy                                   |
| **Typy dokumentów**  | Faktura, nota kredytowa, faktura uproszczona |
| **Format**           | XML (FatturaPA 1.2.x)                    |
| **Standard**         | FatturaPA (SDI)                          |

FatturaPA to włoski standard fakturowania elektronicznego, wprowadzony obowiązkowo przez Agenzia delle Entrate. Od stycznia 2019 roku wszystkie faktury między włoskimi przedsiębiorstwami muszą być przesyłane za pośrednictwem Sistema di Interscambio (SDI). DocBits przetwarza dokumenty XML FatturaPA i ekstrahuje wszystkie pola nagłówka oraz pozycji.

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

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Podgląd faktury FatturaPA w DocBits"><figcaption><p>Domyślny podgląd DocBits dla włoskiej faktury FatturaPA</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)

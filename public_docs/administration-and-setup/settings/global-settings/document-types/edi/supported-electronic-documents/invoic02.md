---
description: Obsługa dokumentu elektronicznego INVOIC02 w DocBits
---

# INVOIC02

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Ta strona dotyczy wyłącznie komunikatu INVOIC (faktura). Komunikaty zamówień, odpowiedzi i awiz wysyłki używają innych mapowań. DocBits odczytuje plik; nie zapewnia punktu dostępowego Peppol ani połączenia z partnerami handlowymi. Przegląd kraju: [Międzynarodowe](international.md).
{% endhint %}

| Właściwość           | Wartość                 |
| -------------------- | ----------------------- |
| **Kraj / Region**    | Międzynarodowy          |
| **Typy dokumentów**  | Faktura                 |
| **Format**           | EDIFACT                 |
| **Standard**         | UN/EDIFACT INVOIC D.02B |

INVOIC02 to komunikat faktury UN/EDIFACT oparty na wersji katalogu D.02B. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) to szeroko stosowany standard EDI w logistyce, handlu detalicznym i produkcji. DocBits analizuje strukturę segmentów EDIFACT i wyodrębnia pola nagłówka, pozycji oraz podsumowania.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Podgląd faktury INVOIC02 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury INVOIC02</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)

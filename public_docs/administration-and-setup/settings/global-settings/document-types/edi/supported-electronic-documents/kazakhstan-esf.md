---
description: Obsługa dokumentu elektronicznego KAZAKHSTAN ESF w DocBits
---

# 🇰🇿 KAZAKHSTAN ESF

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Oznaczenie nie podaje wydania. Potwierdź rzeczywisty schemat XML i nie wnioskuj o przesyłaniu do platformy podatkowej na podstawie obsługi ekstrakcji. Przegląd kraju: [Kazachstan](kazakhstan.md).
{% endhint %}

| Właściwość           | Wartość                                              |
| -------------------- | ---------------------------------------------------- |
| **Kraj / Region**    | Kazachstan                                           |
| **Typy dokumentów**  | Faktura                                              |
| **Format**           | XML                                                  |
| **Standard**         | ESF (Электронные счета-фактуры / Faktura elektroniczna) |

Kazakhstan ESF (Электронные счета-фактуры) to system faktur elektronicznych prowadzony przez Komitet Dochodów Państwowych. Wszystkie firmy zarejestrowane jako podatnicy VAT muszą wystawiać faktury elektroniczne za pośrednictwem systemu informatycznego ESF. Dokumenty zawierają identyfikację podatkową BIN/IIN, obliczenia VAT i są podpisywane cyfrowo.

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

<figure><img src="../../../../../../.gitbook/assets/kazakhstan-esf-preview.png" alt="Podgląd faktury Kazakhstan ESF w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Kazakhstan ESF</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)

---
description: Obsługa dokumentu elektronicznego KOREA E-TAX INVOICE w DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Oznaczenia nie podają wydania. Dopasuj rzeczywistą strukturę XML i nie traktuj ekstrakcji jako dowodu akceptacji przez platformę podatkową. Przegląd kraju: [Korea Południowa](korea.md).
{% endhint %}

| Właściwość           | Wartość                            |
| -------------------- | ---------------------------------- |
| **Kraj / Region**    | Korea Południowa                   |
| **Typy dokumentów**  | Faktura podatkowa                  |
| **Format**           | XML                                |
| **Standard**         | Korean E-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice to standard elektronicznych faktur podatkowych prowadzony przez Krajową Służbę Podatkową (NTS) za pośrednictwem systemu HomeTax. Firmy muszą wystawiać elektroniczne faktury podatkowe w transakcjach B2B i przesyłać je do NTS. Format obejmuje numer rejestracyjny przedsiębiorstwa, rozbicie kwoty podatku oraz numer zatwierdzenia NTS.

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

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Podgląd Korea e-Tax Invoice w DocBits"><figcaption><p>Domyślny podgląd DocBits dla Korea e-Tax Invoice</p></figcaption></figure>

## Powiązane

* [Korea NTS](korea-nts.md) (szersza rodzina dokumentów NTS, w tym paragony gotówkowe)
* [Obsługiwane dokumenty elektroniczne](./)

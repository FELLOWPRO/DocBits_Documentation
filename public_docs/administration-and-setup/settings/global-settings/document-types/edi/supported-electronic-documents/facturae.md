---
description: Obsługa dokumentów elektronicznych FACTURAE w DocBits
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Sprawdź przestrzeń nazw i wersję schematu. Wyodrębnienie danych z podpisanego pliku XML samo w sobie nie weryfikuje podpisu ani akceptacji przez FACe. Przegląd kraju: [Hiszpania](spain.md).
{% endhint %}

| Właściwość           | Wartość                                  |
| -------------------- | ---------------------------------------- |
| **Kraj / Region**    | Hiszpania                                |
| **Typy dokumentów**  | Faktura, nota kredytowa, faktura korygująca |
| **Format**           | XML                                      |
| **Standard**         | Facturae                                 |

Facturae to hiszpański standard fakturowania elektronicznego, obowiązkowy w transakcjach między przedsiębiorstwami a administracją publiczną za pośrednictwem portalu FACe (Punto General de Entrada de Facturas Electrónicas). DocBits obsługuje wersje 3.2, 3.2.1 i 3.2.2. Wszystkie trzy mają wspólny podgląd i ten sam zestaw komponentów, dlatego opisano je na tej stronie.

## Wersje

| Wersja | Czym jest | Typy dokumentów |
| --- | --- | --- |
| Facturae 3.2 | Szeroko stosowana wersja standardu. Definiuje strukturę XML faktur, w tym identyfikację sprzedawcy i nabywcy, pozycje, szczegóły podatku IVA oraz wymogi dotyczące podpisu cyfrowego. | Faktura, Nota kredytowa, Faktura korygująca |
| Facturae 3.2.1 | Aktualizacja utrzymaniowa z poprawkami schematu XML, ulepszonymi regułami walidacji i dodatkowymi kategoriami podatkowymi wymaganymi przez hiszpańskie przepisy podatkowe. | Faktura, Nota kredytowa, Faktura korygująca |
| Facturae 3.2.2 | Zaktualizowana obsługa podatków dla zgodności z SII (Suministro Inmediato de Información) i lepsza obsługa faktur korygujących. | Faktura, Nota kredytowa, Faktura korygująca |

Sprawdź przestrzeń nazw i wersję schematu swojego pliku, aby ustalić, której wersji używa.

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

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Podgląd faktury Facturae w DocBits"><figcaption><p>Domyślny podgląd DocBits dla hiszpańskiej faktury Facturae</p></figcaption></figure>

## Powiązane

* [Hiszpania](spain.md)
* [Obsługiwane dokumenty elektroniczne](./)

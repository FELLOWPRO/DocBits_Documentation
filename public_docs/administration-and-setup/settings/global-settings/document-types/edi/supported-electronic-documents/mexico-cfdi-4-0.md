---
description: Obsługa dokumentu elektronicznego MEXICO CFDI 4.0 w DocBits
---

# 🇲🇽 MEXICO CFDI 4.0

Skorzystaj z tej strony dla meksykańskich plików CFDI w wersji 4.0, czyli obecnej wersji standardu. Starsze pliki używają [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Sprawdź przestrzeń nazw, wersję i atrybut `TipoDeComprobante` w pliku, aby ustalić, jaki typ dokumentu i jaką wersję masz. Nota kredytowa nie jest rozpoznawana wyłącznie po ujemnej kwocie. Odczyt pliku nie przesyła niczego do SAT, a pomyślnie odczytany plik nie jest dowodem, że SAT go zaakceptował.
{% endhint %}

| Właściwość           | Wartość                                            |
| -------------------- | -------------------------------------------------- |
| **Kraj / Region**    | Meksyk                                             |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Potwierdzenie płatności   |
| **Format**           | XML                                                |
| **Standard**         | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

CFDI 4.0 to obecna wersja meksykańskiego standardu cyfrowego dokumentu podatkowego. W porównaniu z [CFDI 3.3](mexico-cfdi-3-3.md) wymaga nazwy odbiorcy i jego reżimu podatkowego (régimen fiscal), dodaje pole eksportu oraz zawiera zaktualizowaną pieczęć cyfrową i łańcuch certyfikatów SAT.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `MEXICO CFDI 4.0`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Meksyk](mexico.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Podgląd faktury Mexico CFDI 4.0 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Mexico CFDI 4.0</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Meksyk](mexico.md)

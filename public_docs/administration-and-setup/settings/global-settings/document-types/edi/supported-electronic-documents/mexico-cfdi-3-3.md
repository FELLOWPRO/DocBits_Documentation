---
description: Obsługa dokumentu elektronicznego MEXICO CFDI 3.3 w DocBits
---

# 🇲🇽 MEXICO CFDI 3.3

Skorzystaj z tej strony dla meksykańskich plików CFDI w wersji 3.3. Ta wersja została zastąpiona przez [CFDI 4.0](mexico-cfdi-4-0.md); spotkasz ją głównie na historycznych fakturach.

{% hint style="info" %}
Sprawdź przestrzeń nazw, wersję i atrybut `TipoDeComprobante` w pliku, aby ustalić, jaki typ dokumentu i jaką wersję masz. Nota kredytowa nie jest rozpoznawana wyłącznie po ujemnej kwocie. Odczyt pliku nie przesyła niczego do SAT, a pomyślnie odczytany plik nie jest dowodem, że SAT go zaakceptował.
{% endhint %}

| Właściwość           | Wartość                                            |
| -------------------- | -------------------------------------------------- |
| **Kraj / Region**    | Meksyk                                             |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Potwierdzenie płatności   |
| **Format**           | XML                                                |
| **Standard**         | CFDI 3.3 (Comprobante Fiscal Digital por Internet) |

CFDI 3.3 to poprzednia generacja meksykańskiego standardu cyfrowego dowodu podatkowego, wydawanego przez SAT (Servicio de Administración Tributaria). Choć została zastąpiona przez CFDI 4.0, wiele historycznych faktur nadal korzysta z tej wersji. Zawiera UUID (folio fiscal), identyfikatory RFC oraz obliczenia podatków IEPS/IVA.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `MEXICO CFDI 3.3`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Meksyk](mexico.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-3-3-preview.png" alt="Podgląd faktury Mexico CFDI 3.3 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Mexico CFDI 3.3</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Meksyk](mexico.md)

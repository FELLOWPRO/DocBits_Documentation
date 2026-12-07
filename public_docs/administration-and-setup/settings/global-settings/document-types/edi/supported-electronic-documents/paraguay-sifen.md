---
description: Obsługa dokumentów elektronicznych PARAGUAY SIFEN w DocBits (DTE, SIFEN i SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Skorzystaj z tej strony, gdy paragwajscy dostawcy wysyłają faktury elektroniczne jako XML. DocBits odczytuje XML i używa go do podglądu oraz pól faktury. Strona obejmuje wpisy DTE, SIFEN i SIFEN 150.

{% hint style="info" %}
Trzy wpisy nie są wymienne, dlatego sprawdź, który odpowiada Twojemu plikowi. Odczyt pliku nie przesyła niczego do SIFEN, a pomyślnie odczytany plik nie jest dowodem, że SIFEN go zaakceptował.
{% endhint %}

| Właściwość           | Wartość                                                                                                |
| -------------------- | ------------------------------------------------------------------------------------------------------ |
| **Kraj / Region**    | Paragwaj                                                                                               |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Nota debetowa, Potrącenie u źródła                                        |
| **Format**           | XML                                                                                                    |
| **Standard**         | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

SIFEN to paragwajski krajowy zintegrowany system fakturowania elektronicznego prowadzony przez SET. Dokumenty elektroniczne są przesyłane do SIFEN w celu walidacji i otrzymują unikalny kod kontrolny (CDC).

## Wpisy i wersje

| Dokładne oznaczenie formatu | Znaczenie | Typy dokumentów |
| --- | --- | --- |
| `PARAGUAY DTE` | Paragwajski elektroniczny dokument podatkowy (DTE), regulowany przez Subsecretaría de Estado de Tributación (SET). Obejmuje faktury elektroniczne i noty kredytowe z identyfikacją podatkową RUC i kategoriami podatkowymi. | Faktura, Nota kredytowa |
| `PARAGUAY SIFEN` | SIFEN to krajowy zintegrowany system fakturowania elektronicznego prowadzony przez SET. Dokumenty elektroniczne są przesyłane do SIFEN w celu walidacji i otrzymują unikalny kod kontrolny (CDC). | Faktura, Nota kredytowa, Nota debetowa, Potrącenie u źródła |
| `PARAGUAY SIFEN 150` | Wersja 150 schematu SIFEN, ze zaktualizowanymi regułami walidacji i wymaganiami dotyczącymi pól. | Faktura, Nota kredytowa |

## Jak DocBits to obsługuje

Dla faktur każdy wpis ma klasyfikację, transformację, podgląd i ścieżki ekstrakcji. [Przewodnik: Paragwaj](paraguay.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: dla `PARAGUAY DTE` i `PARAGUAY SIFEN` lista reguł zawiera tylko wpis klasyfikacji not kredytowych, a `PARAGUAY SIFEN 150` go nie ma. Dla not kredytowych nie zgłoszono dedykowanego komponentu transformacji, podglądu ani ekstrakcji. Może mieć zastosowanie mapowanie współdzielone lub rezerwowe, dlatego przed poleganiem na nim przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Podgląd faktury Paraguay SIFEN w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Paraguay SIFEN</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Paragwaj](paraguay.md)

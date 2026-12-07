---
description: Obsługa dokumentu elektronicznego TAIWAN EGUI w DocBits
---

# 🇹🇼 TAIWAN EGUI

Skorzystaj z tej strony, gdy otrzymujesz tajwańskie jednolite faktury rządowe (Government Uniform Invoice, eGUI) jako XML. DocBits odczytuje XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Wpis obejmuje eGUI jako jedną rodzinę bez numeru wydania. Sprawdź rzeczywisty schemat XML pliku i przetestuj reprezentatywne faktury elektroniczne.
{% endhint %}

| Właściwość          | Wartość                                      |
| ------------------- | -------------------------------------------- |
| **Kraj/Region**     | Tajwan                                       |
| **Typy dokumentów** | Faktura (Uniform Invoice), Nota kredytowa    |
| **Format**          | XML                                          |
| **Standard**        | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI to elektroniczny system jednolitych faktur rządowych (Government Uniform Invoice) prowadzony przez Ministerstwo Finansów. Jest obowiązkowym standardem e-fakturowania dla wszystkich transakcji biznesowych na Tajwanie, a faktury są przechowywane na platformie rządowej i identyfikowane przez unikalny format numeru faktury.

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `TAIWAN EGUI`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Tajwan](taiwan.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Podgląd faktury Taiwan eGUI w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Taiwan eGUI</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Tajwan](taiwan.md)

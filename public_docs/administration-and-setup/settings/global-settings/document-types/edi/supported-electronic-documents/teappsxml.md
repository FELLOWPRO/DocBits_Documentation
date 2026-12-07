---
description: Obsługa dokumentu elektronicznego TEAPPSXML w DocBits
---

# 🇫🇮 TEAPPSXML

Skorzystaj z tej strony, gdy fińscy dostawcy wysyłają faktury jako TEAPPSXML. DocBits odczytuje XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Wpis TEAPPSXML nie podaje wydania. Przed poleganiem na mapowaniu sprawdź wersję pliku źródłowego.
{% endhint %}

| Właściwość          | Wartość                 |
| ------------------- | ----------------------- |
| **Kraj/Region**     | Finlandia               |
| **Typy dokumentów** | Faktura, Nota kredytowa |
| **Format**          | XML                     |
| **Standard**        | TEAPPSXML               |

TEAPPSXML to fiński format faktur XML. Jest wymieniony obok wersji Finvoice 1.3, 2.0, 2.01 i 3.0, które mają własne wpisy; zob. przewodnik: Finlandia.

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `TEAPPSXML`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Finlandia](finland.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Podgląd faktury TEAPPSXML w DocBits"><figcaption><p>Domyślny podgląd DocBits dla fińskiej faktury TEAPPSXML</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Finlandia](finland.md)

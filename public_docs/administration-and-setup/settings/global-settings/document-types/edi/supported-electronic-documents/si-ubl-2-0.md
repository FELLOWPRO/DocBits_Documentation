---
description: Obsługa dokumentu elektronicznego SI-UBL 2.0 w DocBits
---

# 🇳🇱 SI-UBL 2.0

Skorzystaj z tej strony, gdy holenderscy dostawcy wysyłają faktury SI-UBL 2.0. DocBits odczytuje XML UBL i używa go do podglądu oraz pól faktury.

{% hint style="info" %}
Plik UBL nie jest automatycznie SI-UBL 2.0. DocBits rozpoznaje holenderski standard po identyfikatorze dostosowania, dlatego sprawdź ten identyfikator w pliku i odpowiednie mapowanie krajowe.
{% endhint %}

| Właściwość | Wartość |
| ---------- | ------- |
| **Kraj/Region** | Holandia |
| **Typy dokumentów** | Faktura, Nota kredytowa |
| **Format** | UBL 2.1 XML |
| **Standard** | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 to holenderski standard e-fakturowania oparty na OASIS UBL 2.1. Jest utrzymywany przez NLCIUS (Netherlands Core Invoice Usage Specification) i jest zgodny z EN 16931. SI-UBL jest szeroko stosowany w holenderskich transakcjach B2G i B2B, zwłaszcza za pośrednictwem sieci Peppol.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `SI-UBL 2.0`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Holandia](netherlands.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Podgląd faktury SI-UBL 2.0 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla holenderskiej faktury SI-UBL 2.0</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Holandia](netherlands.md)

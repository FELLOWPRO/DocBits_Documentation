---
description: Obsługa dokumentu elektronicznego PHILIPPINES EIS w DocBits
---

# 🇵🇭 PHILIPPINES EIS

Skorzystaj z tej strony, gdy otrzymujesz dokumenty z filipińskiego Elektronicznego Systemu Fakturowania (EIS). DocBits odczytuje ładunek XML i używa go do podglądu oraz pól faktury.

{% hint style="info" %}
Wpis nie ma numeru wydania. Przed poleganiem na tym ogólnym wpisie EIS sprawdź schemat danych i typ dokumentu. Odczyt pliku nie przesyła niczego do BIR, a pomyślnie odczytany plik nie jest dowodem, że BIR go zaakceptował.
{% endhint %}

| Właściwość | Wartość |
| ---------- | ------- |
| **Kraj/Region** | Filipiny |
| **Typy dokumentów** | Faktura, Pokwitowanie urzędowe |
| **Format** | XML     |
| **Standard** | EIS (Electronic Invoicing System - BIR) |

Philippines EIS to System Fakturowania Elektronicznego (Electronic Invoicing System) działający pod nadzorem Bureau of Internal Revenue (BIR). Jego celem jest cyfryzacja fakturowania i wystawiania pokwitowań dla filipińskich przedsiębiorstw, co wymaga elektronicznego przesyłania danych sprzedaży do systemu BIR w celu monitorowania zgodności podatkowej.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `PHILIPPINES EIS`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Filipiny](philippines.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.
* Dla tego wpisu udokumentowano tylko ścieżkę XML. Ładunki JSON nie są opisane jako obsługiwane.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Podgląd faktury Philippines EIS w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Philippines EIS</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Filipiny](philippines.md)

---
description: Obsługa dokumentu elektronicznego THAILAND E-TAX INVOICE w DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Skorzystaj z tej strony, gdy tajscy dostawcy wysyłają faktury e-Tax. DocBits odczytuje ustrukturyzowany XML, który może być też osadzony w pliku PDF/A-3, i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
DocBits odczytuje dane XML. Weryfikacja podpisu cyfrowego i dostarczenie do urzędu skarbowego (Revenue Department) nie są częścią odczytu pliku i wymagają osobnych kontroli. Zachowaj oryginalny plik XML lub PDF z osadzonym XML.
{% endhint %}

| Właściwość          | Wartość                                        |
| ------------------- | ---------------------------------------------- |
| **Kraj/Region**     | Tajlandia                                      |
| **Typy dokumentów** | Faktura podatkowa, Pokwitowanie                |
| **Format**          | XML (osadzony w PDF/A-3)                       |
| **Standard**        | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice to standard elektronicznej faktury podatkowej i pokwitowania regulowany przez Revenue Department (urząd skarbowy). Wykorzystuje format hybrydowy podobny do ZUGFeRD, w którym ustrukturyzowane dane XML są osadzone w dokumencie PDF/A-3. System wymaga podpisu cyfrowego za pomocą certyfikatu wydanego przez tajskie centrum certyfikacji (CA).

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `THAILAND E-TAX INVOICE`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Tajlandia](thailand.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Podgląd Thailand e-Tax Invoice w DocBits"><figcaption><p>Domyślny podgląd DocBits dla Thailand e-Tax Invoice</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Tajlandia](thailand.md)

---
description: Obsługa dokumentu elektronicznego UAE VAT INVOICE w DocBits
---

# 🇦🇪 UAE VAT INVOICE

Skorzystaj z tej strony, gdy dostawcy ze Zjednoczonych Emiratów Arabskich przesyłają ustrukturyzowane faktury VAT. DocBits odczytuje XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Mapowanie faktury VAT nie oznacza, że obsługiwane jest każde wydanie UAE Peppol lub PINT. Potwierdź dane z dostawcą; integracje dostarczania są osobne.
{% endhint %}

| Właściwość          | Wartość                                          |
| ------------------- | ------------------------------------------------ |
| **Kraj/Region**     | Zjednoczone Emiraty Arabskie                     |
| **Typy dokumentów** | Faktura podatkowa, Uproszczona faktura podatkowa |
| **Format**          | XML                                              |
| **Standard**        | FTA VAT Invoice (Federal Tax Authority)          |

UAE VAT Invoice to format faktury zgodny z wymogami Federal Tax Authority (FTA). DocBits przetwarza ustrukturyzowane dokumenty faktur VAT zgodne z przepisami FTA dotyczącymi VAT, w tym identyfikację numerem TRN (Tax Registration Number) i naliczanie VAT (na przykład według stawki podstawowej 5 %).

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `UAE VAT INVOICE`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Zjednoczone Emiraty Arabskie](united-arab-emirates.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.
* Dla tego wpisu udokumentowana jest tylko ścieżka XML. Ładunki JSON nie są opisane jako obsługiwane.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Podgląd UAE VAT Invoice w DocBits"><figcaption><p>Domyślny podgląd DocBits dla UAE VAT Invoice</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Zjednoczone Emiraty Arabskie](united-arab-emirates.md)

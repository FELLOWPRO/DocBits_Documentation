---
description: Obsługa dokumentu elektronicznego SPS COMMERCE RSX 7.7.4 w DocBits
---

# SPS COMMERCE RSX 7.7.4

Skorzystaj z tej strony, gdy partnerzy handlowi przesyłają transakcje handlu detalicznego jako pliki SPS Commerce RSX (Retail Standard XML). DocBits odczytuje XML i wykorzystuje go do podglądu oraz pól dokumentu.

{% hint style="info" %}
SPS Commerce RSX to format XML dla handlu detalicznego, a nie format Peppol. Samo przetwarzanie plików nie zapewnia łączności z partnerami handlowymi.
{% endhint %}

| Właściwość          | Wartość                                           |
| ------------------- | ------------------------------------------------- |
| **Kraj/Region**     | Międzynarodowo (głównie Ameryka Północna)         |
| **Typy dokumentów** | Faktura (810), Zamówienie zakupu (850), ASN (856) |
| **Format**          | XML                                               |
| **Standard**        | SPS Commerce RSX 7.7.4 (Retail Standard XML)      |

SPS Commerce RSX (Retail Standard XML) 7.7.4 to standard tłumaczenia EDI na XML stosowany w łańcuchu dostaw handlu detalicznego. Zapewnia reprezentacje XML typowych transakcji EDI, w tym faktur (810), zamówień zakupu (850) i awiz dostawy (856, Advance Ship Notice).

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `SPS COMMERCE RSX 7.7.4`). Faktura, zamówienie zakupu, awizo dostawy (advance ship notice), potwierdzenie zamówienia zakupu i zmiana zamówienia zakupu mają każde osobny wpis reguły z klasyfikacją, transformacją, podglądem i ścieżkami ekstrakcji. [Przewodnik: Międzynarodowe](international.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Międzynarodowe](international.md)

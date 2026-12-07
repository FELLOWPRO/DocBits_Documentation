---
description: Obsługa dokumentów elektronicznych KSEF w DocBits (ogólny, FA2 i FA3)
---

# 🇵🇱 KSEF

Skorzystaj z tej strony, gdy polscy dostawcy wysyłają faktury jako XML KSeF. DocBits odczytuje XML i używa go do podglądu oraz pól faktury. Strona obejmuje ogólny wpis KSeF oraz wersje schematu FA(2) i FA(3).

{% hint style="info" %}
FA(2) i FA(3) używają różnych struktur, dlatego sprawdź, którego schematu używa Twój plik, i przetestuj odpowiadający mu wpis. Odczyt pliku nie przesyła faktury do KSeF, a pomyślnie odczytany plik nie jest dowodem, że KSeF go zaakceptował.
{% endhint %}

| Właściwość           | Wartość                                          |
| -------------------- | ------------------------------------------------ |
| **Kraj / Region**    | Polska                                           |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Faktura korygująca      |
| **Format**           | XML                                              |
| **Standard**         | KSeF (Krajowy System e-Faktur)                   |

KSeF to polski Krajowy System e-Faktur prowadzony przez Ministerstwo Finansów, używany przez polskich podatników VAT.

## Wpisy i wersje

| Dokładne oznaczenie formatu | Schemat | Typy dokumentów |
| --- | --- | --- |
| `KSEF` | Wpis ogólny | Faktura, Nota kredytowa, Faktura korygująca |
| `KSEF FA2` | FA(2), druga wersja schematu. Definiuje strukturę XML faktur ustrukturyzowanych (faktury): dane sprzedawcy i nabywcy, pozycje, stawki VAT i warunki płatności. | Faktura, Faktura korygująca |
| `KSEF FA3` | FA(3), najnowsza wersja schematu. Dodaje kolejne typy dokumentów, ulepszoną obsługę faktur korygujących i zaktualizowane reguły walidacji zgodne z polskimi przepisami o VAT. | Faktura, Faktura korygująca |

## Jak DocBits to obsługuje

Każdy wpis w tabeli ma własną regułę z klasyfikacją, transformacją, podglądem i ścieżkami ekstrakcji dla faktur. [Przewodnik: Polska](poland.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Przetestuj reprezentatywne faktury korygujące dla otrzymywanego schematu (FA(2) lub FA(3)).

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Podgląd faktury KSeF FA(3) w DocBits"><figcaption><p>Domyślny podgląd DocBits polskiej faktury KSeF FA(3)</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Polska](poland.md)

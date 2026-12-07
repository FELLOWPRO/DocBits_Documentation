---
description: Obsługa dokumentu elektronicznego ZUGFERD 1.0 w DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Ograniczenia wersji, faktycznie używaną konfigurację i film objaśniający dla kraju znajdziesz w przewodniku krajowym: [Niemcy](germany.md). Składnia, wersja publikacji i profil to różne wybory; sam wpis w katalogu nie dowodzi, że każdy plik lub profil jest przetwarzany.
{% endhint %}

| Właściwość          | Wartość                  |
| ------------------- | ------------------------ |
| **Kraj/Region**     | Niemcy                   |
| **Typy dokumentów** | Faktura, Nota kredytowa  |
| **Format**          | CII (osadzony w PDF/A-3) |
| **Standard**        | ZUGFeRD 1.0              |
| **Profile**         | Basic, Comfort, Extended |
| **Oparty na**       | Specyfikacja ZUGFeRD 1.0 |

ZUGFeRD 1.0 był pierwotnym niemieckim standardem faktur hybrydowych, wydanym w 2014 roku. Osadza plik XML CII (ZUGFeRD-invoice.xml) w dokumencie PDF/A-3. Ta wersja powstała przed europejską normą EN 16931 i korzysta z własnego systemu profili. DocBits używa jednej konfiguracji ZUGFeRD 1.0 dla wszystkich trzech profili.

## Profile

| Profil   | Co dodaje                                                                                                               |
| -------- | ----------------------------------------------------------------------------------------------------------------------- |
| Basic    | Podstawowe dane faktury: numer faktury, data, sprzedawca i nabywca, pozycje oraz sumy podatku.                          |
| Comfort  | Rozszerza Basic o dodatkowe pola, takie jak warunki płatności, informacje o dostawie i szczegółowe zestawienia podatku. |
| Extended | Najbardziej kompletny profil; dodaje rozszerzenia branżowe ponad Basic i Comfort.                                       |

Im pełniejszy profil, tym więcej pól DocBits może wypełnić automatycznie. Pola, których dany profil nie zawiera, pozostają puste i trzeba je uzupełnić ręcznie lub za pomocą reguł.

## Konfiguracja

DocBits udostępnia wpisy Podglądu (Preview), Ekstrakcji pól (Field Extraction) i Transformacji (Transformation) dla ZUGFeRD 1.0 w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc**. Jak je sprawdzić lub zmienić, opisuje [Konfiguracja ZUGFeRD](../zugferd/configuration.md). Te wpisy potwierdzają dostępną konfigurację, a nie pomyślne przetworzenie każdego pliku. Przed użyciem produkcyjnym przetestuj reprezentatywne faktury i noty kredytowe, wymagane pola oraz eksport do ERP.

## Powiązane

* [Mapowanie pól ZUGFeRD 1.0](../zugferd/README.md)
* [Konfiguracja ZUGFeRD](../zugferd/configuration.md)
* [Obsługiwane dokumenty elektroniczne](./)

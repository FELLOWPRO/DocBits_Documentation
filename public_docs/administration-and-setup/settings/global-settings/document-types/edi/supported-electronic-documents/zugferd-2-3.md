---
description: Obsługa dokumentu elektronicznego ZUGFERD 2.3 w DocBits
---

# 🇩🇪 ZUGFERD 2.3

{% hint style="info" %}
Ograniczenia wersji, faktycznie używaną konfigurację i film objaśniający dla kraju znajdziesz w przewodniku krajowym: [Niemcy](germany.md). Składnia, wersja publikacji i profil to różne wybory; sam wpis w katalogu nie dowodzi, że każdy plik lub profil jest przetwarzany.
{% endhint %}

| Właściwość          | Wartość                  |
| ------------------- | ------------------------ |
| **Kraj/Region**     | Niemcy                   |
| **Typy dokumentów** | Faktura, Nota kredytowa  |
| **Format**          | CII (osadzony w PDF/A-3) |
| **Standard**        | ZUGFeRD 2.3              |
| **Oparty na**       | EN 16931                 |

ZUGFeRD 2.3, wydany we wrześniu 2024 roku, odpowiada Factur-X 1.0.07. Aktualizuje XML CII do specyfikacji D22B, dodaje ulepszone reguły walidacji i wprowadza obsługę profilu referencyjnego XRechnung, aby spełnić niemieckie wymagania B2G.

## Konfiguracja

DocBits udostępnia wpisy Podglądu (Preview), Ekstrakcji pól (Field Extraction) i Transformacji (Transformation) dla ZUGFeRD 2.3 w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc**. Jak je sprawdzić lub zmienić, opisuje [Konfiguracja ZUGFeRD](../zugferd/configuration.md). Te wpisy potwierdzają dostępną konfigurację, a nie pomyślne przetworzenie każdego pliku ani profilu. Przed użyciem produkcyjnym przetestuj reprezentatywne faktury i noty kredytowe, wymagane pola oraz eksport do ERP.

## Powiązane

* [Mapowanie pól ZUGFeRD 2.3](../zugferd/README.md)
* [Konfiguracja ZUGFeRD](../zugferd/configuration.md)
* [Obsługiwane dokumenty elektroniczne](./)

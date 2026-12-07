---
description: Obsługa dokumentu elektronicznego ZUGFERD 2.3.2 w DocBits
---

# 🇩🇪 ZUGFERD 2.3.2

{% hint style="info" %}
Ograniczenia wersji, faktycznie używaną konfigurację i film objaśniający dla kraju znajdziesz w przewodniku krajowym: [Niemcy](germany.md). Składnia, wersja publikacji i profil to różne wybory; sam wpis w katalogu nie dowodzi, że każdy plik lub profil jest przetwarzany.
{% endhint %}

| Właściwość          | Wartość                  |
| ------------------- | ------------------------ |
| **Kraj/Region**     | Niemcy                   |
| **Typy dokumentów** | Faktura, Nota kredytowa  |
| **Format**          | CII (osadzony w PDF/A-3) |
| **Standard**        | ZUGFeRD 2.3.2            |
| **Oparty na**       | EN 16931                 |

ZUGFeRD 2.3.2, wydany w listopadzie 2024 roku, odpowiada Factur-X 1.0.07.2. To wydanie serwisowe zawiera poprawki reguł Schematron, zaktualizowane listy kodów oraz dopracowane walidacje reguł biznesowych.

## Konfiguracja

DocBits udostępnia wpisy Podglądu (Preview), Ekstrakcji pól (Field Extraction) i Transformacji (Transformation) dla ZUGFeRD 2.3.2 w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc**. Jak je sprawdzić lub zmienić, opisuje [Konfiguracja ZUGFeRD](../zugferd/configuration.md). Te wpisy potwierdzają dostępną konfigurację, a nie pomyślne przetworzenie każdego pliku ani profilu. Przed użyciem produkcyjnym przetestuj reprezentatywne faktury i noty kredytowe, wymagane pola oraz eksport do ERP.

## Powiązane

* [Factur-X 1.0.07.2 / ZUGFeRD 2.3.2](facturx.md)
* [Mapowanie pól ZUGFeRD 2.3.2](../zugferd/README.md)
* [Konfiguracja ZUGFeRD](../zugferd/configuration.md)
* [Obsługiwane dokumenty elektroniczne](./)

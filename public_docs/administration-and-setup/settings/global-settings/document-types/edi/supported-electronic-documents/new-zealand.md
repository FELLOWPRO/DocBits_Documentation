---
description: "PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Australią."
---

# Nowa Zelandia

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Nowa Zelandia, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Australią.

**Składnia:** UBL XML

Aktywne oznaczenie rodziny nie ma stałego numeru wydania PINT. Sprawdź identyfikatory dostosowania i profilu; dostarczenie przez sieć wymaga osobnej integracji.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `PINT A-NZ` | Nota kredytowa |
| `PINT A-NZ` | Faktura |

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Nowa Zelandia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_new_zealand/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

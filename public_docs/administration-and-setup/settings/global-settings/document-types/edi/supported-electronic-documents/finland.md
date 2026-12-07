---
description: "Finvoice 1.3, 2.0, 2.01 i 3.0 mają osobne wpisy. TEAPPSXML to inna rodzina."
---

# Finlandia

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Finlandia, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

Finvoice 1.3, 2.0, 2.01 i 3.0 mają osobne wpisy. TEAPPSXML to inna rodzina.

**Składnia:** XML

Sprawdź wersję źródłową przed wybraniem mapowania. Oznaczenie TEAPPSXML nie podaje wydania.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `FINVOICE 1.3` | Faktura |
| `FINVOICE 2.0` | Faktura |
| `FINVOICE 2.01` | Faktura |
| `FINVOICE 3.0` | Faktura |
| `TEAPPSXML` | Faktura |

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Finlandia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_finland/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

## Powiązana dokumentacja formatu

* [🇫🇮 FINVOICE](finvoice.md)
* [🇫🇮 TEAPPSXML](teappsxml.md)

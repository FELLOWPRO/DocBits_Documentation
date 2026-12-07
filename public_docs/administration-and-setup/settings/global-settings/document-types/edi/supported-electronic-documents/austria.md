---
description: "ebInterface 4.3, 5.0, 6.0 i 6.1 mają osobne wpisy."
---

# Austria

Ten przewodnik pokazuje, które formaty e-faktur DocBits ma skonfigurowane dla Austrii, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Podpowiada, co sprawdzić przed testem przychodzącej austriackiej e-faktury.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

ebInterface 4.3, 5.0, 6.0 i 6.1 mają osobne wpisy.

**Składnia:** XML

Dopasuj przestrzeń nazw XML do skonfigurowanej wersji. Inna przestrzeń nazw może wymagać innego mapowania.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznawanie, Transformację, Podgląd i Ścieżki ekstrakcji). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformacja może nadal sklasyfikować notę kredytową przez mapowanie Faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `EBINTERFACE 4.3` | Faktura |
| `EBINTERFACE 5.0` | Faktura |
| `EBINTERFACE 6.0` | Faktura |
| `EBINTERFACE 6.1` | Faktura |

## Film instruktażowy

Ten krótki film pokazuje wybór formatu i konfigurację dla Austrii.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-dokument** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md). Znaczenie komponentów wyjaśnia sekcja [Jak prawidłowo odczytywać macierz obsługi](README.md).

## Powiązana dokumentacja formatu

* [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)

---
description: "Facturae ma wpisy ogólne oraz 3.2, 3.2.1 i 3.2.2."
---

# Hiszpania

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits ma skonfigurowane dla Hiszpanii, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed testowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

Facturae ma wpisy ogólne oraz 3.2, 3.2.1 i 3.2.2.

**Składnia:** XML

Sprawdź przestrzeń nazw i wersję schematu. Wyodrębnienie danych z podpisanego pliku XML samo w sobie nie weryfikuje podpisu ani akceptacji przez FACe.

## Formaty i komponenty

Każdy format z tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznawanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformacja może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format           | Typ dokumentu |
| ---------------- | ------------- |
| `FACTURAE`       | Faktura       |
| `FACTURAE 3.2`   | Faktura       |
| `FACTURAE 3.2.1` | Faktura       |
| `FACTURAE 3.2.2` | Faktura       |

## Film objaśniający

Ten krótki film pokazuje wybór formatu i konfigurację dla kraju: Hiszpania.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisano w sekcji [Sprawdź format w swojej organizacji](README.md#sprawdz-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśniono w sekcji [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidlowo-odczytywac-macierz-obslugi).

## Powiązana dokumentacja formatu

* [🇪🇸 FACTURAE](facturae.md)

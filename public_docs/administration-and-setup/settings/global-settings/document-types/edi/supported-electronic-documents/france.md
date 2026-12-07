---
description: "Factur-X ma wpisy ogólne i przypisane do konkretnych wydań, w tym 1.0.05, 1.08 i 1.09. VRBL FR CIUS 1.0 jest odrębny."
---

# Francja

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Francja, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

Factur-X ma wpisy ogólne i przypisane do konkretnych wydań, w tym 1.0.05, 1.08 i 1.09. VRBL FR CIUS 1.0 jest odrębny.

**Składnia:** CII / PDF + XML

Znacznik XML 1p0 i Factur-X XMP Version 1.0 nie określają wydania publikacji. Zachowaj ogólne oznaczenie, gdy wydanie jest nieznane.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `FACTURX` | Faktura |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Faktura |
| `FACTURX 1.0.05 BASIC` | Faktura |
| `FACTURX 1.0.05 EN16931` | Faktura |
| `FACTURX 1.0.05 EXTENDED` | Faktura |
| `FACTURX 1.08 - ZUGFERD 2.4` | Faktura |
| `FACTURX 1.09 - ZUGFERD 2.5` | Faktura |
| `VRBL FR CIUS 1.0` | Faktura |

<details>

<summary>Dodatkowe oznaczenia konfiguracji</summary>

Te oznaczenia mają wpisy konfiguracji, ale nie mają samodzielnej reguły rozpoznawania. Ogólna rodzina lub doprecyzowanie tożsamości może wybrać zgodną ścieżkę. Sama ich obecność nie dowodzi automatycznego wykrywania tej publikacji lub profilu.

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

Zasady dotyczące numerów wersji Factur-X i ZUGFeRD opisuje [Factur-X / ZUGFeRD: nie zakładaj wersji publikacji](README.md#factur-x--zugferd-nie-zakładaj-wersji-publikacji).

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Francja.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

## Powiązana dokumentacja formatu

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)

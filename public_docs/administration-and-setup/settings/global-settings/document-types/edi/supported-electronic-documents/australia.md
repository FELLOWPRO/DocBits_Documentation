---
description: "PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Nową Zelandią."
---

# Australia

Ten przewodnik pokazuje, które formaty e-faktur DocBits ma skonfigurowane dla Australii, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Podpowiada, co sprawdzić przed testem przychodzącej australijskiej e-faktury.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

PINT A-NZ ma wpisy reguł faktur i not kredytowych współdzielone z Nową Zelandią.

**Składnia:** UBL XML

Aktywne oznaczenie rodziny nie ma stałego numeru wydania PINT. Sprawdź identyfikatory dostosowania i profilu; dostarczenie przez sieć wymaga osobnej integracji.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznawanie, Transformację, Podgląd i Ścieżki ekstrakcji). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformacja może nadal sklasyfikować notę kredytową przez mapowanie Faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `PINT A-NZ` | Nota kredytowa |
| `PINT A-NZ` | Faktura |

## Film instruktażowy

Ten krótki film pokazuje wybór formatu i konfigurację dla Australii.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-dokument** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md). Znaczenie komponentów wyjaśnia sekcja [Jak prawidłowo odczytywać macierz obsługi](README.md).

## Powiązana dokumentacja formatu

* [🇦🇺 AUNZ PINT](aunz-pint.md)
* [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
* [🇦🇺 PINT A-NZ](pint-a-nz.md)

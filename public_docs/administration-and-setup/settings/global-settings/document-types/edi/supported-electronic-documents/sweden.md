---
description: "Svefaktura 1.0 jest wymienionym szwedzkim wariantem."
---

# Szwecja

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits ma skonfigurowane dla Szwecji, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed testowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

Svefaktura 1.0 jest wymienionym szwedzkim wariantem.

**Składnia:** XML

Odróżniaj tę starszą rodzinę od Peppol BIS Billing 3.0. Sprawdź, którego profilu oczekuje odbiorca.

## Formaty i komponenty

Każdy format z tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznawanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformacja może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format           | Typ dokumentu |
| ---------------- | ------------- |
| `SVEFAKTURA 1.0` | Faktura       |

## Film objaśniający

Ten krótki film pokazuje wybór formatu i konfigurację dla kraju: Szwecja.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisano w sekcji [Sprawdź format w swojej organizacji](README.md#sprawdz-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśniono w sekcji [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidlowo-odczytywac-macierz-obslugi).

## Powiązana dokumentacja formatu

* [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)

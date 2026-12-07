---
description: "EHF Invoice 3.0 jest wymieniony obok EHF Order, Order Response i Despatch Advice."
---

# Norwegia

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Norwegia, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

EHF Invoice 3.0 jest wymieniony obok EHF Order, Order Response i Despatch Advice.

**Składnia:** UBL XML

Wybierz mapowanie dla rzeczywistego dokumentu biznesowego. Zamówienie ani awizo wysyłki nie są fakturą.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `EHF DESPATCH ADVICE` | Dokument dostawy |
| `EHF INVOICE 3.0` | Faktura |
| `EHF ORDER` | Zamówienie zakupu |
| `EHF ORDER RESPONSE` | Potwierdzenie zamówienia |

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Norwegia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_norway/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

## Powiązana dokumentacja formatu

* [🇳🇴 EHF INVOICE 3.0](ehf-invoice-3-0.md)

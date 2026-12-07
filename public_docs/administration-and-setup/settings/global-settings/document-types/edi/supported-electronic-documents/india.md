---
description: "India GST E-Invoice i GST CreditNote mają osobne wpisy."
---

# Indie

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Indie, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

India GST E-Invoice i GST CreditNote mają osobne wpisy.

**Składnia:** XML

Udokumentowany adapter przetwarza SignedInvoice XML. Nie zakładaj, że surowy IRP JSON, obraz kodu QR lub skan PDF korzystają z tej samej ścieżki ekstrakcji.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

| Format | Typ dokumentu |
| --- | --- |
| `INDIA GST CREDITNOTE` | Nota kredytowa |
| `INDIA GST E-INVOICE` | Faktura |

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Indie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_india/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

## Powiązana dokumentacja formatu

* [🇮🇳 INDIA GST E-INVOICE](india-gst-e-invoice.md)

---
description: "Katalog obejmuje Fapiao, E-Fapiao, General VAT Invoice i Special VAT Invoice."
---

# Chiny

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Chiny, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_china/v2/pl.vtt)

## Warianty i ograniczenia wersji

Katalog obejmuje Fapiao, E-Fapiao, General VAT Invoice i Special VAT Invoice.

**Składnia:** XML

Udokumentowany adapter używa przestrzeni nazw XML urn:china:tax:fapiao:1.0. Nie zakładaj, że każdy natywny plik OFD, PDF lub eksport z platformy podatkowej jest zgodny z tym kontraktem danych.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `CHINA E-FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA FAPIAO` | `INVOICE` | C / T / P / E |
| `CHINA GENERAL VAT INVOICE` | `INVOICE` | C / T / P / E |
| `CHINA SPECIAL VAT INVOICE` | `INVOICE` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-china-pl.png" alt="Lista E-Doc w Ustawieniach z formatem CHINA GENERAL VAT INVOICE i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇨🇳 China Fapiao](china-fapiao.md)

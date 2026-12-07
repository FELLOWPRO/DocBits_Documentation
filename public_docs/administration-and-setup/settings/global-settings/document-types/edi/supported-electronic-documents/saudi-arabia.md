---
description: "ZATCA Fatoorah, Reporting, Simplified i Tax Invoice mają osobne wpisy."
---

# Arabia Saudyjska

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Arabia Saudyjska, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_saudi_arabia/v2/pl.vtt)

## Warianty i ograniczenia wersji

ZATCA Fatoorah, Reporting, Simplified i Tax Invoice mają osobne wpisy.

**Składnia:** UBL XML

Te oznaczenia opisują różne procesy i warianty faktur. Parsowanie nie dowodzi podpisywania, zatwierdzania ani raportowania przez ZATCA.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `ZATCA FATOORAH` | `INVOICE` | C / T / P / E |
| `ZATCA REPORTING` | `INVOICE` | C / T / P / E |
| `ZATCA SIMPLIFIED` | `INVOICE` | C / T / P / E |
| `ZATCA TAX INVOICE` | `INVOICE` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-saudi-arabia-pl.png" alt="Lista E-Doc w Ustawieniach z formatem ZATCA TAX INVOICE i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇸🇦 ZATCA FATOORAH](zatca-fatoorah.md)
- [🇸🇦 ZATCA REPORTING](zatca-reporting.md)
- [🇸🇦 ZATCA SIMPLIFIED](zatca-simplified.md)
- [🇸🇦 ZATCA TAX INVOICE](zatca-tax-invoice.md)

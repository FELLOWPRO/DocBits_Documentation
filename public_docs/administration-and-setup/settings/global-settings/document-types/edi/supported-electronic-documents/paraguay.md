---
description: "Paraguay DTE, SIFEN i SIFEN 150 to skonfigurowane oznaczenia."
---

# Paragwaj

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Paragwaj, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_paraguay/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_paraguay/v2/pl.vtt)

## Warianty i ograniczenia wersji

Paraguay DTE, SIFEN i SIFEN 150 to skonfigurowane oznaczenia.

**Składnia:** XML

Wpisy klasyfikacji not kredytowych nie mają dedykowanych pakietów ekstrakcji w sprawdzonej konfiguracji. Zweryfikuj faktycznie używane mapowanie i nie traktuj tych oznaczeń jako zamiennych.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `PARAGUAY DTE` | `CREDIT_NOTE` | C / — / — / — |
| `PARAGUAY SIFEN` | `CREDIT_NOTE` | C / — / — / — |
| `PARAGUAY DTE` | `INVOICE` | C / T / P / E |
| `PARAGUAY SIFEN` | `INVOICE` | C / T / P / E |
| `PARAGUAY SIFEN 150` | `INVOICE` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-paraguay-pl.png" alt="Lista E-Doc w Ustawieniach z formatem PARAGUAY SIFEN 150 i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇵🇾 PARAGUAY DTE](paraguay-sifen.md)

---
description: "Peru CPE ma wpisy ogólne oraz UBL 2.0 i UBL 2.1. Factura Electronica to kolejne oznaczenie."
---

# Peru

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Peru, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_peru/v2/pl.vtt)

## Warianty i ograniczenia wersji

Peru CPE ma wpisy ogólne oraz UBL 2.0 i UBL 2.1. Factura Electronica to kolejne oznaczenie.

**Składnia:** UBL XML

Wybierz rzeczywistą wersję UBL i strukturę dokumentu. Przetworzenie pliku nie dowodzi akceptacji przez SUNAT.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `PERU CPE` | `INVOICE` | C / T / P / E |
| `PERU CPE UBL 2.0` | `INVOICE` | C / T / P / E |
| `PERU CPE UBL 2.1` | `INVOICE` | C / T / P / E |
| `PERU FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-peru-pl.png" alt="Lista E-Doc w Ustawieniach z formatem PERU CPE UBL 2.1 i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇵🇪 PERU CPE](peru-cpe.md)

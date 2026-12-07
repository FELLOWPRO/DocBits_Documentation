---
description: "Chile DTE ma wpisy faktur, not kredytowych i dokumentów wysyłkowych."
---

# Chile

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Chile, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/pl.vtt)

## Warianty i ograniczenia wersji

Chile DTE ma wpisy faktur, not kredytowych i dokumentów wysyłkowych.

**Składnia:** XML

Wybierz typ dokumentu biznesowego przed sprawdzeniem pól. Faktury, noty kredytowe i informacje o dostawie używają różnych mapowań.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `CHILE DTE FACTURA` | `INVOICE` | C / T / P / E |
| `CHILE DTE GUIA DESPACHO` | `DELIVERY_NOTE` | C / T / P / E |
| `CHILE DTE NOTA CREDITO` | `CREDIT_NOTE` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

### Dodatkowe oznaczenia konfiguracji

Te oznaczenia mają wpisy konfiguracji, ale nie mają samodzielnej reguły klasyfikacji w sprawdzonym katalogu. Ogólna rodzina lub doprecyzowanie tożsamości formatu może wybrać zgodną ścieżkę. Sama ich obecność nie potwierdza automatycznego wykrywania danej publikacji lub profilu.

- `CHILE DTE`
- `CHILE FACTURA ELECTRONICA`

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-chile-pl.png" alt="Lista E-Doc w Ustawieniach z formatem CHILE DTE FACTURA i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇨🇱 CHILE DTE](chile-dte.md)

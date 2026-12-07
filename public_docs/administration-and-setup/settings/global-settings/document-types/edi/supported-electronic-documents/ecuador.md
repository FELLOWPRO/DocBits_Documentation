---
description: "Ecuador SRI ma wpisy ogólne oraz 1.0.0, 1.1.0, 2.0.0 i 2.1.0. Withholding (podatek u źródła) jest osobnym typem dokumentu."
---

# Ekwador

Ta strona zawiera listę formatów dokumentów elektronicznych dla kraju: Ekwador, które skonfigurowano w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz informację, które komponenty konfiguracji istnieją dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdź-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_ecuador/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_ecuador/v2/pl.vtt)

## Warianty i ograniczenia wersji

Ecuador SRI ma wpisy ogólne oraz 1.0.0, 1.1.0, 2.0.0 i 2.1.0. Withholding (podatek u źródła) jest osobnym typem dokumentu.

**Składnia:** XML

Wpis klasyfikacji not kredytowych nie ma dedykowanego pakietu ekstrakcji w sprawdzonym stanie. Sprawdź faktycznie używane mapowanie i typ dokumentu źródłowego.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `ECUADOR SRI` | `CREDIT_NOTE` | C / — / — / — |
| `ECUADOR FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |
| `ECUADOR SRI` | `INVOICE` | C / T / P / E |
| `ECUADOR SRI 1.0.0` | `INVOICE` | C / T / P / E |
| `ECUADOR SRI 1.1.0` | `INVOICE` | C / T / P / E |
| `ECUADOR SRI 2.0.0` | `INVOICE` | C / T / P / E |
| `ECUADOR SRI 2.1.0` | `INVOICE` | C / T / P / E |
| `SRI RETENCION` | `WITHHOLDING` | C / T / P / E |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md#odczyt-macierzy-komponentów-na-stronach-krajów).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-ecuador-pl.png" alt="Lista E-Doc w Ustawieniach z formatem ECUADOR SRI 2.1.0 i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

- [🇪🇨 Ecuador SRI](ecuador-sri.md)

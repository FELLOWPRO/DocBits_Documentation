---
description: "Argentina AFIP i Factura Electronica to skonfigurowane oznaczenia."
---

# Argentyna

Ta strona wymienia formaty dokumentów elektronicznych Argentyny skonfigurowane w DocBits, dokładne oznaczenia formatów do wyszukania w Ustawieniach oraz istniejące dla każdego komponenty konfiguracji. Sposób sprawdzania i testowania formatu opisuje [przegląd](README.md).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/pl.vtt)

## Warianty i ograniczenia wersji

Argentina AFIP i Factura Electronica to skonfigurowane oznaczenia.

**Składnia:** XML

Wpis klasyfikacji not kredytowych istnieje, ale nie ma dedykowanego pakietu ekstrakcji. Zweryfikuj obowiązujące mapowanie i przetestuj na rzeczywistym przykładzie noty kredytowej.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zobacz [jak odczytywać macierz komponentów](README.md).

## Macierz sprawdzonych reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --- | --- | --- |
| `ARGENTINA AFIP` | `CREDIT_NOTE` | C / — / — / — |
| `ARGENTINA AFIP` | `INVOICE` | C / T / P / E |
| `ARGENTINA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = klasyfikacja, T = Transformacja, P = Podgląd, E = Ścieżki ekstrakcji. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [odczyt macierzy komponentów](README.md).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-argentina-pl.png" alt="Lista E-Doc w Ustawieniach z formatem ARGENTINA AFIP i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z jego komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przetestuj reprezentatywny plik źródłowy, zanim zaczniesz polegać na formacie, zgodnie z opisem w [Sprawdź format w swojej organizacji](README.md) i [Kontrole akceptacyjne](../credit-note-recognized-as-invoice.md).

## Powiązana dokumentacja formatu

* [🇦🇷 ARGENTINA AFIP](argentina-afip.md)
* [🇦🇷 ARGENTINA FACTURA ELECTRONICA](argentina-factura-electronica.md)

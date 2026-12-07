---
description: "Uruguay CFE ma wpisy ogólne oraz 24 i 25. Wymienione są też E-Factura i E-Nota Credito."
---

# Urugwaj

Ta strona wymienia formaty dokumentów elektronicznych skonfigurowane w DocBits dla kraju: Urugwaj, dokładne oznaczenia formatów do wyszukania w ustawieniach oraz komponenty konfiguracji dostępne dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdz-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/pl.vtt)

## Warianty i ograniczenia wersji

Uruguay CFE ma wpisy ogólne oraz 24 i 25. Wymienione są też E-Factura i E-Nota Credito.

**Składnia:** XML

Wpisy not kredytowych nie mają dedykowanych pakietów ekstrakcji w sprawdzonym stanie. Potwierdź wersję CFE i faktycznie używane mapowanie faktur lub not kredytowych.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zob. [jak czytać macierz komponentów](README.md).

## Sprawdzona macierz reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --------------------------- | ------------- | ----------------------------------- |
| `URUGUAY E-FACTURA`         | `CREDIT_NOTE` | C / — / — / —                       |
| `URUGUAY E-NOTA CREDITO`    | `CREDIT_NOTE` | C / — / — / —                       |
| `URUGUAY CFE`               | `INVOICE`     | C / T / P / E                       |
| `URUGUAY CFE 24`            | `INVOICE`     | C / T / P / E                       |
| `URUGUAY CFE 25`            | `INVOICE`     | C / T / P / E                       |
| `URUGUAY E-FACTURA`         | `INVOICE`     | C / T / P / E                       |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [jak czytać macierz komponentów](README.md).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-pl.png" alt="Lista E-Doc w Ustawieniach z formatem URUGUAY CFE 25 i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w sekcji [Sprawdź format w swojej organizacji](README.md#sprawdz-format-w-swojej-organizacji) oraz w sekcji [Kontrole akceptacyjne](README.md).

## Powiązana dokumentacja formatu

* [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
* [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)

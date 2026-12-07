---
description: "Turkey E-Fatura i E-Arsiv to osobne skonfigurowane rodziny."
---

# Turcja

Ta strona wymienia formaty dokumentów elektronicznych skonfigurowane w DocBits dla kraju: Turcja, dokładne oznaczenia formatów do wyszukania w ustawieniach oraz komponenty konfiguracji dostępne dla każdego z nich. Sposób sprawdzania i testowania formatu opisano w [przeglądzie](README.md#sprawdz-format-w-swojej-organizacji).

[Wszystkie kraje i zakres obsługi](README.md)

## Film objaśniający dla kraju

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/pl.mp4" %}

[Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_turkey/v2/pl.vtt)

## Warianty i ograniczenia wersji

Turkey E-Fatura i E-Arsiv to osobne skonfigurowane rodziny.

**Składnia:** UBL XML

Sprawdź profil źródłowy i strukturę dokumentu. Oznaczenie rodziny nie określa każdego wydania UBL-TR ani nie potwierdza dostarczenia przez platformę podatkową.

Tabele odzwierciedlają kontrolę konfiguracji z października 2026. Wymieniają dostępne reguły i komponenty konfiguracji, a nie certyfikację każdego pliku, wymogu prawnego czy wdrożenia produkcyjnego. Zob. [jak czytać macierz komponentów](README.md).

## Sprawdzona macierz reguł i komponentów

| Dokładne oznaczenie formatu | Typ dokumentu | Dostępne komponenty (C / T / P / E) |
| --------------------------- | ------------- | ----------------------------------- |
| `TURKEY E-ARSIV`            | `INVOICE`     | C / T / P / E                       |
| `TURKEY E-FATURA`           | `INVOICE`     | C / T / P / E                       |

C = klasyfikacja, T = Transformation, P = Preview, E = Extraction Paths. Myślnik oznacza, że dla tego formatu i typu dokumentu nie zgłoszono dedykowanego komponentu. Szczegóły: [jak czytać macierz komponentów](README.md).

## Znajdź mapowanie w DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-turkey-pl.png" alt="Lista E-Doc w Ustawieniach z formatem TURKEY E-FATURA i jego komponentami konfiguracji"><figcaption><p>Przykładowy format na liście E-Doc wraz z komponentami konfiguracji. Pozostałe wersje wymieniono w macierzy.</p></figcaption></figure>

## Przetestuj przed wdrożeniem

Przed poleganiem na formacie przetestuj reprezentatywny plik źródłowy, zgodnie z opisem w sekcji [Sprawdź format w swojej organizacji](README.md#sprawdz-format-w-swojej-organizacji) oraz w sekcji [Kontrole akceptacyjne](README.md).

## Powiązana dokumentacja formatu

* [🇹🇷 TURKEY E-ARSIV](turkey-e-arsiv.md)
* [🇹🇷 TURKEY E-FATURA](turkey-e-fatura.md)

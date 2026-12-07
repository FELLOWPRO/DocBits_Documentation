---
description: Obsługa dokumentu elektronicznego KOREA NTS w DocBits
---

# 🇰🇷 KOREA NTS

Skorzystaj z tej strony, gdy otrzymujesz koreańskie dokumenty podatkowe w strukturze XML Krajowej Służby Podatkowej (NTS). DocBits odczytuje XML jako dane ustrukturyzowane i używa go do podglądu oraz pól faktury.

{% hint style="info" %}
DocBits odczytuje plik, pokazuje go w podglądzie i wypełnia pola faktury. Nie przesyła niczego do koreańskiej platformy podatkowej, a pomyślnie odczytany plik nie jest dowodem, że koreańska platforma podatkowa go zaakceptowała. Korea NTS i [Korea E-Tax Invoice](korea-e-tax-invoice.md) to osobne wpisy bez numeru wydania, dlatego porównaj strukturę XML swojego pliku z wpisem.
{% endhint %}

| Właściwość           | Wartość                                   |
| -------------------- | ----------------------------------------- |
| **Kraj / Region**    | Korea Południowa                          |
| **Typy dokumentów**  | Faktura podatkowa, Paragon gotówkowy      |
| **Format**           | XML                                       |
| **Standard**         | NTS (Krajowa Służba Podatkowa)            |

Korea NTS oznacza szerszy system dokumentów elektronicznych Krajowej Służby Podatkowej, obejmujący faktury podatkowe, paragony gotówkowe i inne dokumenty podatkowe. DocBits przetwarza dokumenty NTS i wyodrębnia wszystkie standardowe pola, w tym numery rejestracyjne przedsiębiorstw, wartości dostaw i kwoty podatku.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `KOREA NTS`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Korea Południowa](korea.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Wpis nie ma numeru wydania. Dopasuj rzeczywistą strukturę XML swojego pliku i przetestuj reprezentatywne dokumenty.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Podgląd faktury Korea NTS w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Korea NTS</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Korea Południowa](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)

# Przypadki 12, 13: Opłata nagłówkowa - opłata za jednostkę w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę mieści się w dopuszczalnym zakresie tolerancji w porównaniu z zamówieniem.

## Działanie:

Przykładowe mapowanie przetwarza opłatę nagłówkową zgodnie z fakturą, stosując ją bez korekt.

## Przykład:

* **Zamówienie:**
  * Opłata nagłówkowa za jednostkę: 3,50 USD
  * Ilość: 1 200 szt.
  * Łączna kwota opłaty nagłówkowej: 4 200,00 USD
* **Otrzymana faktura:**
  * Opłata nagłówkowa za jednostkę: 3,55 USD — 1,43% powyżej wartości z zamówienia, w granicach skonfigurowanej tolerancji ±2%.
  * Ilość: 1 200 szt.
  * Łączna kwota opłaty nagłówkowej: 4 260,00 USD
* **Progi tolerancji:**
  * Tolerancja opłaty nagłówkowej za jednostkę: ±2%

Ponieważ opłata nagłówkowa za jednostkę (3,55 USD) mieści się w dopuszczalnym zakresie tolerancji wynoszącym 2% w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj opłatę nagłówkową za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę nagłówkową za jednostkę w wysokości 3,55 USD, ponieważ mieści się ona w zdefiniowanym limicie tolerancji.
2. **Przetwórz opłatę nagłówkową:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą opłaty nagłówkowej obliczoną na podstawie zafakturowanej opłaty jednostkowej i ilości:
   * **Łączna kwota opłaty nagłówkowej = Ilość × Opłata nagłówkowa za jednostkę**
   * **Łączna kwota opłaty nagłówkowej = 1 200 szt. × 3,55 USD = 4 260,00 USD**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję bez żadnych korekt, akceptując fakturę taką, jaka jest.

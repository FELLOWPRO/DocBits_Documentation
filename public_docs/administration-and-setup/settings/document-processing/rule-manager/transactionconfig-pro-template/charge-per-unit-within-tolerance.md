# Przypadki 12, 13: Pozycja opłaty - opłata za jednostkę w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata za jednostkę na fakturze mieści się w dopuszczalnym zakresie tolerancji w porównaniu z zamówieniem.

## Działanie:

Przykładowe mapowanie akceptuje opłatę za jednostkę zgodnie z fakturą i przetwarza transakcję bez korekt.

## Przykład:

* **Zamówienie:**
  * Opłata za jednostkę: 5,00 USD
  * Ilość: 500 szt.
  * Łączna kwota opłaty: 2 500,00 USD
* **Otrzymana faktura:**
  * Opłata za jednostkę: 5,10 USD — 2% powyżej wartości z zamówienia, w granicach skonfigurowanej tolerancji ±3%.
  * Ilość: 500 szt.
  * Łączna kwota opłaty: 2 550,00 USD
* **Progi tolerancji:**
  * Tolerancja opłaty za jednostkę: ±3%

Ponieważ opłata za jednostkę (5,10 USD) mieści się w dopuszczalnym zakresie tolerancji wynoszącym 3% w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj opłatę za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę za jednostkę 5,10 USD, ponieważ mieści się ona w zdefiniowanym limicie tolerancji.
2. **Przetwórz transakcję:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą opłaty obliczoną na podstawie zafakturowanej opłaty za jednostkę i ilości:
   * **Łączna kwota opłaty = Ilość × Opłata za jednostkę**
   * **Łączna kwota opłaty = 500 szt. × 5,10 USD = 2 550,00 USD**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję bez żadnych korekt, akceptując fakturę taką, jaka jest.

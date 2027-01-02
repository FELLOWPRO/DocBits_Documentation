# Przypadek 14: Pozycja opłaty - opłata za jednostkę poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata za jednostkę jest poza tolerancją, ale została zatwierdzona.

## Działanie:

Przykładowe mapowanie akceptuje opłatę za jednostkę i stosuje zatwierdzone opłaty, odpowiednio przetwarzając transakcję.

## Przykład:

* **Zamówienie:**
  * Opłata za jednostkę: 4,50 USD
  * Ilość: 1 000 szt.
  * Łączna kwota opłaty: 4 500,00 USD
* **Otrzymana faktura:**
  * Opłata za jednostkę: 5,00 USD — 11,11% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±5%. Odchylenie zatwierdzono.
  * Ilość: 1 000 szt.
  * Łączna kwota opłaty: 5 000,00 USD
* **Progi tolerancji:**
  * Tolerancja opłaty za jednostkę: ±5%

Ponieważ opłata za jednostkę (5,00 USD) jest poza dopuszczalnym zakresem tolerancji wynoszącym 5%, ale została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną opłatę za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę za jednostkę 5,00 USD, ponieważ została zatwierdzona mimo przekroczenia limitu tolerancji.
2. **Przetwórz transakcję:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonej opłaty za jednostkę i ilości:
   * **Łączna kwota opłaty = Ilość × Zatwierdzona opłata za jednostkę**
   * **Łączna kwota opłaty = 1 000 szt. × 5,00 USD = 5 000,00 USD**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję z zatwierdzonymi opłatami, uwzględniając łączną kwotę 5 000,00 USD.

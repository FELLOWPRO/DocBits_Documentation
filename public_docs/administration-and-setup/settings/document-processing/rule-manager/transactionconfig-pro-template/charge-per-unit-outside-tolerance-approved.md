# Przypadek 14: Opłata nagłówkowa - opłata za jednostkę poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę jest poza tolerancją, ale została zatwierdzona.

## Działanie:

Przykładowe mapowanie przetwarza zatwierdzoną opłatę za jednostkę, stosując ją w transakcji.

## Przykład:

* **Zamówienie:**
  * Opłata nagłówkowa za jednostkę: 2,50 USD
  * Ilość: 2 000 szt.
  * Łączna kwota opłaty nagłówkowej: 5 000,00 USD
* **Otrzymana faktura:**
  * Opłata nagłówkowa za jednostkę: 3,00 USD — 20% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±5%. Odchylenie zatwierdzono.
  * Ilość: 2 000 szt.
  * Łączna kwota opłaty nagłówkowej: 6 000,00 USD
* **Progi tolerancji:**
  * Tolerancja opłaty nagłówkowej za jednostkę: ±5%

Ponieważ opłata nagłówkowa za jednostkę (3,00 USD) przekracza dopuszczalny zakres tolerancji wynoszący 5%, ale została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną opłatę nagłówkową za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę nagłówkową za jednostkę 3,00 USD, ponieważ została zatwierdzona mimo przekroczenia limitu tolerancji.
2. **Przetwórz opłatę nagłówkową:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonej opłaty za jednostkę i ilości:
   * **Łączna kwota opłaty nagłówkowej = Ilość × Zatwierdzona opłata nagłówkowa za jednostkę**
   * **Łączna kwota opłaty nagłówkowej = 2 000 szt. × 3,00 USD = 6 000,00 USD**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję z zatwierdzonymi opłatami, uwzględniając łączną kwotę 6 000,00 USD.

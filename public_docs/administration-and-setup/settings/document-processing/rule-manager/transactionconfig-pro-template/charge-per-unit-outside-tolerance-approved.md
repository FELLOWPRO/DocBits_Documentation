# Przypadek 14: Opłata nagłówkowa - opłata za jednostkę poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę jest poza tolerancją, ale została zatwierdzona.

## Działanie:

Przykładowe mapowanie przetwarza zatwierdzoną opłatę za jednostkę, stosując ją w transakcji.

## Przykład:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $2.50
  * Quantity: 2,000 units
  * Total Header Charge Amount: $5,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.00 — 20% powyżej wartości z PO, poza skonfigurowaną tolerancją ±5%; zatwierdzona.
  * Quantity: 2,000 units
  * Total Header Charge Amount: $6,000.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Ponieważ opłata nagłówkowa za jednostkę ($3.00) przekracza dopuszczalny zakres tolerancji wynoszący 5%, ale została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną opłatę nagłówkową za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę nagłówkową za jednostkę $3.00, ponieważ została zatwierdzona mimo przekroczenia limitu tolerancji.
2. **Przetwórz opłatę nagłówkową:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonej opłaty za jednostkę i ilości:
   * **Total Header Charge Amount = Quantity × Approved Header Charge Per Unit**
   * **Total Header Charge Amount = 2,000 units × $3.00 = $6,000.00**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję z zatwierdzonymi opłatami, uwzględniając łączną kwotę $6,000.00.

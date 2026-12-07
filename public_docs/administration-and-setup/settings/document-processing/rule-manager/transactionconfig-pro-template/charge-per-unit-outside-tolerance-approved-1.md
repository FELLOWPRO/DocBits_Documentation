# Przypadek 14: Pozycja opłaty - opłata za jednostkę poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata za jednostkę jest poza tolerancją, ale została zatwierdzona.

## Działanie:

Przykładowe mapowanie akceptuje opłatę za jednostkę i stosuje zatwierdzone opłaty, odpowiednio przetwarzając transakcję.

## Przykład:

* **Purchase Order (PO):**
  * Charge Per Unit: $4.50
  * Quantity: 1,000 units
  * Total Charge Amount: $4,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.00 — 11.11% powyżej wartości z PO, poza skonfigurowaną tolerancją ±5%; zatwierdzona.
  * Quantity: 1,000 units
  * Total Charge Amount: $5,000.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±5%

Ponieważ opłata za jednostkę ($5.00) jest poza dopuszczalnym zakresem tolerancji wynoszącym 5%, ale została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną opłatę za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę za jednostkę $5.00, ponieważ została zatwierdzona mimo przekroczenia limitu tolerancji.
2. **Przetwórz transakcję:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonej opłaty za jednostkę i ilości:
   * **Total Charge Amount = Quantity × Approved Charge Per Unit**
   * **Total Charge Amount = 1,000 units × $5.00 = $5,000.00**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję z zatwierdzonymi opłatami, uwzględniając łączną kwotę $5,000.00.

# Przypadki 12, 13: Pozycja opłaty - opłata za jednostkę w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata za jednostkę na fakturze mieści się w dopuszczalnym zakresie tolerancji w porównaniu z zamówieniem.

## Działanie:

Przykładowe mapowanie akceptuje opłatę za jednostkę zgodnie z fakturą i przetwarza transakcję bez korekt.

## Przykład:

* **Purchase Order (PO):**
  * Charge Per Unit: $5.00
  * Quantity: 500 units
  * Total Charge Amount: $2,500.00
* **Invoice Received:**
  * Charge Per Unit: $5.10 — 2% powyżej wartości z PO, w granicach skonfigurowanej tolerancji ±3%.
  * Quantity: 500 units
  * Total Charge Amount: $2,550.00
* **Tolerance Levels:**
  * Charge Per Unit Tolerance: ±3%

Ponieważ opłata za jednostkę ($5.10) mieści się w dopuszczalnym zakresie tolerancji wynoszącym 3% w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj opłatę za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę za jednostkę $5.10, ponieważ mieści się ona w zdefiniowanym limicie tolerancji.
2. **Przetwórz transakcję:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą opłaty obliczoną na podstawie zafakturowanej opłaty za jednostkę i ilości:
   * **Total Charge Amount = Quantity × Charge Per Unit**
   * **Total Charge Amount = 500 units × $5.10 = $2,550.00**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję bez żadnych korekt, akceptując fakturę taką, jaka jest.

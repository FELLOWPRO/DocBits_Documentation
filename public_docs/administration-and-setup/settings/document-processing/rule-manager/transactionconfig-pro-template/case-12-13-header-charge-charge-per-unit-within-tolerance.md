# Przypadki 12, 13: Opłata nagłówkowa - opłata za jednostkę w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę mieści się w dopuszczalnym zakresie tolerancji w porównaniu z zamówieniem.

## Działanie:

Przykładowe mapowanie przetwarza opłatę nagłówkową zgodnie z fakturą, stosując ją bez korekt.

## Przykład:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $3.50
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,200.00
* **Invoice Received:**
  * Header Charge Per Unit: $3.55 — 1.43% powyżej wartości z PO, w granicach skonfigurowanej tolerancji ±2%.
  * Quantity: 1,200 units
  * Total Header Charge Amount: $4,260.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±2%

Ponieważ opłata nagłówkowa za jednostkę ($3.55) mieści się w dopuszczalnym zakresie tolerancji wynoszącym 2% w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj opłatę nagłówkową za jednostkę:** Przykładowe mapowanie akceptuje zafakturowaną opłatę nagłówkową za jednostkę w wysokości $3.55, ponieważ mieści się ona w zdefiniowanym limicie tolerancji.
2. **Przetwórz opłatę nagłówkową:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą opłaty nagłówkowej obliczoną na podstawie zafakturowanej opłaty jednostkowej i ilości:
   * **Total Header Charge Amount = Quantity × Header Charge Per Unit**
   * **Total Header Charge Amount = 1,200 units × $3.55 = $4,260.00**
3. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza transakcję bez żadnych korekt, akceptując fakturę taką, jaka jest.

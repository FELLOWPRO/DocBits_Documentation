# Linie podatkowe

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Obsługuje rozbieżności w kwotach podatku między fakturą a zamówieniem.

## Działanie:

Przykładowe mapowanie dostosowuje linie podatkowe zgodnie z zatwierdzonymi stawkami i kwotami podatku. Sprawdź wynik pod kątem obowiązujących wymogów podatkowych.

## Przykład:

* **Purchase Order (PO):**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 8%
  * Expected Tax Amount: $800.00
  * Total Amount with Tax: $10,800.00
* **Invoice Received:**
  * Subtotal Amount: $10,000.00
  * Tax Rate: 10% (rozbieżność)
  * Invoiced Tax Amount: $1,000.00
  * Total Amount with Tax: $11,000.00

Ponieważ stawka podatku na fakturze (10%) różni się od oczekiwanej stawki (8%) i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć zafakturowaną stawkę podatku:** Przykładowe mapowanie nie akceptuje stawki 10%, ponieważ nie odpowiada ona zatwierdzonej stawce z zamówienia.
2. **Dostosuj stawkę podatku:** Przykładowe mapowanie dostosowuje stawkę podatku do zatwierdzonej stawki z zamówienia.
   * Adjusted Tax Rate = 8% (z PO)
3. **Oblicz ponownie kwotę podatku:** Przykładowe mapowanie ponownie oblicza kwotę podatku na podstawie skorygowanej stawki:
   * **Corrected Tax Amount = Subtotal Amount × Adjusted Tax Rate**
   * **Corrected Tax Amount = $10,000.00 × 8% = $800.00**
4. **Oblicz ponownie łączną kwotę:** Przykładowe mapowanie ponownie oblicza łączną kwotę z podatkiem:
   * **Corrected Total Amount with Tax = Subtotal Amount + Corrected Tax Amount**
   * **Corrected Total Amount with Tax = $10,000.00 + $800.00 = $10,800.00**
5. **Zmapuj różnicę:** Jeśli przewiduje to mapowanie eksportu, nadwyżkę podatku można zmapować na notę uznaniową lub obciążeniową:
   * **Overcharged Tax = Original Invoice Tax Amount - Corrected Tax Amount**
   * **Overcharged Tax = $1,000.00 - $800.00 = $200.00**
6. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną kwotą podatku $800.00 i łączną kwotą $10,800.00 oraz, jeśli zostało to zmapowane, obsługuje rozbieżność podatku $200.00 jako notę uznaniową lub obciążeniową.

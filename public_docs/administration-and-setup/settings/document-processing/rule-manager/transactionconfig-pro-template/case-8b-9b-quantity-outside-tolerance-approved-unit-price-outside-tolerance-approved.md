# Przypadki 8b, 9b: Ilość poza tolerancją (zatwierdzona), cena jednostkowa poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa są poza zakresem tolerancji, ale zostały zatwierdzone.

## Działanie:

Przykładowe mapowanie przetwarza transakcję z użyciem wartości z faktury zarówno dla ilości, jak i ceny jednostkowej, stosując niezbędne korekty lub opłaty pozycyjne.

## Przykład:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $25.00 per unit
  * Total Amount: $5,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% powyżej wartości z PO, poza skonfigurowaną tolerancją ±5%; zatwierdzona.
  * Unit Price: $27.00 per unit — 8% powyżej wartości z PO, poza skonfigurowaną tolerancją ±2%; zatwierdzona.
  * Total Amount: $5,940.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Ponieważ zarówno ilość (220 units), jak i cena jednostkowa ($27.00) przekraczają dopuszczalne limity tolerancji, ale zostały zatwierdzone, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną ilość:** Przykładowe mapowanie akceptuje zafakturowaną ilość 220 units, ponieważ została zatwierdzona mimo wykroczenia poza zakres tolerancji.
2. **Zaakceptuj zatwierdzoną cenę jednostkową:** Przykładowe mapowanie akceptuje zafakturowaną cenę jednostkową $27.00 per unit, ponieważ została zatwierdzona mimo wykroczenia poza zakres tolerancji.
3. **Oblicz łączną kwotę:** Przykładowe mapowanie oblicza łączną kwotę na podstawie zatwierdzonych wartości z faktury:
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 220 units × $27.00 per unit = $5,940.00**
4. **Zastosuj niezbędne korekty lub opłaty pozycyjne:** W razie potrzeby przykładowe mapowanie może zastosować dodatkowe opłaty pozycyjne lub korekty zgodnie z zasadami organizacji dotyczącymi obsługi zatwierdzonych odchyleń.
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonych wartości zarówno ilości, jak i ceny jednostkowej, finalizując transakcję na łączną kwotę $5,940.00.

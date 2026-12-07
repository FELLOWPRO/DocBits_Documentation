# Przypadek 7: Ilość w granicach tolerancji, cena jednostkowa poza tolerancją (dodatnia, odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość mieści się w tolerancji, ale cena jednostkowa przekracza dopuszczalny zakres (tolerancja dodatnia) i nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie odrzuca cenę jednostkową z faktury, dostosowuje ją do zamówienia i, jeśli przewiduje to mapowanie eksportu, mapuje nadwyżkę na notę obciążeniową lub uznaniową.

## Przykład:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $15.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 198 units — 1% poniżej wartości z PO, w granicach skonfigurowanej tolerancji ±2%.
  * Unit Price: $17.00 per unit — 13.33% powyżej wartości z PO, poza skonfigurowaną tolerancją ±1%; odrzucona.
  * Total Amount: $3,366.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±2%
  * Unit Price Tolerance: ±1%

Ponieważ ilość (198 units) mieści się w dopuszczalnym zakresie tolerancji, a cena jednostkowa ($17.00) przekracza dopuszczalną tolerancję i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć cenę jednostkową z faktury:** Przykładowe mapowanie nie akceptuje zafakturowanej ceny jednostkowej $17.00.
2. **Dostosuj cenę jednostkową:** Przykładowe mapowanie dostosowuje cenę jednostkową do ceny jednostkowej z pierwotnego zamówienia.
   * Adjusted Unit Price = $15.00 (z PO)
3. **Oblicz skorygowaną łączną kwotę:** Przykładowe mapowanie ponownie oblicza łączną kwotę, używając skorygowanej ceny jednostkowej.
   * **Corrected Total Amount = Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 198 units × $15.00 per unit = $2,970.00**
4. **Zmapuj różnicę:** Jeśli przewiduje to mapowanie eksportu, nadwyżkę można zmapować na notę obciążeniową lub uznaniową.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $3,366.00 - $2,970.00 = $396.00**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną łączną kwotą $2,970.00 i, jeśli zostało to zmapowane, obsługuje nadwyżkę $396.00 jako notę obciążeniową lub uznaniową.

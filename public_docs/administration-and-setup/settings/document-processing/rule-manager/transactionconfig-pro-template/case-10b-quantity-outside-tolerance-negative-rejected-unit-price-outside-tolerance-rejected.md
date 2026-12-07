# Przypadek 10b: Ilość za mała i cena poza tolerancją — odrzucenie

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa wykraczają poza tolerancję i żadna z nich nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie odrzuca dane faktury, dostosowuje wartości do zamówienia i, jeśli przewiduje to mapowanie eksportu, mapuje różnicę na notę debetową lub kredytową.

## Przykład:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Ponieważ zarówno ilość (140 jednostek), jak i cena jednostkowa ($33.00) wykraczają poza dopuszczalne granice tolerancji i żadna z nich nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć dane do faktury:** Przykładowe mapowanie nie akceptuje zafakturowanej ilości lub ceny jednostkowej ze względu na ich odchylenie od granic tolerancji.
2. **Dostosuj ilość:** Przykładowe mapowanie dostosowuje ilość, aby odpowiadała pierwotnej ilości zamówienia.
   * Adjusted Quantity = 150 units (from PO)
3. **Dostosuj cenę jednostkową:** Przykładowe mapowanie dostosowuje cenę jednostkową, aby odpowiadała cenie jednostkowej pierwotnego zamówienia zakupu.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Przelicz kwotę całkowitą:** Przykładowe mapowanie przelicza całkowitą kwotę na podstawie skorygowanej ilości i ceny jednostkowej:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Zmapuj różnicę:** Ponieważ pierwotna suma faktury była wyższa niż suma skorygowana, zawyżoną kwotę można zmapować na notę debetową lub kredytową, jeśli przewiduje to mapowanie eksportu.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę na skorygowaną łączną kwotę $4,500.00 i, jeśli zmapowano, obsługuje zawyżenie o $120.00 jako notę debetową lub kredytową.

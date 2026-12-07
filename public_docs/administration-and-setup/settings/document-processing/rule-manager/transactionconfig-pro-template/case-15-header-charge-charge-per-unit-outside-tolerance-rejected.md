# Przypadek 15: Opłata nagłówkowa - opłata za jednostkę poza tolerancją (odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę wykracza poza tolerancję i nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie dostosowuje opłatę nagłówkową do zamówienia, odpowiednio przetwarza transakcję i, jeśli przewiduje to mapowanie eksportu, mapuje różnicę na notę obciążeniową lub uznaniową.

## Przykład:

* **Purchase Order (PO):**
  * Header Charge Per Unit: $4.00
  * Quantity: 1,500 units
  * Total Header Charge Amount: $6,000.00
* **Invoice Received:**
  * Header Charge Per Unit: $5.00 — 25% powyżej wartości z PO, poza skonfigurowaną tolerancją ±5%; odrzucona.
  * Quantity: 1,500 units
  * Total Header Charge Amount: $7,500.00
* **Tolerance Levels:**
  * Header Charge Per Unit Tolerance: ±5%

Ponieważ opłata nagłówkowa za jednostkę ($5.00) przekracza dopuszczalny zakres tolerancji wynoszący 5% i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć zafakturowaną opłatę nagłówkową za jednostkę:** Przykładowe mapowanie nie akceptuje zafakturowanej opłaty nagłówkowej za jednostkę w wysokości $5.00, ponieważ odchylenie przekracza limit tolerancji.
2. **Dostosuj opłatę nagłówkową za jednostkę:** Przykładowe mapowanie dostosowuje opłatę za jednostkę do pierwotnego zamówienia lub do zatwierdzonej opłaty za jednostkę:
   * Adjusted Header Charge Per Unit = $4.00 (z PO)
3. **Oblicz ponownie łączną kwotę opłaty nagłówkowej:** Przykładowe mapowanie ponownie oblicza łączną kwotę opłaty na podstawie skorygowanej opłaty jednostkowej:
   * **Corrected Total Header Charge Amount = Quantity × Adjusted Header Charge Per Unit**
   * **Corrected Total Header Charge Amount = 1,500 units × $4.00 = $6,000.00**
4. **Zmapuj różnicę:** Ponieważ pierwotna suma faktury była wyższa niż suma skorygowana, nadwyżkę można zmapować na notę obciążeniową lub uznaniową, jeśli przewiduje to mapowanie eksportu:
   * **Overcharged Amount = Original Invoice Total - Corrected Total Header Charge Amount**
   * **Overcharged Amount = $7,500.00 - $6,000.00 = $1,500.00**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną łączną kwotą opłaty wynoszącą $6,000.00 i, jeśli zostało to zmapowane, obsługuje nadwyżkę $1,500.00 jako notę obciążeniową lub uznaniową.

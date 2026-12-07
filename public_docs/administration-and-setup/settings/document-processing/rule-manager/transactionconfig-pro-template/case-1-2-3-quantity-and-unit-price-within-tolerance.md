# Przypadek 1, 2, 3: Ilość i cena jednostkowa w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa na fakturze mieszczą się w akceptowalnym przedziale tolerancji w porównaniu do zamówienia.

## Działanie:

Przykładowe mapowanie akceptuje wartości faktur i oblicza łączną kwotę na podstawie podanej ilości i ceny jednostkowej.

## Przykład:

**Purchase Order (PO):**

Quantity: 100 units

Unit Price: $10.00 per unit

Total Amount: $1,000.00

**Invoice Received:**

Quantity: 101 units — 1% above the PO value, within the configured ±2% tolerance.

Unit Price: $10.05 per unit — 0.5% above the PO value, within the configured ±1% tolerance.

Total Amount: $1,015.05

**Tolerance Levels:**

Quantity Tolerance: ±2%

Unit Price Tolerance: ±1%


Ponieważ ilość (101 sztuk) i cena jednostkowa ($10.05) mieszczą się w dopuszczalnych poziomach tolerancji w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:


1. **Zaakceptuj wartości z faktury:** Ilość i cena jednostkowa na fakturze są akceptowane jako ważne, ponieważ mieszczą się w zdefiniowanych granicach tolerancji.

2. **Oblicz kwotę całkowitą:** Całkowita kwota jest obliczana przy użyciu zaakceptowanych wartości:

* Total Amount = Quantity × Unit Price

* Total Amount = 101 units × $10.05 per unit = $1,015.05

3. **Przetwórz fakturę:** Faktura zostanie przetworzona na łączną kwotę $1,015.05, a zapisy finansowe zostaną odpowiednio zaktualizowane.

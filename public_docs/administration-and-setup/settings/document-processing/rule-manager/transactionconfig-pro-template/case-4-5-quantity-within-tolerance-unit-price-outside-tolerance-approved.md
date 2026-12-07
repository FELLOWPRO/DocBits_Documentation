# Przypadki 4, 5: Ilość w granicach tolerancji, cena jednostkowa poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość na fakturze mieści się w tolerancji, ale cena jednostkowa wykracza poza dopuszczalny zakres tolerancji. Odchylenie ceny jednostkowej zostało jednak sprawdzone i zatwierdzone przez uprawnione osoby.

## Działanie:

Przykładowe mapowanie dostosowuje cenę jednostkową do zamówienia i stosuje niezbędne opłaty pozycyjne w celu uwzględnienia różnicy.

## Przykład:

**Purchase Order (PO):**

Quantity: 100 units

Unit Price: $10.00 per unit

Total Amount: $1,000.00

**Invoice Received:**

Quantity: 100 units (w granicach tolerancji)

Unit Price: $11.00 per unit (poza tolerancją ±5%)

Total Amount: $1,100.00

**Tolerance Levels:**

Quantity Tolerance: ±2%

Unit Price Tolerance: ±5% (oczekiwany zakres: $9.50 do $10.50)

**Approval:**

* Cena jednostkowa $11.00 wykracza poza zakres tolerancji, ale została ręcznie zatwierdzona przez odpowiedni dział.

Ponieważ ilość mieści się w tolerancji, a cena jednostkowa wykracza poza tolerancję (choć została zatwierdzona), przykładowe mapowanie wykonuje następujące kroki:

1. **Dostosuj cenę jednostkową**: Przykładowe mapowanie przywraca cenę jednostkową z PO, ponieważ odchylenie zostało zatwierdzone:

* **Adjusted Unit Price = $10.00 per unit**

* **Adjusted Total Amount = 100 units × $10.00 per unit = $1,000.00**

2. **Zastosuj opłatę pozycyjną za różnicę**: Ponieważ zatwierdzona cena jednostkowa $11.00 jest wyższa niż cena jednostkowa z PO wynosząca $10.00, przykładowe mapowanie stosuje opłatę pozycyjną w celu uwzględnienia tej różnicy:

* **Line Charge Amount = (Approved Invoice Unit Price - PO Unit Price) × Quantity**

* **Line Charge Amount = ($11.00 - $10.00) × 100 units = $100.00**

3. **Przetwórz fakturę**: Przykładowe mapowanie przetwarza fakturę z następującymi wartościami:

* **Base Amount:** $1,000.00

* **Line Charge:** $100.00

* **Total Processed Amount:** $1,100.00

# Przypadek 11a: Ilość za duża — odrzucenie; cena w tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość na fakturze przekracza dopuszczalny zakres (dodatnia) i zostaje odrzucona, ale cena jednostkowa mieści się w tolerancji.

## Działanie:

Przykładowe mapowanie dostosowuje ilość do zatwierdzonego poziomu, zachowując cenę jednostkową i realizuje transakcję. Jakakolwiek nadwyżka jest odrzucana i nie fakturowana.

## Przykład:

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit Price: $8.00 per unit
  * Total Amount: $800.00
* **Invoice Received:**
  * Quantity: 110 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $8.00 per unit (within tolerance)
  * Total Amount: $880.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Ponieważ ilość (110 sztuk) przekracza akceptowalny limit tolerancji (dodatnie odchylenie 10%) i nie została zatwierdzona, ale cena jednostkowa ($8.00) mieści się w tolerancji, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć nadmiarową ilość:** Przykładowe mapowanie odrzuca ilość przekraczającą zatwierdzony poziom tolerancji.
2. **Dostosuj ilość:** Przykładowe mapowanie dostosowuje ilość, aby odpowiadała zatwierdzonemu poziomowi określonemu w zamówieniu.
   * Approved Quantity = 100 units (from PO)
3. **Utrzymaj cenę jednostkową:** Cena jednostkowa wynosząca $8.00 za jednostkę mieści się w granicach tolerancji i pozostaje niezmieniona.
4. **Przelicz kwotę całkowitą:** Przykładowe mapowanie oblicza całkowitą kwotę na podstawie zatwierdzonej ilości i zaakceptowanej ceny jednostkowej:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 100 units × $8.00 per unit = $800.00**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę na skorygowaną łączną kwotę $800.00, uwzględniającą jedynie zatwierdzoną ilość i cenę jednostkową. Nadwyżka wynosząca 10 sztuk jest odrzucana i nie fakturowana.

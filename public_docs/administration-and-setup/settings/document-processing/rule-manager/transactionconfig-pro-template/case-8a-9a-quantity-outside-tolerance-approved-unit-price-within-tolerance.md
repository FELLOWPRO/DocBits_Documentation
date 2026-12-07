# Przypadki 8a, 9a: Ilość poza tolerancją (zatwierdzona), cena jednostkowa w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość na fakturze jest poza dopuszczalną tolerancją, ale została zatwierdzona, natomiast cena jednostkowa pozostaje w granicach tolerancji.

## Działanie:

Przykładowe mapowanie akceptuje zatwierdzoną ilość oraz cenę jednostkową zgodnie z fakturą i odpowiednio przetwarza transakcję.

## Przykład:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $12.00 per unit
  * Total Amount: $1,800.00
* **Invoice Received:**
  * Quantity: 160 units — 6.67% powyżej wartości z PO, poza skonfigurowaną tolerancją ±5%; zatwierdzona.
  * Unit Price: $12.00 per unit (w granicach tolerancji)
  * Total Amount: $1,920.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Ponieważ ilość (160 units) przekracza dopuszczalny limit tolerancji, ale została zatwierdzona, a cena jednostkowa ($12.00) mieści się w dopuszczalnym zakresie, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną ilość:** Przykładowe mapowanie uwzględnia, że ilość została zatwierdzona mimo przekroczenia normalnego zakresu tolerancji.
2. **Zaakceptuj cenę jednostkową:** Cena jednostkowa $12.00 per unit mieści się w dopuszczalnej tolerancji, więc zostaje zaakceptowana zgodnie z fakturą.
3. **Przetwórz transakcję:** Przykładowe mapowanie oblicza łączną kwotę na podstawie zatwierdzonej ilości i ceny jednostkowej:
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 160 units × $12.00 per unit = $1,920.00**
4. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą $1,920.00, uwzględniającą zatwierdzoną ilość i zaakceptowaną cenę jednostkową.

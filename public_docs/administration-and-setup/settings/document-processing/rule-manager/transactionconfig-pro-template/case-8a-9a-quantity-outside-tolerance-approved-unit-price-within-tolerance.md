# Przypadki 8a, 9a: Ilość poza tolerancją (zatwierdzona), cena jednostkowa w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość na fakturze jest poza dopuszczalną tolerancją, ale została zatwierdzona, natomiast cena jednostkowa pozostaje w granicach tolerancji.

## Działanie:

Przykładowe mapowanie akceptuje zatwierdzoną ilość oraz cenę jednostkową zgodnie z fakturą i odpowiednio przetwarza transakcję.

## Przykład:

* **Zamówienie:**
  * Ilość: 150 szt.
  * Cena jednostkowa: 12,00 USD za sztukę
  * Kwota całkowita: 1 800,00 USD
* **Otrzymana faktura:**
  * Ilość: 160 szt. — 6,67% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±5%. Odchylenie zatwierdzono.
  * Cena jednostkowa: 12,00 USD za sztukę (w granicach tolerancji)
  * Kwota całkowita: 1 920,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±5%
  * Tolerancja ceny jednostkowej: ±2%

Ponieważ ilość (160 szt.) przekracza dopuszczalny limit tolerancji, ale została zatwierdzona, a cena jednostkowa (12,00 USD) mieści się w dopuszczalnym zakresie, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną ilość:** Przykładowe mapowanie uwzględnia, że ilość została zatwierdzona mimo przekroczenia normalnego zakresu tolerancji.
2. **Zaakceptuj cenę jednostkową:** Cena jednostkowa 12,00 USD za sztukę mieści się w dopuszczalnej tolerancji, więc zostaje zaakceptowana zgodnie z fakturą.
3. **Przetwórz transakcję:** Przykładowe mapowanie oblicza łączną kwotę na podstawie zatwierdzonej ilości i ceny jednostkowej:
   * **Kwota całkowita = Ilość × Cena jednostkowa**
   * **Kwota całkowita = 160 szt. × 12,00 USD za sztukę = 1 920,00 USD**
4. **Sfinalizuj fakturę:** Przykładowe mapowanie przetwarza fakturę z łączną kwotą 1 920,00 USD, uwzględniającą zatwierdzoną ilość i zaakceptowaną cenę jednostkową.

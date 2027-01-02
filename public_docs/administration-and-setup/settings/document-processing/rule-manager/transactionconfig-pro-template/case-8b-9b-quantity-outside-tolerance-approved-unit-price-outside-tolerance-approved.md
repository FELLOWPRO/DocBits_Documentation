# Przypadki 8b, 9b: Ilość poza tolerancją (zatwierdzona), cena jednostkowa poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa są poza zakresem tolerancji, ale zostały zatwierdzone.

## Działanie:

Przykładowe mapowanie przetwarza transakcję z użyciem wartości z faktury zarówno dla ilości, jak i ceny jednostkowej, stosując niezbędne korekty lub opłaty pozycyjne.

## Przykład:

* **Zamówienie:**
  * Ilość: 200 szt.
  * Cena jednostkowa: 25,00 USD za sztukę
  * Kwota całkowita: 5 000,00 USD
* **Otrzymana faktura:**
  * Ilość: 220 szt. — 10% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±5%. Odchylenie zatwierdzono.
  * Cena jednostkowa: 27,00 USD za sztukę — 8% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±2%. Odchylenie zatwierdzono.
  * Kwota całkowita: 5 940,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±5%
  * Tolerancja ceny jednostkowej: ±2%

Ponieważ zarówno ilość (220 szt.), jak i cena jednostkowa (27,00 USD) przekraczają dopuszczalne limity tolerancji, ale zostały zatwierdzone, przykładowe mapowanie wykonuje następujące kroki:

1. **Zaakceptuj zatwierdzoną ilość:** Przykładowe mapowanie akceptuje zafakturowaną ilość 220 szt., ponieważ została zatwierdzona mimo wykroczenia poza zakres tolerancji.
2. **Zaakceptuj zatwierdzoną cenę jednostkową:** Przykładowe mapowanie akceptuje zafakturowaną cenę jednostkową 27,00 USD za sztukę, ponieważ została zatwierdzona mimo wykroczenia poza zakres tolerancji.
3. **Oblicz łączną kwotę:** Przykładowe mapowanie oblicza łączną kwotę na podstawie zatwierdzonych wartości z faktury:
   * **Kwota całkowita = Ilość × Cena jednostkowa**
   * **Kwota całkowita = 220 szt. × 27,00 USD za sztukę = 5 940,00 USD**
4. **Zastosuj niezbędne korekty lub opłaty pozycyjne:** W razie potrzeby przykładowe mapowanie może zastosować dodatkowe opłaty pozycyjne lub korekty zgodnie z zasadami organizacji dotyczącymi obsługi zatwierdzonych odchyleń.
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę z użyciem zatwierdzonych wartości zarówno ilości, jak i ceny jednostkowej, finalizując transakcję na łączną kwotę 5 940,00 USD.

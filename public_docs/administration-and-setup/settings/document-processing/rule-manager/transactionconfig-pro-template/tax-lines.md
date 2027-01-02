# Linie podatkowe

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Obsługuje rozbieżności w kwotach podatku między fakturą a zamówieniem.

## Działanie:

Przykładowe mapowanie dostosowuje linie podatkowe zgodnie z zatwierdzonymi stawkami i kwotami podatku. Sprawdź wynik pod kątem obowiązujących wymogów podatkowych.

## Przykład:

* **Zamówienie:**
  * Kwota netto: 10 000,00 USD
  * Stawka podatku: 8%
  * Oczekiwana kwota podatku: 800,00 USD
  * Kwota brutto: 10 800,00 USD
* **Otrzymana faktura:**
  * Kwota netto: 10 000,00 USD
  * Stawka podatku: 10% (rozbieżność)
  * Kwota podatku na fakturze: 1 000,00 USD
  * Kwota brutto: 11 000,00 USD

Ponieważ stawka podatku na fakturze (10%) różni się od oczekiwanej stawki (8%) i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć zafakturowaną stawkę podatku:** Przykładowe mapowanie nie akceptuje stawki 10%, ponieważ nie odpowiada ona zatwierdzonej stawce z zamówienia.
2. **Dostosuj stawkę podatku:** Przykładowe mapowanie dostosowuje stawkę podatku do zatwierdzonej stawki z zamówienia.
   * Skorygowana stawka podatku = 8% (z zamówienia)
3. **Oblicz ponownie kwotę podatku:** Przykładowe mapowanie ponownie oblicza kwotę podatku na podstawie skorygowanej stawki:
   * **Skorygowana kwota podatku = Kwota netto × Skorygowana stawka podatku**
   * **Skorygowana kwota podatku = 10 000,00 USD × 8% = 800,00 USD**
4. **Oblicz ponownie łączną kwotę:** Przykładowe mapowanie ponownie oblicza łączną kwotę z podatkiem:
   * **Skorygowana kwota brutto = Kwota netto + Skorygowana kwota podatku**
   * **Skorygowana kwota brutto = 10 000,00 USD + 800,00 USD = 10 800,00 USD**
5. **Zmapuj różnicę:** Jeśli przewiduje to mapowanie eksportu, nadwyżkę podatku można zmapować na notę uznaniową lub obciążeniową:
   * **Zawyżona kwota podatku = Pierwotna kwota podatku na fakturze - Skorygowana kwota podatku**
   * **Zawyżona kwota podatku = 1 000,00 USD - 800,00 USD = 200,00 USD**
6. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną kwotą podatku 800,00 USD i łączną kwotą 10 800,00 USD oraz, jeśli zostało to zmapowane, obsługuje rozbieżność podatku 200,00 USD jako notę uznaniową lub obciążeniową.

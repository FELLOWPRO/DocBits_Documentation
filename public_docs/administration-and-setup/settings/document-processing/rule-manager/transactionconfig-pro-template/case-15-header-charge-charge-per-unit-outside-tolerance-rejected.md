# Przypadek 15: Opłata nagłówkowa - opłata za jednostkę poza tolerancją (odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Opłata nagłówkowa za jednostkę wykracza poza tolerancję i nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie dostosowuje opłatę nagłówkową do zamówienia, odpowiednio przetwarza transakcję i, jeśli przewiduje to mapowanie eksportu, mapuje różnicę na notę obciążeniową lub uznaniową.

## Przykład:

* **Zamówienie:**
  * Opłata nagłówkowa za jednostkę: 4,00 USD
  * Ilość: 1 500 szt.
  * Łączna kwota opłaty nagłówkowej: 6 000,00 USD
* **Otrzymana faktura:**
  * Opłata nagłówkowa za jednostkę: 5,00 USD — 25% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±5%. Odchylenie odrzucono.
  * Ilość: 1 500 szt.
  * Łączna kwota opłaty nagłówkowej: 7 500,00 USD
* **Progi tolerancji:**
  * Tolerancja opłaty nagłówkowej za jednostkę: ±5%

Ponieważ opłata nagłówkowa za jednostkę (5,00 USD) przekracza dopuszczalny zakres tolerancji wynoszący 5% i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć zafakturowaną opłatę nagłówkową za jednostkę:** Przykładowe mapowanie nie akceptuje zafakturowanej opłaty nagłówkowej za jednostkę w wysokości 5,00 USD, ponieważ odchylenie przekracza limit tolerancji.
2. **Dostosuj opłatę nagłówkową za jednostkę:** Przykładowe mapowanie dostosowuje opłatę za jednostkę do pierwotnego zamówienia lub do zatwierdzonej opłaty za jednostkę:
   * Skorygowana opłata nagłówkowa za jednostkę = 4,00 USD (z zamówienia)
3. **Oblicz ponownie łączną kwotę opłaty nagłówkowej:** Przykładowe mapowanie ponownie oblicza łączną kwotę opłaty na podstawie skorygowanej opłaty jednostkowej:
   * **Skorygowana łączna kwota opłaty nagłówkowej = Ilość × Skorygowana opłata nagłówkowa za jednostkę**
   * **Skorygowana łączna kwota opłaty nagłówkowej = 1 500 szt. × 4,00 USD = 6 000,00 USD**
4. **Zmapuj różnicę:** Ponieważ pierwotna suma faktury była wyższa niż suma skorygowana, nadwyżkę można zmapować na notę obciążeniową lub uznaniową, jeśli przewiduje to mapowanie eksportu:
   * **Kwota naliczona w nadmiarze = Pierwotna kwota faktury - Skorygowana łączna kwota opłaty nagłówkowej**
   * **Kwota naliczona w nadmiarze = 7 500,00 USD - 6 000,00 USD = 1 500,00 USD**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną łączną kwotą opłaty wynoszącą 6 000,00 USD i, jeśli zostało to zmapowane, obsługuje nadwyżkę 1 500,00 USD jako notę obciążeniową lub uznaniową.

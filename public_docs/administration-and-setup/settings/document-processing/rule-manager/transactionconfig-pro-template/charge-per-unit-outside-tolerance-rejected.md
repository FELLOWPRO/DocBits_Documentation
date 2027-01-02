# Przypadek 15: Opłata pozycji za jednostkę poza tolerancją (odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz

Opłata za jednostkę w pozycji jest poza tolerancją, a odchylenie nie zostało zatwierdzone. Ten przypadek dotyczy opłaty pozycji, a nie opłaty nagłówka.

## Przykładowe działanie

Mapowanie skonfigurowane tak, aby po odrzuceniu używać opłaty z zamówienia, zastąpiłoby opłatę jednostkową z faktury wartością z zamówienia. Każda osobna korekta, nota obciążeniowa lub uznaniowa zależy od mapowania eksportu i decyzji zatwierdzających.

## Przykład

* **Zamówienie zakupu (PO):**
  * Opłata pozycji za jednostkę: 4,00 USD
  * Ilość: 1 500 sztuk
  * Łączna opłata pozycji: 6 000,00 USD
* **Otrzymana faktura:**
  * Opłata pozycji za jednostkę: 5,00 USD — o 25% wyższa od wartości PO, poza skonfigurowaną tolerancją ±5%. Odchylenie odrzucono.
  * Ilość: 1 500 sztuk
  * Łączna opłata pozycji: 7 500,00 USD
* **Skonfigurowana tolerancja:** Opłata za jednostkę ±5%.

W tym przykładowym mapowaniu:

1. Odrzuć zafakturowaną opłatę 5,00 USD za jednostkę, ponieważ odchylenie 25% przekracza ±5% i nie zostało zatwierdzone.
2. Użyj opłaty z zamówienia wynoszącej 4,00 USD za jednostkę.
3. Przelicz łączną opłatę pozycji: **1 500 sztuk × 4,00 USD = 6 000,00 USD**.
4. Oblicz nadwyżkę na fakturze: **7 500,00 USD - 6 000,00 USD = 1 500,00 USD**.
5. Zastosuj skonfigurowaną obsługę różnicy. Nota uznaniowa na 1 500,00 USD jest jednym z możliwych wyników mapowania, a nie gwarantowanym działaniem systemu. Jej kwota, znak, typ dokumentu i wystawienie zależą od aktywnych reguł, mapowania eksportu i zatwierdzeń.

Sprawdź mapowanie opłat pozycji oraz wynikowe dokumenty księgowe przed użyciem scenariusza w środowisku produkcyjnym.

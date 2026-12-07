# Przypadek 6: Ilość w granicach tolerancji, cena jednostkowa poniżej tolerancji (odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz

Ilość mieści się w tolerancji, ale cena jednostkowa na fakturze jest poniżej dopuszczalnego zakresu, a odchylenie ceny nie zostało zatwierdzone.

## Przykładowe działanie

Mapowanie skonfigurowane tak, aby po odrzuceniu używać ceny z PO, zachowałoby ilość i zastąpiłoby cenę jednostkową z faktury ceną jednostkową z PO. To, czy powstała różnica daje korektę, notę obciążeniową, notę uznaniową, czy nie tworzy osobnego dokumentu, zależy od aktywnego mapowania i decyzji zatwierdzających. Dodatkowe opłaty nagłówkowe obowiązują tylko wtedy, gdy zostały jawnie skonfigurowane.

## Przykład

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit price: $10.00 per unit
  * Total: $1,000.00
* **Invoice received:**
  * Quantity: 100 units — rzeczywiste odchylenie ilości 0%, w granicach skonfigurowanej tolerancji ±2%.
  * Unit price: $9.00 — rzeczywiste odchylenie ceny -10%, poza skonfigurowaną tolerancją ±1%; odrzucona.
  * Total: $900.00
* **Configured tolerance levels:**
  * Quantity: ±2%
  * Unit price: ±1%

W tym ilustracyjnym mapowaniu:

1. Odrzuć cenę jednostkową z faktury w wysokości $9.00, ponieważ odchylenie ceny jest poza tolerancją i nie zostało zatwierdzone.
2. Użyj ceny jednostkowej z PO wynoszącej $10.00.
3. Oblicz ponownie przykładową sumę: **100 units × $10.00 = $1,000.00**.
4. Oblicz odchylenie ze znakiem jako sumę faktury minus ponownie obliczoną sumę: **$900.00 - $1,000.00 = -$100.00**.
5. Zastosuj skonfigurowane mapowanie eksportu i wynik zatwierdzenia. Wartość -$100.00 jest odchyleniem ze znakiem, a nie bezwarunkowym poleceniem wystawienia noty uznaniowej. Kwotę, znak i typ dokumentu każdej korekty określa mapowanie.

Nie należy interpretować tego przykładu jako noty uznaniowej, która automatycznie odwraca zaniżenie ceny. Przed użyciem reguły potwierdź zamierzone ujęcie księgowe w aktywnym mapowaniu eksportu.

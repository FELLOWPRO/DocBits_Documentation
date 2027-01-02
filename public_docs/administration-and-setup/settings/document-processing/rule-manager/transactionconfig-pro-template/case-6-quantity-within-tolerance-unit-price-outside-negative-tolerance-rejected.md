# Przypadek 6: Ilość w granicach tolerancji, cena jednostkowa poniżej tolerancji (odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz

Ilość mieści się w tolerancji, ale cena jednostkowa na fakturze jest poniżej dopuszczalnego zakresu, a odchylenie ceny nie zostało zatwierdzone.

## Przykładowe działanie

Mapowanie skonfigurowane tak, aby po odrzuceniu używać ceny z zamówienia, zachowałoby ilość i zastąpiłoby cenę jednostkową z faktury ceną jednostkową z zamówienia. To, czy powstała różnica daje korektę, notę obciążeniową, notę uznaniową, czy nie tworzy osobnego dokumentu, zależy od aktywnego mapowania i decyzji zatwierdzających. Dodatkowe opłaty nagłówkowe obowiązują tylko wtedy, gdy zostały jawnie skonfigurowane.

## Przykład

* **Zamówienie:**
  * Ilość: 100 szt.
  * Cena jednostkowa: 10,00 USD za sztukę
  * Razem: 1 000,00 USD
* **Otrzymana faktura:**
  * Ilość: 100 szt. — rzeczywiste odchylenie ilości 0%, w granicach skonfigurowanej tolerancji ±2%.
  * Cena jednostkowa: 9,00 USD — rzeczywiste odchylenie ceny -10%, poza skonfigurowaną tolerancją ±1%. Odchylenie odrzucono.
  * Razem: 900,00 USD
* **Skonfigurowane progi tolerancji:**
  * Ilość: ±2%
  * Cena jednostkowa: ±1%

W tym ilustracyjnym mapowaniu:

1. Odrzuć cenę jednostkową z faktury w wysokości 9,00 USD, ponieważ odchylenie ceny jest poza tolerancją i nie zostało zatwierdzone.
2. Użyj ceny jednostkowej z zamówienia wynoszącej 10,00 USD.
3. Oblicz ponownie przykładową sumę: **100 szt. × 10,00 USD = 1 000,00 USD**.
4. Oblicz odchylenie ze znakiem jako sumę faktury minus ponownie obliczoną sumę: **900,00 USD - 1 000,00 USD = -100,00 USD**.
5. Zastosuj skonfigurowane mapowanie eksportu i wynik zatwierdzenia. Wartość -100,00 USD jest odchyleniem ze znakiem, a nie bezwarunkowym poleceniem wystawienia noty uznaniowej. Kwotę, znak i typ dokumentu każdej korekty określa mapowanie.

Nie należy interpretować tego przykładu jako noty uznaniowej, która automatycznie odwraca zaniżenie ceny. Przed użyciem reguły potwierdź zamierzone ujęcie księgowe w aktywnym mapowaniu eksportu.

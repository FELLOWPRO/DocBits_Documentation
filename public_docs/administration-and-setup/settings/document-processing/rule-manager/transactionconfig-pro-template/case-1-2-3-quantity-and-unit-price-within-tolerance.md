# Przypadek 1, 2, 3: Ilość i cena jednostkowa w granicach tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa na fakturze mieszczą się w akceptowalnym przedziale tolerancji w porównaniu do zamówienia.

## Działanie:

Przykładowe mapowanie akceptuje wartości faktur i oblicza łączną kwotę na podstawie podanej ilości i ceny jednostkowej.

## Przykład:

**Zamówienie:**

Ilość: 100 szt.

Cena jednostkowa: 10,00 USD za sztukę

Kwota całkowita: 1 000,00 USD

**Otrzymana faktura:**

Ilość: 101 szt. — 1% powyżej wartości z zamówienia, w granicach ustalonej tolerancji ±2%.

Cena jednostkowa: 10,05 USD za sztukę — 0,5% powyżej wartości z zamówienia, w granicach ustalonej tolerancji ±1%.

Kwota całkowita: 1 015,05 USD

**Progi tolerancji:**

Tolerancja ilości: ±2%

Tolerancja ceny jednostkowej: ±1%


Ponieważ ilość (101 sztuk) i cena jednostkowa (10,05 USD) mieszczą się w dopuszczalnych poziomach tolerancji w porównaniu z zamówieniem, przykładowe mapowanie wykonuje następujące kroki:


1. **Zaakceptuj wartości z faktury:** Ilość i cena jednostkowa na fakturze są akceptowane jako ważne, ponieważ mieszczą się w zdefiniowanych granicach tolerancji.

2. **Oblicz kwotę całkowitą:** Całkowita kwota jest obliczana przy użyciu zaakceptowanych wartości:

* Kwota całkowita = Ilość × Cena jednostkowa

* Kwota całkowita = 101 szt. × 10,05 USD za sztukę = 1 015,05 USD

3. **Przetwórz fakturę:** Faktura zostanie przetworzona na łączną kwotę 1 015,05 USD, a zapisy finansowe zostaną odpowiednio zaktualizowane.

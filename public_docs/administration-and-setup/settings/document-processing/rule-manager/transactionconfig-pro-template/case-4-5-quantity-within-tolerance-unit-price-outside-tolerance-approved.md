# Przypadki 4, 5: Ilość w granicach tolerancji, cena jednostkowa poza tolerancją (zatwierdzona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość na fakturze mieści się w tolerancji, ale cena jednostkowa wykracza poza dopuszczalny zakres tolerancji. Odchylenie ceny jednostkowej zostało jednak sprawdzone i zatwierdzone przez uprawnione osoby.

## Działanie:

Przykładowe mapowanie dostosowuje cenę jednostkową do zamówienia i stosuje niezbędne opłaty pozycyjne w celu uwzględnienia różnicy.

## Przykład:

**Zamówienie:**

Ilość: 100 szt.

Cena jednostkowa: 10,00 USD za sztukę

Kwota całkowita: 1 000,00 USD

**Otrzymana faktura:**

Ilość: 100 szt. (w granicach tolerancji)

Cena jednostkowa: 11,00 USD za sztukę (poza tolerancją ±5%)

Kwota całkowita: 1 100,00 USD

**Progi tolerancji:**

Tolerancja ilości: ±2%

Tolerancja ceny jednostkowej: ±5% (oczekiwany zakres: 9,50 USD do 10,50 USD)

**Zatwierdzenie:**

* Cena jednostkowa 11,00 USD wykracza poza zakres tolerancji, ale została ręcznie zatwierdzona przez odpowiedni dział.

Ponieważ ilość mieści się w tolerancji, a cena jednostkowa wykracza poza tolerancję (choć została zatwierdzona), przykładowe mapowanie wykonuje następujące kroki:

1. **Dostosuj cenę jednostkową**: Przykładowe mapowanie przywraca cenę jednostkową z zamówienia, ponieważ odchylenie zostało zatwierdzone:

* **Skorygowana cena jednostkowa = 10,00 USD za sztukę**

* **Skorygowana kwota całkowita = 100 szt. × 10,00 USD za sztukę = 1 000,00 USD**

2. **Zastosuj opłatę pozycyjną za różnicę**: Ponieważ zatwierdzona cena jednostkowa 11,00 USD jest wyższa niż cena jednostkowa z zamówienia wynosząca 10,00 USD, przykładowe mapowanie stosuje opłatę pozycyjną w celu uwzględnienia tej różnicy:

* **Kwota opłaty za pozycję = (Zatwierdzona cena jednostkowa z faktury - Cena jednostkowa z zamówienia) × Ilość**

* **Kwota opłaty za pozycję = (11,00 USD - 10,00 USD) × 100 szt. = 100,00 USD**

3. **Przetwórz fakturę**: Przykładowe mapowanie przetwarza fakturę z następującymi wartościami:

* **Kwota bazowa:** 1 000,00 USD

* **Opłata za pozycję:** 100,00 USD

* **Łączna przetworzona kwota:** 1 100,00 USD

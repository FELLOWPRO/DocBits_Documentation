# Przypadek 11b: Ilość za duża i cena poza tolerancją — odrzucenie

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość przekracza dopuszczalny zakres (dodatni) i zostaje odrzucona, a cena jednostkowa również znajduje się poza tolerancją i zostaje odrzucona.

## Działanie:

Przykładowe mapowanie dostosowuje ilość i cenę jednostkową do zatwierdzonych poziomów z zamówienia, odrzucając ewentualne nadwyżki i realizuje transakcję.

## Przykład:

* **Zamówienie:**
  * Ilość: 200 szt.
  * Cena jednostkowa: 50,00 USD za sztukę
  * Kwota całkowita: 10 000,00 USD
* **Otrzymana faktura:**
  * Ilość: 220 szt. — 10% powyżej wartości z zamówienia, poza granicami ustalonej tolerancji ±5%. Odchylenie odrzucono.
  * Cena jednostkowa: 55,00 USD za sztukę — 10% powyżej wartości z zamówienia, poza granicami ustalonej tolerancji ±2%. Odchylenie odrzucono.
  * Kwota całkowita: 12 100,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±5%
  * Tolerancja ceny jednostkowej: ±2%

Ponieważ zarówno ilość (220 sztuk), jak i cena jednostkowa (55,00 USD) przekraczają dopuszczalne granice tolerancji i żadna z nich nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć nadwyżkę:** Przykładowe mapowanie nie akceptuje zafakturowanej ilości 220 sztuk i dostosowuje ją tak, aby odpowiadała pierwotnemu zamówieniu.
   * Skorygowana ilość = 200 szt. (z zamówienia)
2. **Odrzuć fakturowaną cenę jednostkową:** Przykładowe mapowanie nie akceptuje zafakturowanej ceny jednostkowej wynoszącej 55,00 USD i dostosowuje ją do pierwotnego zamówienia.
   * Skorygowana cena jednostkowa = 50,00 USD za sztukę (z zamówienia)
3. **Przelicz kwotę całkowitą:** Przykładowe mapowanie oblicza kwotę całkowitą na podstawie skorygowanej ilości i ceny jednostkowej:
   * **Skorygowana kwota całkowita = Skorygowana ilość × Skorygowana cena jednostkowa**
   * **Skorygowana kwota całkowita = 200 szt. × 50,00 USD za sztukę = 10 000,00 USD**
4. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną kwotą całkowitą 10 000,00 USD, odrzucając nadmierną ilość i wyższą cenę jednostkową.

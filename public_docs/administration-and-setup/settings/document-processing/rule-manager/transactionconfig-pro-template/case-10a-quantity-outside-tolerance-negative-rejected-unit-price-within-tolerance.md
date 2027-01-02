# Przypadek 10a: Ilość za mała — odrzucenie; cena w tolerancji

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość jest poniżej dopuszczalnego zakresu (tolerancja ujemna) i nie jest zatwierdzona, choć cena jednostkowa mieści się w tolerancji.

## Działanie:

Przykładowe mapowanie dostosowuje ilość do zatwierdzonego poziomu, utrzymując stałą cenę jednostkową. Transakcja jest odpowiednio przetwarzana.

## Przykład:

* **Zamówienie:**
  * Ilość: 150 szt.
  * Cena jednostkowa: 20,00 USD za sztukę
  * Kwota całkowita: 3 000,00 USD
* **Otrzymana faktura:**
  * Ilość: 140 szt. — 6,67% poniżej wartości z zamówienia, poza granicami ustalonej tolerancji ±5%. Odchylenie odrzucono.
  * Cena jednostkowa: 20,00 USD za sztukę (w granicach tolerancji)
  * Kwota całkowita: 2 800,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±5%
  * Tolerancja ceny jednostkowej: ±2%

Ponieważ ilość (140 jednostek) jest poniżej akceptowalnego limitu tolerancji (ujemna wariancja -6,67%) i nie została zatwierdzona, ale cena jednostkowa (20,00 USD) mieści się w granicach tolerancji, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć niższą ilość:** Przykładowe mapowanie nie akceptuje mniejszej ilości, ponieważ wykracza ona poza zatwierdzony zakres tolerancji.
2. **Dostosuj ilość:** Przykładowe mapowanie dostosowuje ilość, aby odpowiadała zatwierdzonemu poziomowi określonemu w zamówieniu.
   * Zatwierdzona ilość = 150 szt. (z zamówienia)
3. **Utrzymaj cenę jednostkową:** Cena jednostkowa wynosząca 20,00 USD za jednostkę mieści się w granicach tolerancji i pozostaje niezmieniona.
4. **Przelicz kwotę całkowitą:** Przykładowe mapowanie oblicza całkowitą kwotę na podstawie zatwierdzonej ilości i zaakceptowanej ceny jednostkowej:
   * **Kwota całkowita = Zatwierdzona ilość × Cena jednostkowa**
   * **Kwota całkowita = 150 szt. × 20,00 USD za sztukę = 3 000,00 USD**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę na skorygowaną łączną kwotę 3 000,00 USD, odzwierciedlającą zatwierdzoną ilość i cenę jednostkową. Oczekuje się, że dostawca wystawi fakturę na całą zatwierdzoną ilość.

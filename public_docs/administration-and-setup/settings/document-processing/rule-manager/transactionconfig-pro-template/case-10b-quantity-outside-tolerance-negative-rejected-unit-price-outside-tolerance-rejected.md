# Przypadek 10b: Ilość za mała i cena poza tolerancją — odrzucenie

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne zachowanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Zarówno ilość, jak i cena jednostkowa wykraczają poza tolerancję i żadna z nich nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie odrzuca dane faktury, dostosowuje wartości do zamówienia i, jeśli przewiduje to mapowanie eksportu, mapuje różnicę na notę debetową lub kredytową.

## Przykład:

* **Zamówienie:**
  * Ilość: 150 szt.
  * Cena jednostkowa: 30,00 USD za sztukę
  * Kwota całkowita: 4 500,00 USD
* **Otrzymana faktura:**
  * Ilość: 140 szt. — 6,67% poniżej wartości z zamówienia, poza granicami ustalonej tolerancji ±5%. Odchylenie odrzucono.
  * Cena jednostkowa: 33,00 USD za sztukę — 10% powyżej wartości z zamówienia, poza granicami ustalonej tolerancji ±2%. Odchylenie odrzucono.
  * Kwota całkowita: 4 620,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±5%
  * Tolerancja ceny jednostkowej: ±2%

Ponieważ zarówno ilość (140 jednostek), jak i cena jednostkowa (33,00 USD) wykraczają poza dopuszczalne granice tolerancji i żadna z nich nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć dane do faktury:** Przykładowe mapowanie nie akceptuje zafakturowanej ilości lub ceny jednostkowej ze względu na ich odchylenie od granic tolerancji.
2. **Dostosuj ilość:** Przykładowe mapowanie dostosowuje ilość, aby odpowiadała pierwotnej ilości zamówienia.
   * Skorygowana ilość = 150 szt. (z zamówienia)
3. **Dostosuj cenę jednostkową:** Przykładowe mapowanie dostosowuje cenę jednostkową, aby odpowiadała cenie jednostkowej pierwotnego zamówienia zakupu.
   * Skorygowana cena jednostkowa = 30,00 USD za sztukę (z zamówienia)
4. **Przelicz kwotę całkowitą:** Przykładowe mapowanie przelicza całkowitą kwotę na podstawie skorygowanej ilości i ceny jednostkowej:
   * **Skorygowana kwota całkowita = Skorygowana ilość × Skorygowana cena jednostkowa**
   * **Skorygowana kwota całkowita = 150 szt. × 30,00 USD za sztukę = 4 500,00 USD**
5. **Zmapuj różnicę:** Ponieważ pierwotna suma faktury była wyższa niż suma skorygowana, zawyżoną kwotę można zmapować na notę debetową lub kredytową, jeśli przewiduje to mapowanie eksportu.
   * **Kwota naliczona w nadmiarze = Pierwotna kwota faktury - Skorygowana kwota całkowita**
   * **Kwota naliczona w nadmiarze = 4 620,00 USD - 4 500,00 USD = 120,00 USD**
6. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę na skorygowaną łączną kwotę 4 500,00 USD i, jeśli zmapowano, obsługuje zawyżenie o 120,00 USD jako notę debetową lub kredytową.

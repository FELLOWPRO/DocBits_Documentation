# Przypadek 7: Ilość w granicach tolerancji, cena jednostkowa poza tolerancją (dodatnia, odrzucona)

{% hint style="info" %}
To jest ilustracyjny przykład skonfigurowanego mapowania, a nie domyślne działanie. Rzeczywiste wyniki zależą od aktywnych reguł, mapowania eksportu i decyzji zatwierdzających. Zobacz [przegląd](README.md).
{% endhint %}

## Scenariusz:

Ilość mieści się w tolerancji, ale cena jednostkowa przekracza dopuszczalny zakres (tolerancja dodatnia) i nie została zatwierdzona.

## Działanie:

Przykładowe mapowanie odrzuca cenę jednostkową z faktury, dostosowuje ją do zamówienia i, jeśli przewiduje to mapowanie eksportu, mapuje nadwyżkę na notę obciążeniową lub uznaniową.

## Przykład:

* **Zamówienie:**
  * Ilość: 200 szt.
  * Cena jednostkowa: 15,00 USD za sztukę
  * Kwota całkowita: 3 000,00 USD
* **Otrzymana faktura:**
  * Ilość: 198 szt. — 1% poniżej wartości z zamówienia, w granicach skonfigurowanej tolerancji ±2%.
  * Cena jednostkowa: 17,00 USD za sztukę — 13,33% powyżej wartości z zamówienia, poza skonfigurowaną tolerancją ±1%. Odchylenie odrzucono.
  * Kwota całkowita: 3 366,00 USD
* **Progi tolerancji:**
  * Tolerancja ilości: ±2%
  * Tolerancja ceny jednostkowej: ±1%

Ponieważ ilość (198 szt.) mieści się w dopuszczalnym zakresie tolerancji, a cena jednostkowa (17,00 USD) przekracza dopuszczalną tolerancję i nie została zatwierdzona, przykładowe mapowanie wykonuje następujące kroki:

1. **Odrzuć cenę jednostkową z faktury:** Przykładowe mapowanie nie akceptuje zafakturowanej ceny jednostkowej 17,00 USD.
2. **Dostosuj cenę jednostkową:** Przykładowe mapowanie dostosowuje cenę jednostkową do ceny jednostkowej z pierwotnego zamówienia.
   * Skorygowana cena jednostkowa = 15,00 USD (z zamówienia)
3. **Oblicz skorygowaną łączną kwotę:** Przykładowe mapowanie ponownie oblicza łączną kwotę, używając skorygowanej ceny jednostkowej.
   * **Skorygowana kwota całkowita = Ilość × Skorygowana cena jednostkowa**
   * **Skorygowana kwota całkowita = 198 szt. × 15,00 USD za sztukę = 2 970,00 USD**
4. **Zmapuj różnicę:** Jeśli przewiduje to mapowanie eksportu, nadwyżkę można zmapować na notę obciążeniową lub uznaniową.
   * **Kwota naliczona w nadmiarze = Pierwotna kwota faktury - Skorygowana kwota całkowita**
   * **Kwota naliczona w nadmiarze = 3 366,00 USD - 2 970,00 USD = 396,00 USD**
5. **Przetwórz fakturę:** Przykładowe mapowanie przetwarza fakturę ze skorygowaną łączną kwotą 2 970,00 USD i, jeśli zostało to zmapowane, obsługuje nadwyżkę 396,00 USD jako notę obciążeniową lub uznaniową.

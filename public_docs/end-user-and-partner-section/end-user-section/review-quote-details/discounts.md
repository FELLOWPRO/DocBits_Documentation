# Rabaty

## **Przegląd**

Jeśli twoja wyodrębniona tabela zawiera kolumnę **Discount** lub **Discount Percentage**, **DocBits** automatycznie zastosuje odpowiedni rabat do pola Unit Price podczas przetwarzania w [**ekranie Purchase Order Matching**](../purchase-order-matching/README.md).

## Wyjątki

Rabaty nie będą automatycznie stosowane, gdy używana jest funkcja wiele dopasowań. Więcej informacji na temat funkcji wiele dopasowań można znaleźć w sekcji [Purchase Order Matching](../purchase-order-matching/README.md#więcej-niż-jedna-pozycja-na-dopasowanie).

## Obliczanie rabatu

**Discount** to kwota za cały wiersz. DocBits dzieli ją przez ilość i odejmuje wynik od ceny jednostkowej:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Przykład: ilość 10, cena jednostkowa 100, rabat 100. Cena jednostkowa po rabacie wynosi 100 - 100 / 10 = 90.

## Obliczanie procentu rabatu

Gdy obecny jest **Discount Percentage**, cena jednostkowa po rabacie jest obliczana za pomocą następującego wzoru:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Obliczanie rabatu za jednostkę

Gdy obecny jest **Discount per Unit**, DocBits odejmuje go bezpośrednio od ceny jednostkowej:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Przykłady na tej stronie zakładają jednostkę ceny równą 1. Rabat za jednostkę odnosi się do tej samej jednostki ceny co cena jednostkowa.

## Zaokrąglanie

Wszystkie wyniki ceny jednostkowej po rabacie są zaokrąglane do czterech miejsc po przecinku dla zachowania spójności w dalszym przetwarzaniu.

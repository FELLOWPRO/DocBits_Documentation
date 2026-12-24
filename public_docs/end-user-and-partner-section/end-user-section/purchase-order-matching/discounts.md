# Rabaty

## **Przegląd**

Jeśli twoja wyodrębniona tabela zawiera kolumnę **Rabat** lub **Procent rabatu**, **DocBits** automatycznie zastosuje odpowiedni rabat do Ceny jednostkowej podczas przetwarzania w [**ekranie dopasowywania zamówienia zakupu**](.).

## Wyjątki

Rabaty nie będą automatycznie stosowane, gdy używana jest funkcja wiele dopasowań. Więcej informacji na temat funkcji Wiele dopasowań można znaleźć [tutaj](.#wiele-dopasowan).

## Obliczanie rabatu

**Rabat** to kwota za cały wiersz. DocBits dzieli ją przez ilość i odejmuje wynik od ceny jednostkowej:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Przykład: ilość 10, cena jednostkowa 100, rabat 100. Cena jednostkowa po rabacie wynosi 100 - 100 / 10 = 90.

## Obliczanie procentu rabatu

Gdy obecny jest **Procent rabatu**, cena jednostkowa po rabacie jest obliczana za pomocą następującego wzoru:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Obliczanie rabatu za jednostkę

Gdy obecny jest **Rabat za jednostkę**, DocBits odejmuje go bezpośrednio od ceny jednostkowej:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Przykłady na tej stronie zakładają jednostkę ceny równą 1. Rabat za jednostkę odnosi się do tej samej jednostki ceny co cena jednostkowa.

## Zaokrąglanie

Wszystkie wyniki ceny jednostkowej po rabacie są zaokrąglane do czterech miejsc po przecinku dla zachowania spójności w dalszym przetwarzaniu.

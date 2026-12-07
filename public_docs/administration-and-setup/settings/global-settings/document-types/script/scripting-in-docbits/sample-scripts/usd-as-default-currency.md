---
description: Skrypt ustawiający USD jako domyślną walutę i sprawdzający, czy waluta jest jednym z akceptowanych kodów
---

# USD jako Domyślna Waluta

## Co robi ten skrypt?

Wypełnia puste pole waluty wartością `USD`, zamienia dwa popularne długie zapisy dolara amerykańskiego na kod `USD` i oznacza pole jako nieprawidłowe, jeśli końcowa wartość nie jest jednym z akceptowanych kodów walut. Zmienia tylko pole `currency` dokumentu; nie przelicza żadnych kwot.

## Zanim go użyjesz

Akceptowane kody na liście (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) to przykłady. Zastąp je walutami, które rzeczywiście przetwarzasz.

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pełny Skrypt

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalize
if not currency:
    currency = "USD"                       # default for an empty field
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Check against the accepted codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Wyjaśnienie Krok po Kroku

1. **Odczytaj walutę** dokumentu.
2. **Znormalizuj ją**: pusta wartość staje się `USD`, a zapisy „USD US Dollar” i „U.S. Dollars” stają się `USD`.
3. **Zapisz wartość z powrotem** i zachowaj ją w zmiennej `currency`, aby poniższa kontrola widziała wartość końcową.
4. **Sprawdź kod** względem listy akceptowanych walut i pokaż komunikat walidacyjny, jeśli nie ma go na liście.

## Użyte Funkcje

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczyt wartości pola
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Zapis wartości pola
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaż komunikat walidacyjny
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Wyczyść komunikat walidacyjny

# Obliczanie Łącznych Opłat

## Co robi ten skrypt?

Dodaje dodatkowe opłaty, tutaj fracht i pakowanie, i zapisuje sumę w polu `total_charges`. Użyj go, gdy Twoje dokumenty zawierają opłaty w osobnych polach, a eksport wymaga jednej sumy.

## Zanim go użyjesz

Nazwy pól `additional_amount_2` (fracht) i `additional_amount` (pakowanie) oraz pole docelowe `total_charges` to przykłady. Zastąp je polami swojego typu dokumentu.

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pełny skrypt

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignoruj wartości, które nie są zwykłymi liczbami

# set_field_value tworzy pole, jeśli nie istnieje
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Wyjaśnienie krok po kroku

1. **Odczytaj kwoty frachtu i pakowania** za pomocą `get_field_value()`.
2. **Dodaj wartości, które są liczbami**. Puste pola liczą się jako 0, a wartość, która nie jest zwykłą liczbą, jest pomijana zamiast zatrzymywać skrypt.
3. **Zapisz sumę** z dwoma miejscami po przecinku w `total_charges`. Pole jest tworzone automatycznie, jeśli nie istnieje.

## Użyte funkcje

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczyt wartości pola
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Zapis wartości pola, tworzy pole w razie potrzeby

# Usuwanie Pustych Wierszy i Sprawdzenie Kwoty Netto

## Co robi ten skrypt?

Dwa kroki w jednym skrypcie dla faktur z tabelą pozycji:

1. **Usuwanie pustych wierszy.** Wiersze, w których ilość i kwota wiersza są puste lub równe zero, są oznaczane jako usunięte. Takie wiersze to często stopki stron lub puste wiersze błędnie odczytane jako wiersze tabeli i bez tego zostałyby wyeksportowane.
2. **Sprawdzenie sum.** Kwoty wierszy są sumowane i porównywane z kwotą netto dokumentu. Jeśli różnią się o więcej niż 0,05, kwota netto jest oznaczana jako nieprawidłowa, aby osoba ją sprawdziła.

## Zanim go użyjesz

* Tabela `INVOICE_TABLE`, kolumny `TOTAL_AMOUNT` i `QUANTITY` oraz pole `net_amount` to przykłady; użyj nazw swojego typu dokumentu.
* Skrypt oznacza wiersze za pomocą `is_deleted`; nie używa `remove_rows_from_table()`. Przetestuj go na przykładowych dokumentach i sprawdź pozycje na ekranie walidacji, zanim zaczniesz na nim polegać. Aby zamiast tego usuwać wiersze według pozycji, zobacz [Funkcje Tabel](../table-functions.md#remove\_rows\_from\_table).
* Tolerancja 0,05 to przykład. [Walidacja Sumy Tabeli](table-sum-validation.md) używa 0,01; wybierz jedną wartość dla wszystkich swoich skryptów.

## Wyzwalacz

`AFTER_FORMATTING` na typie dokumentu **INVOICE**. Wyzwalacz wybiera się przy tworzeniu skryptu; zobacz [Przykładowe Skrypty](README.md#triggers).

## Pełny Skrypt

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Step 1: mark lines with empty quantity and amount as deleted
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # leave lines with non-numeric values untouched

    # Step 2: compare the sum of the remaining lines with the net amount
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Wyjaśnienie Krok po Kroku

1. **Odczytaj tabelę** `INVOICE_TABLE`. Nic się nie dzieje, jeśli dokument nie ma takiej tabeli.
2. **Oznacz puste wiersze**: wiersz jest oznaczany jako usunięty, gdy ilość i kwota wiersza są równe zero lub puste.
3. **Zsumuj pozostałe wiersze** (usunięte wiersze są pomijane).
4. **Porównaj** sumę z kwotą netto. Jeśli różnica wynosi więcej niż 0,05, kwota netto jest oznaczana jako nieprawidłowa z kodem `AMOUNTS_MISMATCH` i komunikatem „Invoice total mismatches lines total”.

Pomaga to utrzymać spójność danych dla systemu ERP, który oczekuje dokładnych kwot.

## Użyte Funkcje

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Odczyt wartości kolumn z wierszy
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczyt kwoty netto
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Pokaż komunikat walidacyjny

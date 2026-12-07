# Formatowanie i łączenie pól

Dwa krótkie przykłady dla wartości pól, które muszą mieć ustalony format. Oba używają wyzwalacza `AFTER_FORMATTING`; gdzie się go wybiera, opisuje [Przykładowe Skrypty](README.md#triggers). Nazwy pól to przykłady; zastąp je polami swojego typu dokumentu.

## Dopełnianie numerów referencyjnych zerami wiodącymi

**Cel:** Niektóre systemy zewnętrzne lub urzędy oczekują numerów referencyjnych o stałej długości, na przykład 10 znaków. Skrypt dopełnia krótsze numery po lewej stronie zerami, na przykład `12345` staje się `0000012345`. Dotyczy typu dokumentu z polem `reference_number`, takiego jak certyfikat eksportowy.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Pad to a minimum length of 10 characters
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Puste pole pozostaje bez zmian. Wymaganą długość uzgodnij z systemem odbiorcy, zanim użyjesz skryptu.

## Budowanie rozszerzonego numeru faktury

**Cel:** Łączy numer faktury i numer zamówienia zakupu w jeden identyfikator, na przykład `INV-1001-PO-77`, aby ułatwić śledzenie dokumentów. Wynik jest zapisywany w polu `invoice_extended_number`, które jest tworzone, jeśli nie istnieje.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Join the parts that are present, separated by a hyphen
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Jeśli brakuje jednej części, używana jest tylko dostępna część. Jeśli brakuje obu, pole nie jest zmieniane.

## Użyte Funkcje

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Odczyt wartości pola
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Zapis wartości pola, tworzy pole w razie potrzeby

---
description: Ein Skript, das USD als Standardwährung setzt und prüft, ob die Währung einer der akzeptierten Codes ist
---

# USD als Standardwährung

## Was macht dieses Skript?

Füllt ein leeres Währungsfeld mit `USD`, wandelt zwei gängige Langschreibweisen des US-Dollars in den Code `USD` um und markiert das Feld als ungültig, wenn der endgültige Wert keiner der akzeptierten Währungscodes ist. Es ändert nur das Feld `currency` des Dokuments; Beträge werden nicht umgerechnet.

## Vor der Verwendung

Die akzeptierten Codes in der Liste (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) sind Beispiele. Ersetzen Sie sie durch die Währungen, die Sie tatsächlich verarbeiten.

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalisieren
if not currency:
    currency = "USD"                       # Standardwert für ein leeres Feld
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Gegen die akzeptierten Codes prüfen
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Schritt-für-Schritt-Erklärung

1. **Die Währung** des Dokuments lesen.
2. **Normalisieren**: Ein leerer Wert wird zu `USD`, und die Schreibweisen „USD US Dollar“ und „U.S. Dollars“ werden zu `USD`.
3. **Den Wert zurückschreiben** und in der Variablen `currency` behalten, damit die Prüfung unten den endgültigen Wert sieht.
4. **Den Code prüfen** gegen die Liste der akzeptierten Währungen und eine Validierungsmeldung anzeigen, wenn er nicht in der Liste steht.

## Verwendete Funktionen

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Feldwert lesen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Feldwert schreiben
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Eine Validierungsmeldung anzeigen
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Die Validierungsmeldung löschen

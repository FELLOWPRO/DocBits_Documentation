# Berechnung der Gesamtkosten

## Was macht dieses Skript?

Addiert zusätzliche Kosten, hier Fracht und Verpackung, und schreibt die Summe in das Feld `total_charges`. Verwenden Sie es, wenn Ihre Dokumente die Kosten in getrennten Feldern führen und der Export eine Gesamtsumme braucht.

## Vor der Verwendung

Die Feldnamen `additional_amount_2` (Fracht) und `additional_amount` (Verpackung) sowie das Zielfeld `total_charges` sind Beispiele. Ersetzen Sie sie durch die Felder Ihres Dokumenttyps.

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # Werte ignorieren, die keine einfachen Zahlen sind

# set_field_value legt das Feld an, wenn es nicht existiert
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Schritt-für-Schritt-Erklärung

1. **Fracht- und Verpackungsbetrag lesen** mit `get_field_value()`.
2. **Die Werte addieren, die Zahlen sind.** Leere Felder zählen als 0, und ein Wert, der keine einfache Zahl ist, wird übersprungen, statt das Skript anzuhalten.
3. **Die Summe** mit zwei Nachkommastellen in `total_charges` schreiben. Das Feld wird automatisch angelegt, wenn es nicht existiert.

## Verwendete Funktionen

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Feldwert lesen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Feldwert schreiben, legt das Feld bei Bedarf an

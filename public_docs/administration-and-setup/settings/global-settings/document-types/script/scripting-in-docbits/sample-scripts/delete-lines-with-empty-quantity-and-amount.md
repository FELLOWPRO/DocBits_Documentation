# Leere Zeilen löschen und den Nettobetrag prüfen

## Was macht dieses Skript?

Zwei Schritte in einem Skript für Rechnungen mit einer Positionstabelle:

1. **Leere Zeilen entfernen.** Zeilen, bei denen Menge und Zeilenbetrag beide leer oder null sind, werden als gelöscht markiert. Solche Zeilen sind oft Seitenfüße oder leere Zeilen, die fälschlich als Tabellenzeilen gelesen wurden und sonst exportiert würden.
2. **Die Summen prüfen.** Die Zeilenbeträge werden addiert und mit dem Nettobetrag des Dokuments verglichen. Weichen sie um mehr als 0,05 ab, wird der Nettobetrag als ungültig markiert, damit eine Person ihn prüft.

## Vor der Verwendung

* Die Tabelle `INVOICE_TABLE`, die Spalten `TOTAL_AMOUNT` und `QUANTITY` und das Feld `net_amount` sind Beispiele; verwenden Sie die Namen Ihres Dokumenttyps.
* Das Skript markiert Zeilen mit `is_deleted`; es verwendet nicht `remove_rows_from_table()`. Testen Sie es an Beispieldokumenten und prüfen Sie die Positionen im Validierungsbildschirm, bevor Sie sich darauf verlassen. Um Zeilen stattdessen nach Position zu entfernen, siehe [Tabellen-Funktionen](../table-functions.md#remove\_rows\_from\_table).
* Die Toleranz 0,05 ist ein Beispiel. [Tabellensummen-Validierung](table-sum-validation.md) verwendet 0,01; wählen Sie einen Wert für alle Ihre Skripte.

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Schritt 1: Zeilen mit leerer Menge und leerem Betrag als gelöscht markieren
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # Zeilen mit nicht numerischen Werten unverändert lassen

    # Schritt 2: Summe der verbleibenden Zeilen mit dem Nettobetrag vergleichen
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

## Schritt-für-Schritt-Erklärung

1. **Die Tabelle lesen** `INVOICE_TABLE`. Es passiert nichts, wenn das Dokument keine solche Tabelle hat.
2. **Leere Zeilen markieren**: Eine Zeile wird als gelöscht markiert, wenn Menge und Zeilenbetrag beide null oder leer sind.
3. **Die verbleibenden Zeilen addieren** (gelöschte Zeilen werden übersprungen).
4. **Vergleichen** der Summe mit dem Nettobetrag. Beträgt die Differenz mehr als 0,05, wird der Nettobetrag mit dem Code `AMOUNTS_MISMATCH` und der Meldung „Invoice total mismatches lines total“ als ungültig markiert.

Das hilft, die Daten für ein ERP-System konsistent zu halten, das exakte Beträge erwartet.

## Verwendete Funktionen

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Spaltenwerte aus Zeilen lesen
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Den Nettobetrag lesen
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Eine Validierungsmeldung anzeigen

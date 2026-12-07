# Felder formatieren und kombinieren

Zwei kurze Beispiele für Feldwerte, die einem festen Format folgen müssen. Beide verwenden den Auslöser `AFTER_FORMATTING`; wo er gewählt wird, steht unter [Beispielskripte](README.md#triggers). Die Feldnamen sind Beispiele; ersetzen Sie sie durch die Felder Ihres Dokumenttyps.

## Referenznummern mit führenden Nullen auffüllen

**Zweck:** Manche externen Systeme oder Behörden erwarten Referenznummern fester Länge, zum Beispiel 10 Zeichen. Das Skript füllt kürzere Nummern links mit Nullen auf, zum Beispiel wird `12345` zu `0000012345`. Es gilt für einen Dokumenttyp mit einem Feld `reference_number`, etwa ein Exportzertifikat.

```python
ref_number = get_field_value(document_data, "reference_number", "")

# Auf eine Mindestlänge von 10 Zeichen auffüllen
if ref_number and len(ref_number) < 10:
    set_field_value(document_data, "reference_number", ref_number.zfill(10))
```

Ein leeres Feld bleibt unverändert. Klären Sie die erforderliche Länge mit dem empfangenden System, bevor Sie das Skript verwenden.

## Eine erweiterte Rechnungsnummer bilden

**Zweck:** Verbindet die Rechnungsnummer und die Bestellnummer zu einer Kennung, zum Beispiel `INV-1001-PO-77`, damit sich Dokumente leichter nachverfolgen lassen. Das Ergebnis wird in das Feld `invoice_extended_number` geschrieben, das angelegt wird, wenn es nicht existiert.

```python
invoice_id = get_field_value(document_data, "invoice_id", "")
purchase_order = get_field_value(document_data, "purchase_order", "")

# Vorhandene Teile mit einem Bindestrich verbinden
extended_number = "-".join(part for part in [invoice_id, purchase_order] if part)

if extended_number:
    set_field_value(document_data, "invoice_extended_number", extended_number)
```

Fehlt ein Teil, wird nur der vorhandene Teil verwendet. Fehlen beide, bleibt das Feld unverändert.

## Verwendete Funktionen

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Feldwert lesen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Feldwert schreiben, legt das Feld bei Bedarf an

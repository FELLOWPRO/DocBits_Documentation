# Fehlende Felder aus der Dokumenthistorie füllen

{% hint style="info" %}
**Voraussetzung:** Die Volltextsuche muss für Ihre Organisation aktiviert sein (Einstellung `OPENSEARCH_ENABLED`); siehe [Volltext- und Vektorsuch-Funktionen](../fulltext-search-functions.md).
{% endhint %}

## Was macht dieses Skript?

Hat ein Dokument eine Bestellnummer, aber keinen Lieferantennamen, durchsucht das Skript das Archiv nach früheren Rechnungen, die dieselbe Bestellnummer erwähnen, und trägt den dort gefundenen Lieferantennamen ein. Das spart Tipparbeit, aber der Wert stammt aus einem anderen Dokument und muss daher geprüft werden.

{% hint style="warning" %}
**Füllen Sie nur unkritische Felder und niemals Beträge.** Die Archivsuche findet jedes Dokument, das die Bestellnummer enthält, nicht unbedingt eines desselben Lieferanten oder derselben Lieferung. Übernehmen Sie nur beschreibende Werte wie einen Lieferantennamen oder eine Zahlungsbedingung und lassen Sie sie von einer Person bestätigen. Übernehmen Sie keine Beträge (zum Beispiel `total_amount`) aus einem anderen Dokument: Ein falscher Betrag würde bis in den Export durchlaufen.
{% endhint %}

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Search archive for documents with this PO number
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Schritt-für-Schritt-Erklärung

1. **Bestellnummer und Lieferant lesen** aus dem aktuellen Dokument.
2. **Bedingung prüfen**: Nur fortfahren, wenn eine Bestellnummer vorhanden, der Lieferant aber leer ist.
3. **Das Archiv durchsuchen** nach anderen Rechnungen, die die Bestellnummer enthalten, ohne das aktuelle Dokument.
4. **Den Lieferantennamen übernehmen** aus dem ersten Treffer, der einen hat, und das Feld markieren, damit der Prüfer den Vorschlag bestätigt.

## Verwendete Funktionen

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Feldwert lesen
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — OCR-Text aller Dokumente durchsuchen
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Feldwert schreiben
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Eine Validierungsmeldung anzeigen

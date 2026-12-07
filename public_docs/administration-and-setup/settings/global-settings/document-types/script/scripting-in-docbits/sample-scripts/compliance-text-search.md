# Compliance-Textsuche (Reverse Charge)

{% hint style="info" %}
**Voraussetzung:** Die Volltextsuche muss für Ihre Organisation aktiviert sein (Einstellung `OPENSEARCH_ENABLED`); siehe [Volltext- und Vektorsuch-Funktionen](../fulltext-search-functions.md).
{% endhint %}

## Was macht dieses Skript?

Zeigt, wie Sie das Dokumentarchiv nutzen, um zu sehen, ob ein Lieferant auf früheren Rechnungen eine Compliance-Formulierung wie „REVERSE CHARGE“ verwendet hat, und den Prüfer darauf hinzuweisen. Weil die Archivsuche **alle** Dokumente der Organisation umfasst, darf sie nie allein entscheiden, was die aktuelle Rechnung enthält.

{% hint style="warning" %}
**Setzen Sie den Steuercode nicht aus dem Archiv.** `fulltext_search()` durchsucht alle Dokumente. Enthält irgendeine Rechnung im Archiv die Formulierung, liefert die Suche für jede neue Rechnung einen Treffer. Um zu prüfen, ob das **aktuelle** Dokument die Formulierung enthält, lesen Sie seinen eigenen Text mit `get_document_content()`, wie in [Steuercode-Erkennung](tax-code-detection.md) gezeigt.
{% endhint %}

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

Das Skript sucht frühere Rechnungen **desselben Lieferanten**, die die Formulierung enthalten, und zeigt nur einen Hinweis an.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Variante: Fuzzy-Suche (OCR-fehlertolerant)

Verwenden Sie `search_type="fuzzy"`, um auch Texte mit OCR-Lesefehlern wie „REVERS CHARG“ zu finden (bis zu 2 abweichende Zeichen). Sie findet mehr, erzeugt aber auch mehr Fehltreffer.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Schritt-für-Schritt-Erklärung

1. **Den Lieferantennamen lesen** des aktuellen Dokuments.
2. **Das Archiv nach der Formulierung durchsuchen**, begrenzt auf Rechnungen dieses Lieferanten.
3. **Das aktuelle Dokument aus den Treffern ausschließen.**
4. **Einen Hinweis anzeigen** am Steuercode, damit der Prüfer die steuerliche Behandlung kontrolliert. Das Skript ändert den Steuercode nicht.

## Verwendete Funktionen

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — OCR-Text aller Dokumente durchsuchen
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Eine Validierungsmeldung anzeigen

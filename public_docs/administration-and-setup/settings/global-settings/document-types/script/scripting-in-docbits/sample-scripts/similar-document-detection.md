# Erkennung ähnlicher Dokumente (Vektorsuche)

{% hint style="info" %}
**Voraussetzung:** Die Volltextsuche muss für Ihre Organisation aktiviert sein (Einstellung `OPENSEARCH_ENABLED`); siehe [Volltext- und Vektorsuch-Funktionen](../fulltext-search-functions.md).
{% endhint %}

## Was macht dieses Skript?

Sucht Dokumente, deren Inhalt dem aktuellen Dokument fast gleicht, und zeigt einen **Hinweis** an der Rechnungsnummer an. Der Hinweis hilft einer Person zu entscheiden, ob das Dokument eine erneut gesendete Kopie einer bereits verarbeiteten Rechnung ist.

{% hint style="warning" %}
**Warum das nur ein Hinweis ist:** Rechnungen desselben Lieferanten haben meist dasselbe Layout und ähnliche Formulierungen, sodass sogar verschiedene Rechnungen sehr ähnlich sein können. Eine hohe Ähnlichkeit allein ist daher kein Beweis für ein Duplikat oder einen Betrug. Verwenden Sie einen hohen Schwellenwert (zum Beispiel 98 % oder mehr) und lassen Sie im Prüfschritt eine Person entscheiden. Für eine exakte Duplikatprüfung verwenden Sie [Duplikat-Rechnungserkennung](duplicate-invoice-detection.md).
{% endhint %}

## Auslöser

`AFTER_FORMATTING` für Dokumenttyp **INVOICE**. Der Auslöser wird beim Erstellen des Skripts gewählt; siehe [Beispielskripte](README.md#triggers).

## Vollständiges Skript

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Schritt-für-Schritt-Erklärung

1. **ID des aktuellen Dokuments abrufen** aus `document_json`.
2. **Ähnliche Dokumente finden** mit `vector_search()`, das die 5 ähnlichsten Dokumente zurückgibt.
3. **Hohen Schwellenwert anwenden**: Nur ein Dokument mit einer Ähnlichkeit von 98 % oder mehr löst den Hinweis aus.
4. **Den Hinweis anzeigen** an der Rechnungsnummer, mit dem Namen des ähnlichen Dokuments, damit der Prüfer es öffnen und vergleichen kann.

## So funktioniert die Vektorsuche

Bei der Indizierung eines Dokuments wird sein Text in einen numerischen Fingerabdruck umgewandelt. `vector_search()` liefert die Dokumente, deren Fingerabdruck am nächsten liegt, also Dokumente mit ähnlichem Inhalt, auch wenn die genauen Wörter abweichen. Die Ähnlichkeit wird als Prozentwert angegeben.

## Verwendete Funktionen

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Semantisch ähnliche Dokumente finden
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Eine Validierungsmeldung anzeigen

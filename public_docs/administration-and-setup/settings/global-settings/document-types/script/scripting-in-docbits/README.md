# Skripterstellung in DocBits

## Videoanleitung: Die wichtigsten Skript-Funktionen

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-script-functions/v3/de.mp4" %}
Die wichtigsten Skript-Funktionen in DocBits
{% endembed %}

Das Video zeigt im Skript-Editor, wie Sie ein Feld lesen (`get_field_value`), einen Wert setzen (`set_field_value`), ein Fälligkeitsdatum berechnen (`set_date_value`), ein Feld als ungültig markieren (`set_field_as_invalid`) und ein Feld zum Pflichtfeld machen (`set_is_required`).

## DocBits-Scripting-Leitfaden

Willkommen im DocBits-Scripting-Leitfaden! Hier lernen Sie, wie Sie Skripte verwenden, um die Dokumentenverarbeitung in DocBits zu automatisieren und zu verbessern. Skripte ermöglichen die benutzerdefinierte Feldmanipulation, Datenumwandlung und Logikimplementierung über verschiedene Dokumenttypen hinweg.

### Erste Schritte

Skripte in DocBits werden in Python geschrieben. Sie interagieren mit Dokumentfeldern und Metadaten, um eine Vielzahl von Operationen durchzuführen, von einfacher Datenformatierung bis hin zu komplexer Logik. Ein Skript läuft an dem Punkt der Verarbeitung, den seine Option **Auslöser Ein** festlegt (zum Beispiel **After Extraction** oder **Before Validation**); die vollständige Liste steht unter [Skripte](../README.md), den Editor beschreibt [Erstellen und Bearbeiten von Skripten](../creating-and-editing-scripts.md).

Die Variablen, die jedes Skript erhält, etwa `document_data`, sind unter [Kontextvariablen](context-variables.md) aufgeführt. Die Funktionen sind unter [Funktionen](functions.md) gruppiert.

#### Wichtige Funktionen

Jedes Skript erhält das Dokument als `document_data`. Übergeben Sie es als erstes Argument an die Feldfunktionen. Die vollständige Referenz finden Sie auf der Seite [Feldfunktionen](field-functions.md).

* `get_field_value(document_data, field_name, default_value=None, is_clean=False)`: Liest den Wert eines Feldes.
* `set_field_value(document_data, field_name, value)`: Schreibt einen Wert in ein Feld und legt das Feld an, falls es nicht existiert.
* `set_date_value(document_data, field_name, value, add_days=0, skip_weekend=False)`: Schreibt ein Datum, optional mit addierten Tagen und ohne Wochenenden.
* `set_amount_value(document_data, field_name, value)`: Schreibt einen Betrag im Format der Dokument-Lokalisierung.
* `set_field_as_invalid(document_data, field_name, message, code=None)`: Markiert ein Feld als ungültig und zeigt dem Anwender die Meldung.
* `set_is_required(document_data, field_name, value)`: Macht ein Feld zum Pflichtfeld oder hebt das auf.

### Beispielskripte

Im Folgenden finden Sie mehrere Beispiele, die gängige Scripting-Aufgaben demonstrieren.

#### Beispiel 1: Währungszuordnung für Rechnungen

Standardisieren Sie Währungssymbole oder -texte zu ISO-Währungscodes.

```python
currency_map = {
    "€": "EUR",
    "EURO": "EUR",
    "$": "USD",
    "£": "GBP"
}
currency_value = get_field_value(document_data, "currency", None)
if currency_value:
    currency_value = currency_value.upper()
    if currency_value in currency_map:
        currency_value = currency_map[currency_value]
    set_field_value(document_data, "currency", currency_value)
```

Weitere Beispiele für Lookups, PO-Matching, Aufgaben, Fälligkeitsdaten, Steuercodes und Duplikaterkennung finden Sie in den [Beispielskripten](sample-scripts/README.md). Testen Sie jedes Skript, bevor Sie es einschalten, siehe [Testen von Skripten](../testing-scripts.md).

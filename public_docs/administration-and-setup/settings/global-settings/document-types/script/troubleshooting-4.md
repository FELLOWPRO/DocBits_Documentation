# Fehlerbehebung

Häufige Gründe, warum ein Skript nicht tut, was Sie erwarten, und was Sie prüfen sollten. Der Editor zeigt das Skript; die Skriptliste zeigt seinen Auslöser, die Ausführungsreihenfolge, die Version und den Status (siehe [Skriptaktivierung und -verwaltung](script-activation-and-management.md)).

## Das Skript läuft überhaupt nicht

| Prüfung | Erklärung |
| --- | --- |
| Ist das Skript **Aktiv**? | Ein inaktives Skript läuft während der Dokumentenverarbeitung nicht. Prüfen Sie den Schalter auf der Skriptkarte. |
| Ist die richtige Version aktiv? | Das Speichern eines Entwurfs aktiviert ihn nicht. Im **Versionsverlauf** läuft die mit **AKTIV** markierte Version. |
| Ist es dem richtigen Dokumenttyp zugeordnet? | Ein Skript läuft nur für Dokumente des im Skript gewählten Dokumenttyps. |
| Stimmt der Auslöser? | Ein Skript mit `AFTER_FORMATTING` läuft einmal pro Verarbeitungslauf und reagiert nicht auf spätere Änderungen durch einen Benutzer; dafür ist `ON_FIELD_CHANGE` der Auslöser. Siehe [Beispielskripte](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Überschreibt ein anderes Skript das Ergebnis? | Skripte mit demselben Auslöser laufen in der Ausführungsreihenfolge, und ein Skript mit einer höheren Nummer kann einen Wert erneut ändern. Skripte mit unterschiedlichen Auslösern laufen in der Reihenfolge der Verarbeitungsschritte (zum Beispiel **After Extraction** vor **Before Validation**), unabhängig von ihren Nummern; **All** läuft zuletzt. Prüfen Sie die Chips für Auslöser und **Execution order** auf den Karten. |

## Das Skript läuft, aber das Ergebnis ist falsch oder fehlt

| Symptom | Wahrscheinliche Ursache | Was zu tun ist |
| --- | --- | --- |
| Ein Feld bleibt leer oder unverändert | Der Feldname im Skript weicht vom Feldnamen Ihres Dokumenttyps ab | Vergleichen Sie den Namen mit der Feldliste des Dokumenttyps. |
| `ValueError` beim Rechnen | Der Wert ist leer oder keine einfache Zahl, zum Beispiel `1.234,56` oder ein leerer String | Wandeln Sie mit `try` / `except ValueError` um und verwenden Sie einen Standardwert, wie in den [Beispielen](scripting-in-docbits/sample-scripts/README.md). |
| Eine Tabelle wird nicht gefunden | Der Tabellenname in `tables_dict.get("...")` ist nicht der Name Ihrer Tabelle | Prüfen Sie den Tabellennamen des Dokumenttyps. Ein Skript, das mit `INVOICE_TABLE` arbeitet, findet in einer anderen Tabelle nichts. |
| Ein Datum oder Betrag sieht anders aus als erwartet | Werte werden mit dem Datums- und Betragsformat des Dokuments formatiert | Verwenden Sie `set_date_value()` und `set_amount_value()`, die das Format anwenden, siehe [Feldfunktionen](scripting-in-docbits/field-functions.md). |
| Eine Suchfunktion löst `Fulltext search license is missing` aus | Die Volltextsuche ist für die Organisation nicht aktiviert | Siehe [Volltext- und Vektorsuch-Funktionen](scripting-in-docbits/fulltext-search-functions.md) oder fragen Sie Ihren DocBits-Ansprechpartner. |

## So finden Sie die Ursache

1. Reproduzieren Sie das Problem mit einem einzelnen Testdokument in einer Testorganisation.
2. Machen Sie Zwischenwerte sichtbar: Verwenden Sie `set_field_as_invalid()` oder `set_field_as_valid()` mit einer Meldung, die den Wert enthält, zum Beispiel `f"net={net}"`. Die Ausgabe von `print()` geht ins Server-Log, nicht in den Editor. Entfernen Sie solche Testmeldungen anschließend.
3. Schalten Sie andere Skripte des Dokumenttyps vorübergehend aus oder vergleichen Sie ihre Ausführungsreihenfolge, um herauszufinden, welches Skript den Wert ändert.
4. Ändern Sie jeweils nur eine Sache in einem Entwurf, testen Sie sie und machen Sie den Entwurf erst dann zur aktiven Version.
5. Wenn Sie den [KI-Assistenten im Skript-Editor](script-ai-assistant.md) verwenden, geben Sie ihm das Symptom und einen Beispielwert; prüfen Sie seinen Vorschlag anhand dieser Seite, bevor Sie ihn aktivieren.

Bleibt die Ursache unklar, wenden Sie sich an den Support, mit Skriptname, Version, Dokumenttyp, Auslöser und einem Beispieldokument.

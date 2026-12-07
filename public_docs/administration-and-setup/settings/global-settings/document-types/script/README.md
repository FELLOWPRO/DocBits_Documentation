# Skripte

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-de.png" alt="Skriptliste eines Dokumenttyps mit Skriptkarten (Ausführungsreihenfolge, Auslöser, Version, Schalter Aktiv), den Such-, Filter- und Sortierelementen und der Schaltfläche Neu"><figcaption><p>Die Skriptliste eines Dokumenttyps.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
DocBits-Dokumentskripte: individuelle Logik im Dokumenten-Workflow automatisieren
{% endembed %}

## Wofür Skripte gedacht sind

Skripte automatisieren Regeln, die für Ihre Organisation spezifisch sind, damit Personen sie nicht von Hand im Validierungsbildschirm anwenden müssen. Typische Einsatzzwecke in DocBits:

* **Werte bereinigen und vereinheitlichen**, zum Beispiel Währungssymbole in ISO-Codes umwandeln oder Referenznummern auffüllen (siehe [Felder formatieren und kombinieren](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Geschäftsregeln anwenden**, zum Beispiel eine Bestellnummer nur bei Bestellrechnungen verlangen oder bei hohen Beträgen eine Genehmigungsaufgabe anlegen (siehe [Aufgabe bei hohem Betrag](scripting-in-docbits/sample-scripts/task-high-amount.md) und [Dynamische Pflichtfelder](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Daten gegen andere Daten prüfen**, zum Beispiel einen Lieferanten gegen Stammdaten oder die Zeilensummen gegen den Nettobetrag (siehe [Lieferanten-Lookup-Validierung](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) und [Tabellensummen-Validierung](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Wiederkehrende Schritte automatisieren**, zum Beispiel das PO-Matching starten oder ein Fälligkeitsdatum berechnen (siehe [Automatisches PO-Matching](scripting-in-docbits/sample-scripts/auto-po-matching.md) und [Fälligkeitsberechnung](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Skripte verwalten Sie unter **Einstellungen → Dokumenttypen** (Gruppe **Dokumentenverarbeitung**): Wählen Sie bei einem Dokumenttyp **Skripte**. Beginnen Sie mit [Skriptaktivierung und -verwaltung](script-activation-and-management.md).

## Übersicht

Skripte fügen der Dokumentenverarbeitung Ihre eigene Geschäftslogik hinzu: Felder füllen oder korrigieren, Daten und Summen berechnen, Felder zu Pflicht- oder ausgeblendeten Feldern machen, Werte als ungültig markieren oder Aufgaben anlegen. Skripte werden in Python geschrieben und laufen automatisch an dem von Ihnen gewählten Punkt der Verarbeitung, für jedes Dokument des gewählten Dokumenttyps.

Verwenden Sie ein Skript, wenn sich eine Regel nicht mit den Standard-Feldeinstellungen oder Validierungsregeln ausdrücken lässt, zum Beispiel „ordne das Währungssymbol einem ISO-Code zu“ oder „setze das Fälligkeitsdatum 30 Tage nach dem Rechnungsdatum“.

Öffnen Sie die Skripte unter **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und wählen Sie auf der Karte des Dokumenttyps **Skripte**.

## Voraussetzungen

* Das Modul **Document Script** muss für Ihre Organisation aktiviert sein. Ohne das Modul erscheint der Link **Skripte** nicht auf der Dokumenttypkarte.
* Das Öffnen des Editors erfordert einen Administrator. Ohne Zugriff zeigt der Editor statt des Skripts eine Karte **Kein Zugriff**.
* Der Editor akzeptiert nur **Python**; es gibt keine Sprachauswahl.

## Wichtige Funktionen und Optionen

1. **Skriptverwaltung**:
   * **Name**: eindeutiger Name des Skripts.
   * **Dokumenttyp** und **Untertyp des Dokuments**: die Dokumente, für die das Skript gilt.
   * **Auslöser Ein**: wann das Skript läuft. Verfügbare Optionen: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** und **All**.
   * **Execution order** (Ausführungsreihenfolge): legt die Reihenfolge von Skripten fest, die beim **selben Auslöser** laufen (kleinere Zahlen zuerst). Skripte mit unterschiedlichen Auslösern laufen in der Reihenfolge der Verarbeitungsschritte (zum Beispiel **After Extraction** vor **Before Validation**), unabhängig von ihren Nummern; Skripte mit dem Auslöser **All** laufen zuletzt.
   * **Aktiv/Inaktiv**: Schalten Sie ein Skript ein oder aus, ohne es zu löschen. Ein inaktives Skript läuft nicht.
2. **Skript-Editor**: Python-Code schreiben und bearbeiten, mit KI-Assistent und Versionsverlauf. Siehe [Erstellen und Bearbeiten von Skripten](creating-and-editing-scripts.md) und [KI-Assistent im Skript-Editor](script-ai-assistant.md).
3. **Funktionen und Beispiele**: [Skripterstellung in DocBits](scripting-in-docbits/README.md) listet die Funktionen, die [Kontextvariablen](scripting-in-docbits/context-variables.md) und fertige [Beispielskripte](scripting-in-docbits/sample-scripts/README.md) auf.

## Wie Skripte laufen

* Skripte laufen in einer eingeschränkten Python-Umgebung. Sie können die DocBits-Funktionen und Standard-Python-Operationen verwenden, aber nicht `import`, `open`, `eval` oder ähnliche Funktionen; das Skript wird beim Speichern und noch einmal bei der Ausführung geprüft.
* Schlägt ein Skript fehl, wird das Dokument **nicht** angehalten: DocBits zeichnet den Fehlschlag für dieses Skript auf (Erfolg oder Fehler, Laufzeit und Fehlermeldung) und verarbeitet mit dem nächsten Skript weiter. Das Skriptprotokoll im Validierungsbildschirm des Dokuments zeigt es an.
* Nur **aktive** Skripte laufen. Die Ausführungsreihenfolge sortiert nur Skripte mit demselben Auslöser (siehe oben).

## Bevor Sie Skripte einsetzen

Ein automatisch laufendes Skript kann bei jedem Dokument Werte ändern. Der Editor hat keine Schaltfläche **Test**. Testen Sie es zuerst mit repräsentativen Dokumenten, am besten in einer Testorganisation, und schalten Sie es erst ein, wenn das Ergebnis stimmt. Siehe [Testen von Skripten](testing-scripts.md) und [Skriptaktivierung und -verwaltung](script-activation-and-management.md).

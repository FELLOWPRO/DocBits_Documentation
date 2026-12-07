# Neue Spalte hinzufügen

Fügen Sie eine Spalte hinzu, wenn pro Position ein Wert erfasst werden muss, den die Standardspalten nicht abdecken, zum Beispiel eine Kostenstelle, eine Projektnummer oder eine interne Artikelnummer.

## Bevor Sie beginnen

* Entscheiden Sie, zu welcher **Tabelle** die Spalte gehört. Die meisten Dokumenttypen haben eine Tabelle (zum Beispiel `INVOICE_TABLE`). Ist die Liste leer, klicken Sie zuerst auf **Neue Tabelle erstellen**; der Dialog fragt nur nach einem Tabellennamen.
* Entscheiden Sie den **Typ**: **Amount** für Geldbeträge, **Number** für Mengen, **Date**, **BOOLEAN** für Ja/Nein, **STRING** für alles andere. Das Auswahlmenü zeigt genau diese Bezeichnungen. Der Typ kann nach dem Speichern nicht mehr geändert werden.
* Prüfen Sie, ob bereits eine **Standardspalte** mit derselben Bedeutung existiert, aber ausgeblendet ist. Ausgeblendete Spalten stehen mit gesetztem Flag *Hidden* in der Liste; blenden Sie sie wieder ein, statt ein Duplikat anzulegen.

## Schritte

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und klicken Sie dann auf den Link **Tabellen** in der Fußzeile der Karte des Dokumenttyps. Die Seite heißt *Tabellenspalten* und steht nur Administratoren zur Verfügung.
2. Klicken Sie auf **Neue Tabellenspalte hinzufügen**.

<figure><img src="../../../../../.gitbook/assets/table-columns-add-dialog-20261207-de.png" alt="Dialog Neue Tabellenspalte hinzufügen mit Titel, Ist eine Spalte erforderlich?, Spaltentyp auswählen und Tabelle auswählen sowie den Buttons Abbrechen und Weiter"><figcaption><p>Dialog zum Hinzufügen einer neuen Tabellenspalte</p></figcaption></figure>

3. Füllen Sie den Dialog aus:

| Feld | Was Sie eingeben |
|---|---|
| **Titel** | Bezeichnung, die der Benutzer in der Validierungsmaske sieht, zum Beispiel `Cost Centre`. Verwenden Sie nur Buchstaben und Zahlen (der Hinweis im Dialog lautet *Nur Wörter und Zahlen verwenden*). Leerzeichen werden zu Unterstrichen; Umlaute und Bindestriche werden abgelehnt. DocBits leitet daraus den technischen *Spaltenname* ab (`COST_CENTRE`). |
| **Ist eine Spalte erforderlich?** | Aktivieren, wenn das Dokument nicht freigegeben werden darf, solange die Spalte in einer beliebigen Zeile leer ist. |
| **Spaltentyp auswählen** | Siehe die Typenliste oben. |
| **Tabelle auswählen** | Die Tabelle, die die Spalte erhält. Vorausgewählt, wenn der Dokumenttyp eine oder zwei Tabellen hat. |

4. Klicken Sie auf **Weiter**. Ein Bestätigungsdialog weist darauf hin, dass die neue Spalte für **alle zukünftigen Dokumente aller Lieferanten** gilt, nicht nur für das gerade geöffnete Dokument.

<figure><img src="../../../../../.gitbook/assets/mef178-column-create-confirm-de.png" alt="Bestätigungsdialog „Neue Tabellenspalte anlegen?“ mit den Schaltflächen Abbrechen und Spalte anlegen"><figcaption><p>Bestätigung, bevor die Spalte für alle Lieferanten angelegt wird.</p></figcaption></figure>

5. Prüfen Sie nach dem Anlegen die Einstellungen in der Liste. Read Only und Hidden sind zunächst aus. Use AI steht auf Standard; eine eigene Spalte wird damit normalerweise nicht angefordert. Wählen Sie Ja, wenn die strukturierte KI-Extraktion diese Spalte anfordern soll.

## Nach dem Hinzufügen

* Die Spalte ist bei **bestehenden Dokumenten leer**. Sie wird bei Dokumenten gefüllt, die nach der Änderung hochgeladen oder neu gestartet werden.
* Bei Lieferanten mit **trainierten Regeln** öffnen Sie eines ihrer Dokumente im Tabellentraining und ordnen die neue Spalte zu, sonst bleibt die Spalte für diesen Lieferanten leer. Siehe [Tabellen und Spalten definieren](../../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).
* Setzen Sie bei strukturierter KI-Extraktion die eigene Spalte unter Use AI auf Ja und kontrollieren Sie die Vorschau. Das Anlegen allein fordert sie nicht an. Prüfen Sie gespeicherte Lieferantenzuordnungen und Anweisungen, verarbeiten Sie einen Testbeleg erneut und kontrollieren Sie das Ergebnis.
* Fügen Sie die Spalte dem **Export-Mapping** hinzu, wenn das ERP sie erhalten soll, siehe [Export](../../../document-processing/export/README.md).

## Meldungen

| Meldung | Bedeutung |
|---|---|
| *Column name already exists* | Eine Spalte mit diesem technischen Namen ist bereits in der Tabelle vorhanden, möglicherweise eine ausgeblendete Standardspalte. Wählen Sie einen anderen Titel oder entfernen Sie das Flag *Hidden* bei der vorhandenen Spalte. |
| *Another column with this name already exists.* | Der Server hat beim Speichern eine Spalte mit diesem Namen gefunden. Wählen Sie einen anderen Titel. |
| *Column name already exists – Please activate it in Table Column settings* | Eine allgemeine Meldung, die erscheint, wenn das Anlegen der Spalte fehlschlägt. Ist der Name nicht vergeben, prüfen Sie Titel und Typ und versuchen Sie es erneut; schlägt es weiter fehl, wenden Sie sich an den Support. |
| *No table exists. Please create table before creating columns.* | Der Dokumenttyp hat noch keine Tabelle: Klicken Sie zuerst auf **Neue Tabelle erstellen**. |

Wie die KI die Spalten verwendet, steht unter [Structured Output für Tabellen](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).

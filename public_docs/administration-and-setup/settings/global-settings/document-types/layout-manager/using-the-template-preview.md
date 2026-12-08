# Die Vorlagenvorschau verwenden

Der Layout Builder zeigt Ihr Layout auf einer Arbeitsfläche und kann daneben das **Beispieldokument** anzeigen, auf dem das Layout aufgebaut wurde. Das Beispieldokument ist die Testseite der Vorlage: Damit prüfen Sie, wo jedes Feld und jede Gruppe auf einer echten Seite sitzt, bevor Sie etwas speichern.

Die Beispiele verwenden den Dokumenttyp **Rechnung** und eines seiner **Feldvalidierungs**-Layouts. Den Weg zum Builder beschreibt [Im Layout Builder navigieren](navigating-the-layout-manager.md); kurz:

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie **Rechnung** und wählen Sie auf der Karte **Layouts**. Das öffnet **Layout- und Auswahlregeln**.
3. Wählen Sie **Anzeigen**, um ein Systemlayout schreibgeschützt zu öffnen. Zum Ändern klonen Sie es zuerst. Bei einem bearbeitbaren Layout wählen Sie **Bearbeiten**.

Der Builder hat drei Bereiche: das Panel links mit den Tabs **Struktur**, **Felder** und **Elemente**, die Arbeitsfläche in der Mitte und das Panel **Eigenschaften** rechts. Die Kopfzeile zeigt den Layoutnamen zusammen mit den Auswahlfeldern **Dokumenttyp** und **Layouttyp**.

<figure><img src="../../../../../.gitbook/assets/settings-layout-builder-overview-20261208-de.png" alt="Rechnungslayout im deutschen Layout Builder mit Struktur, Felder und Elemente links, Hauptlayout und Tabelle in der Mitte sowie Eigenschaften rechts"><figcaption><p>Die Schaltfläche Dokument liegt über der Arbeitsfläche neben Hauptlayout und Tabelle.</p></figcaption></figure>

## Die Arbeitsfläche: Hauptlayout und Tabelle

Über der Arbeitsfläche liegen zwei Tabs:

- **Hauptlayout** – die Felder und Gruppen des Layouts. Ziehen Sie hier Felder zwischen Gruppen oder ordnen Sie sie neu an.
- **Tabelle** – der Tabellenbereich des Layouts mit **AI Extracted table**, **Extracted table** und **PO Tables**. Der Schalter neben dem Tabnamen aktiviert oder deaktiviert diesen Bereich.

Wenn Sie ein Feld auf der Arbeitsfläche auswählen, öffnen sich seine Einstellungen im Bereich **Eigenschaften** rechts.

## Das Beispieldokument anzeigen

Wählen Sie in der Tab-Leiste der Arbeitsfläche **Dokument**. Das Beispieldokument öffnet sich in einem Panel **Dokument**, das über die Spalte Eigenschaften gleitet:

- Das Panel zeigt die Seiten des Beispieldokuments, auf die die Layoutbereiche gezeichnet sind.
- **Seitenminiaturen** neben der Seite: ein kleines Bild je Seite des Beispieldokuments. Wählen Sie eine Miniatur, um die Vorschau und die gezeichneten Bereiche auf diese Seite umzuschalten.
- **Vergrößern** und **Verkleinern** in der Panel-Kopfzeile machen die Seite größer oder kleiner.
- **Schließen** (das × in der Panel-Kopfzeile) blendet das Panel aus und zeigt wieder die Spalte Eigenschaften.

Das Beispieldokument bleibt beim Bearbeiten verfügbar: Ordnen Sie das Layout auf der Arbeitsfläche an und prüfen Sie das Ergebnis im Panel an der echten Seite.

<figure><img src="../../../../../.gitbook/assets/settings-layout-document-panel-20261208-de.png" alt="Geöffneter Dokumentbereich rechts über den Feldeigenschaften mit Steuerelementen zum Zoomen und Schließen"><figcaption><p>Der Dokumentbereich öffnet sich rechts über den Eigenschaften. Die sichtbaren Seiten hängen vom hinterlegten Beispieldokument ab.</p></figcaption></figure>

### Das Beispieldokument ersetzen

Wählen Sie in der Panel-Kopfzeile **Upload** (den Pfeil-nach-oben-Button). Das Panel wechselt zu einem Upload-Bereich: Legen Sie ein PDF auf **Drag and Drop file(s) here** ab oder wählen Sie **Upload**, um eine Datei auszuwählen. DocBits liest die Seitenbilder aus der hochgeladenen Datei, sodass die Vorschau immer ein echtes Dokument zeigt.

Verwenden Sie als Beispiel ein typisches Dokument des Typs, den Sie konfigurieren, damit das, was Sie sehen, dem entspricht, wie produktive Dokumente aussehen. Der Upload-Button wird bei schreibgeschützten **System**-Layouts nicht angeboten.

## Elemente hinzufügen und Felder anpassen

- Der Tab **Elemente** listet die **Gruppen** des Layouts und die Palette **Formular-Elemente** auf – Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes und mehr. Ziehen Sie ein Element auf die Arbeitsfläche, um es hinzuzufügen.
- Der Bereich **Eigenschaften** rechts zeigt die Einstellungen des ausgewählten Feldes in vier Abschnitten: **Darstellung**, **Verhalten**, **Werte & Listen** und **Automatisierung**. Der technische Feldname steht über diesen Abschnitten. Die verfügbaren Optionen beschreibt [Feldeigenschaften konfigurieren](configuring-field-properties.md).

## Änderungen speichern

Die Arbeitsfläche und das Beispieldokument zeigen den aktuellen Stand des Layouts – sie speichern von sich aus nichts. Wählen Sie in der oberen Leiste **Speichern**, wenn die Anordnung stimmt; bis dahin existieren Ihre Änderungen nur im Builder. Was das Speichern bewirkt und wie ein Layout die Dokumente erreicht, die es verwenden, beschreibt [Änderungen speichern und anwenden](save-and-apply-changes.md).

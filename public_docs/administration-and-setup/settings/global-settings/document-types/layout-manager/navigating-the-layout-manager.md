# Im Layout Builder navigieren

Verwenden Sie den **Layout Builder**, um die Gruppen und Felder anzuordnen, die Benutzer in einem Dokument sehen. Die Aufnahmen in diesem Artikel zeigen die deutsche Oberfläche am Beispiel des Rechnungs-Layouts in einer Sandbox-Organisation.

## Das Rechnungs-Layout öffnen

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Suchen Sie **Rechnung** und wählen Sie in der Link-Zeile unter dem Namen **Layouts**.
3. Wählen Sie in der Layoutliste **Bearbeiten** beim Layout, das Sie bearbeiten möchten. Der Layout Builder öffnet sich für diesen Dokumenttyp. Ein **Systemstandard**-Layout zeigt **View** statt **Bearbeiten** und öffnet sich schreibgeschützt.

Der Link **Layouts** öffnet immer **Layout- und Auswahlregeln**. Ist **Manage Layouts** für den Dokumenttyp ausgeschaltet, öffnen sich die Layouts stattdessen im herkunftsbasierten Builder; siehe [Origin-Layouts](../../../../setup/document-types/origin-layouts.md). Wenn Sie eine Builder-Adresse ohne Layout öffnen, bringt DocBits Sie zur Liste zurück: Ein Layout wird nur angelegt, wenn Sie **Neues Layout** wählen.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-de.png" alt="Liste der Dokumenttypen mit der Karte Rechnung und ihrem Link Layouts"><figcaption><p>Öffnen Sie <strong>Layouts</strong> auf der Karte Rechnung.</p></figcaption></figure>

In der Kopfzeile des Builders sehen Sie den Namen des Layouts mit einem Stift-Symbol zum Umbenennen (ein Layout braucht zum Speichern einen Namen), den **Dokumenttyp** und den **Layouttyp** des Layouts.

Wählen Sie einen anderen **Dokumenttyp** oder **Layouttyp**, um zu einem Layout dieses Typs zu wechseln. Hat Ihre Organisation genau ein Layout des Zieltyps, öffnet es sich. Hat sie mehrere, bittet DocBits Sie, eines zu wählen (**Layout auswählen**). Gibt es noch keines, werden Sie gefragt, ob es angelegt werden soll: **Copy default** kopiert das Systemstandard-Layout, **Create empty** beginnt mit einem leeren Layout. Das neue Layout wird nach dem Dokumenttyp und dem Layouttyp benannt. Nicht gespeicherte Änderungen werden zuvor geprüft, siehe [Änderungen speichern und anwenden](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-de.png" alt="Dialog Layout auswählen für Rechnung – Genehmigung mit den vorhandenen Layouts und ihrem Datum der letzten Bearbeitung"><figcaption><p>Der Dialog <strong>Layout auswählen</strong> erscheint, wenn mehrere Layouts des Zieltyps existieren.</p></figcaption></figure>

## Mit den drei Tabs arbeiten

Das Panel auf der linken Seite hat drei Tabs: **Struktur**, **Felder** und **Elemente**. Der Layout Builder öffnet mit dem Tab **Felder**.

**Struktur** zeigt das Layout als Baum, in derselben Reihenfolge, in der Gruppen und Felder im Dokument erscheinen. Klappen Sie eine Gruppe über das Chevron-Symbol auf, um ihre Felder zu sehen; den technischen Feldnamen zeigt das Panel **Eigenschaften**. Das Suchfeld filtert den Baum, und wenn Sie eine Zeile auswählen, wird dasselbe Element auf der Arbeitsfläche ausgewählt.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-de.png" alt="Layout Builder mit geöffnetem Tab Struktur: der aufgeklappte Gruppenbaum mit dem ausgewählten Feld supplier_id, das Rechnungs-Layout auf der Arbeitsfläche und das Eigenschaften-Panel auf der rechten Seite"><figcaption><p>Der Struktur-Baum, die Arbeitsfläche und das Eigenschaften-Panel.</p></figcaption></figure>

**Felder** listet alle Felder, die der Dokumenttyp anbietet, gruppiert nach ihren Gruppen. Der Zähler neben einem Gruppennamen zeigt, wie viele ihrer Felder bereits platziert sind, zum Beispiel **4/14**. Die drei Symbolschalter unter dem Suchfeld begrenzen die Liste: alle Felder, nur die noch nicht platzierten Felder oder nur die ausgeblendeten Felder. Neben jeder Bezeichnung zeigt die Liste den technischen Feldnamen in Grau (bei langen Namen gekürzt; fahren Sie mit der Maus über das Feld, um ihn vollständig zu sehen). Auch das Panel **Eigenschaften** zeigt ihn, und das Feld selbst konfigurieren Sie in den [Feldeinstellungen](../fields/configuring-field-properties-1.md). Ein grünes Häkchen markiert Felder, die bereits im Layout stehen.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-de.png" alt="Tab Felder mit den drei Filterschaltern unter dem Suchfeld, der geöffneten Gruppe Details der Rechnung mit dem Zähler 4/14 und Feldern, die bereits platziert sind (ausgegraut, mit Häkchen)"><figcaption><p>Filtern Sie die Felder und erkennen Sie platzierte Felder am Häkchen.</p></figcaption></figure>

**Elemente** enthält die Bausteine, die Sie auf die Arbeitsfläche ziehen: **Gruppen** mit den Gruppen dieses Layouts und **Formular-Elemente**. Die Formularelemente hängen vom Bildschirm ab:

- **Feldvalidierungs**-Layouts: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields und Sub Group.
- **Genehmigungs**-, **Ablehnungs**- und **Review**-Layouts: eine andere Palette mit PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes und Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-de.png" alt="Tab Elemente mit dem Bereich Gruppen, der die Gruppen dieses Layouts auflistet, und dem Bereich Formular-Elemente mit den Bausteinen"><figcaption><p>Die Paletten Gruppen und Formular-Elemente.</p></figcaption></figure>

## Elemente platzieren und anordnen

- Ziehen Sie ein Feld aus **Felder** oder ein Element aus **Elemente** in die Gruppe, in der es erscheinen soll. Bereits platzierte Felder tragen im Tab **Felder** ein Häkchen.
- Ziehen Sie ein Feld innerhalb einer Gruppe oder zwischen Gruppen, um es neu anzuordnen.
- Das **+** über der Arbeitsfläche fügt eine leere Gruppe hinzu; das JSON-Symbol daneben erzeugt eine Gruppe aus einer JSON-Definition.
- In der Kopfzeile einer Gruppe benennen Sie die Gruppe im Feld **Titel der Gruppe** um, kopieren ihr JSON, verschieben sie nach unten oder oben oder löschen sie. Mit dem Ziehgriff am rechten Rand der Kopfzeile verschieben Sie die Gruppe.
- Wählen Sie ein Feld auf der Arbeitsfläche aus, um rechts seine Eigenschaften zu öffnen. Die kleine Symbolleiste unter dem ausgewählten Feld entfernt es aus dem Layout.

## Das Eigenschaften-Panel

Das Panel **Eigenschaften** auf der rechten Seite ist immer geöffnet und folgt dem Element, das Sie ausgewählt haben. Seine Einstellungen sind in vier Abschnitte gegliedert: **Darstellung**, **Verhalten**, **Werte & Listen** und **Automatisierung**. Dazu kommen **Borders & spacing** für Gruppen und horizontale Trennlinien und **Table** für Tabellenelemente; es werden nur die Abschnitte angezeigt, die für das ausgewählte Element gelten. Unter **Darstellung** finden Sie die Bezeichnung, den Feldnamen und die **Element Width in Percentage**, die Sie mit den Voreinstellungen 25, 33, 50, 66, 75 und 100 setzen. Die einzelnen Optionen beschreibt [Feldeigenschaften im Layout Builder konfigurieren](configuring-field-properties.md).

Validierung, OCR und Abgleich gehören zum Feld selbst, nicht zum Layout: Konfigurieren Sie sie in den separaten [Fields-Einstellungen](../fields/configuring-field-properties-1.md).

## Vorschau und Speichern

Die Arbeitsfläche zeigt das Layout so, wie es später im Dokument aussieht. Wechseln Sie mit den Tabs **Hauptlayout** und **Tabelle** zwischen der Seite und der Tabelle mit den Positionen, und öffnen Sie mit **Dokument** das Beispieldokument neben der Arbeitsfläche. Siehe [Die Vorlagenvorschau verwenden](using-the-template-preview.md).

Wählen Sie abschließend **Speichern** in der Kopfzeile (oder drücken Sie **Strg+S**). Die Prüfung vor dem Speichern, Rückgängig und Wiederholen, die JSON-Schaltflächen, die Layout-Einstellungen und – für den herkunftsbasierten Builder – Standardvorlagen und das Anwenden eines Layouts auf Origins beschreibt [Änderungen speichern und anwenden](save-and-apply-changes.md).

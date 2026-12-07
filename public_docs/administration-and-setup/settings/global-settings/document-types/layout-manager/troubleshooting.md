# Fehlerbehebung

## Häufige Probleme beheben

### Felder stimmen nicht mit den gescannten Belegen überein:

* Vergleichen Sie das Layout mit dem Beispieldokument: Öffnen Sie das Layout im **Layout Builder** und zeigen Sie mit **Dokument** über der Arbeitsfläche das gescannte Dokument neben den Feldern an.
* Prüfen Sie, ob das Feld, das Sie auf der Arbeitsfläche sehen, das Feld ist, das Sie meinen. Wählen Sie es aus und lesen Sie den grauen **Field Name** im Bereich **Eigenschaften** – zwei Felder können ähnliche Bezeichnungen tragen, und der technische Name ist der, der erfasst wird.
* Prüfen Sie, ob das Feld dort platziert ist, wo Benutzer es erwarten. **Struktur** zeigt das Layout als Baum in der Reihenfolge, in der es im Dokument erscheint; wählen Sie dort eine Zeile, um dasselbe Element auf der Arbeitsfläche auszuwählen, und ziehen Sie Gruppen und Felder auf der Arbeitsfläche, um sie neu anzuordnen.
* Fehlt ein Feld auf dem Bildschirm, öffnen Sie **Felder**, stellen Sie den Filter auf **Unused** und ziehen Sie das Feld in die Gruppe, zu der es gehört.

### Ein Feld lässt sich nicht eingeben oder ist im Dokument nicht sichtbar:

* Wählen Sie das Feld und prüfen Sie seine **Eigenschaften**: **Readonly** lässt das Feld sichtbar, aber nicht bearbeitbar, **Hidden** hält es aus dem Layout heraus. Beides wird je Layout festgelegt, sodass sich dasselbe Feld auf den Bildschirmen Validierung, Genehmigung, Ablehnung und Prüfung unterschiedlich verhalten kann.
* **Element width** legt fest, wie viel der Zeile ein Feld einnimmt – 25, 33, 50, 66, 75 oder 100 Prozent der Breite.

### Daten werden nicht korrekt extrahiert:

* Der Layout Builder legt nur fest, welche Felder in welcher Reihenfolge angezeigt werden. Extraktion, OCR und Abgleich werden am Feld selbst konfiguriert: Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, suchen Sie den Dokumenttyp und wählen Sie **Felder**.
* Prüfen Sie die Erfassungsqualität am Beispieldokument in der Vorschau **Dokument**, bevor Sie das Layout ändern – ein dort falsch erfasstes Feld ist ein Problem der Feldeinstellungen oder des Modells, kein Layoutproblem.

### Fehlerhafte Datenvalidierung:

* Validierungsregeln gehören nicht zum Layout. Prüfen Sie sie in den Einstellungen **Validierungsregeln** des Dokumenttyps und in den **Feldeinstellungen** des betroffenen Feldes.
* Im Layout ändern **Readonly**, **Hidden** und eine **Label**-Bezeichnung nur, was der Benutzer sieht; sie können einen Wert weder gültig noch ungültig machen.

### Das Layout lässt sich nicht speichern:

* Ein Dialog listet auf, was nicht stimmt: Das Layout hat keinen Namen, ein Feld wird doppelt verwendet, eine Gruppe ist leer oder ein Feld existiert in den Feldeinstellungen des Dokumenttyps nicht mehr. Wählen Sie einen Eintrag, um zum Element zu springen und es zu beheben. Bei fehlenden Feldern entfernt **Remove missing fields (and save)** die betroffenen Elemente und speichert; platzieren Sie das Feld danach unter seinem neuen Namen erneut. Siehe [Änderungen speichern und anwenden](save-and-apply-changes.md).
* **Speichern** ist ausgegraut, solange nichts geändert wurde. Ein **Systemstandard**-Layout hat gar keinen Button **Speichern** – klonen Sie es zuerst.

### Eine Layoutänderung erreicht die Dokumente nicht:

* Wählen Sie in der Kopfzeile des Layout Builders **Speichern** – ein Layout wird nur gespeichert, wenn Sie es speichern.
* Jeder Bildschirm hat eigene Layouts und eigene Regeln: Die Tabs **Feldvalidierung**, **Genehmigung**, **Ablehnen** und **Review** enthalten getrennte Layouts, sodass eine Regel auf dem Genehmigungsbildschirm den Validierungsbildschirm nie ändert.
* Prüfen Sie, ob das Dokument tatsächlich dieses Layout erhält. Öffnen Sie **Auswahlregeln** für den Bildschirm und sehen Sie sich die Regel an, die zur Origin des Dokuments passt – Regeln werden nach Priorität ausgewertet, und der erste Treffer gewinnt. Die Zeile **FALLBACK** ist das Layout, das verwendet wird, wenn keine Regel passt.
* Das **Systemstandard**-Layout lässt sich ansehen, aber nicht ändern. Wählen Sie auf seiner Karte **Klon**, bearbeiten Sie die Kopie und richten Sie eine Auswahlregel darauf aus.

### Dokumentlayouts sind unübersichtlich oder ineffizient:

* Gruppieren Sie zusammengehörige Felder, statt alles in einem Block aufzulisten, und setzen Sie die Felder, die Benutzer zuerst brauchen, an den Anfang jeder Gruppe.
* Halten Sie zusammengehörige Felder mit **Element width** nebeneinander und legen Sie mit **Tab index** die Reihenfolge fest, in der die Tastatur durch die Felder wechselt.
* Verwenden Sie für Positionen die Ansicht **Tabelle** der Arbeitsfläche – eine lange Positionstabelle ist leichter lesbar, wenn die wichtigen Spalten zuerst stehen.

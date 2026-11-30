# Layout-Manager

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>Der Layout-Manager für den Dokumenttyp Invoice.</figcaption></figure>

Der **Layout-Manager** bestimmt, wie ein Dokumenttyp für die Personen aussieht, die Dokumente validieren, genehmigen, ablehnen und prüfen: welche Felder und Gruppen auf dem Bildschirm erscheinen, in welcher Reihenfolge und wie sich jedes Feld verhält. Jeder Dokumenttyp hat eigene Layouts.

Die Seite öffnet sich als **Layouts & Selection Rules**: Layouts sind wiederverwendbare Feldanordnungen, unabhängig von der Herkunft des Dokuments, und Regeln legen fest, welches Layout ein Dokument erhält.

#### Bildschirme und Layouttypen

Validierung, Genehmigung, Ablehnung und Prüfung sind getrennte Bildschirme, und jeder von ihnen hat eigene Layouts, eigene Regeln und ein eigenes Standardlayout – eine Genehmigungsregel ändert nie den Validierungsbildschirm. Der Wechsel zwischen den Bildschirmen erfolgt über die Tabs **Field Validation**, **Approval**, **Reject** und **Review**.

#### Layout-Karten

Auf dem Tab **Layouts** ist jedes Layout des ausgewählten Bildschirms eine Karte. Eine Karte zeigt den Layoutnamen, ob es zur eigenen Organisation gehört (**Custom**) oder das **System default** ist, wann es zuletzt bearbeitet wurde und ob eine Auswahlregel darauf verweist. **Edit** öffnet das Layout im Layout Builder, **Clone** kopiert es unter einem frei gewählten Namen und **Delete** entfernt es – das Systemstandard-Layout lässt sich nur ansehen, nicht ändern oder löschen. **New layout** fragt nach einem Namen und öffnet den Layout Builder mit dem neuen, leeren Layout. Der Filter über den Karten wechselt zwischen **All**, **My layouts** und **System**-Layouts.

#### Der Layout Builder

**Edit** öffnet den [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** und **Elements** auf der linken Seite – das Layout als Baum, jedes Feld des Dokumenttyps mit einem Zähler der bereits platzierten Felder sowie die Gruppen und Formularelemente, die sich auf die Arbeitsfläche ziehen lassen.
* Die **Arbeitsfläche** in der Mitte zeigt das Layout so, wie es der Anwender sieht. **Main layout** und **Table** wechseln zwischen der Seite und einer Positionstabelle, **Document** öffnet das Beispieldokument daneben.
* Der Bereich **Properties** auf der rechten Seite folgt dem ausgewählten Element; seine Einstellungen sind in **Display**, **Behaviour**, **Values & lists** und **Automation** gruppiert. Gruppen und horizontale Trennlinien haben zusätzlich **Borders & spacing**.

**Save** in der Kopfzeile speichert das Layout. Die übrigen Aktionen der Kopfzeile sind unter [Änderungen speichern und anwenden](save-and-apply-changes.md) beschrieben.

#### Welches Layout ein Dokument erhält

Der Tab **Selection rules** jedes Bildschirms enthält die Regeln, die das Layout auswählen, und die Zeile **FALLBACK** ist das Standardlayout, das verwendet wird, wenn keine Regel passt. Siehe [Layout-Auswahlregeln](layout-selection-rules.md).

#### Verwandte Seiten

* [Zweck und Verwendung](purpose-and-use.md)
* [Navigieren im Layout Builder](navigating-the-layout-manager.md)
* [Konfigurieren von Feldeigenschaften](configuring-field-properties.md)
* [Verwendung der Vorlagenvorschau](using-the-template-preview.md)
* [Änderungen speichern und anwenden](save-and-apply-changes.md)
* [Layout-Auswahlregeln](layout-selection-rules.md)
* [Bewährte Vorgehensweisen](best-practices.md)
* [Fehlerbehebung](troubleshooting.md)

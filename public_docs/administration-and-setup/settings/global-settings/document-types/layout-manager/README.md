# Layout-Manager

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts und Auswahlregeln für den Dokumenttyp Invoice: die Tabs Layouts und Auswahlregeln, der Chip Dokumenttyp, die Bildschirm-Tabs Feldvalidierung, Genehmigung, Ablehnen und Review, die Layout-Karten mit dem Badge Benutzerdefiniert und den Aktionen Edit, Klon und Delete sowie der Button New layout"><figcaption><em>Abbildung · Englisch</em> — Der Layout-Manager für den Dokumenttyp Invoice.</figcaption></figure>

Der **Layout-Manager** bestimmt, wie ein Dokumenttyp für die Personen aussieht, die Dokumente validieren, genehmigen, ablehnen und prüfen: welche Felder und Gruppen auf dem Bildschirm erscheinen, in welcher Reihenfolge und wie sich jedes Feld verhält. Jeder Dokumenttyp hat eigene Layouts.

Der Link **Layouts** auf der Karte des Dokumenttyps öffnet immer diese Seite, **Layouts & Selection Rules**. Layouts sind wiederverwendbare Feldanordnungen, unabhängig von der Herkunft des Dokuments, und [Auswahlregeln](layout-selection-rules.md) legen fest, welches Layout ein Dokument erhält. Ist **Manage Layouts** für den Dokumenttyp ausgeschaltet, verwaltet die Seite nur die Layouts, und sie öffnen sich im herkunftsbasierten Builder, der unter [Origin-Layouts](../../../../setup/document-types/origin-layouts.md) beschrieben ist.

#### Bildschirme und Layouttypen

Validierung, Genehmigung, Ablehnung und Prüfung sind getrennte Bildschirme, und jeder von ihnen hat eigene Layouts, eigene Regeln und ein eigenes Standardlayout – eine Genehmigungsregel ändert nie den Validierungsbildschirm. Der Wechsel zwischen den Bildschirmen erfolgt über die Tabs **Feldvalidierung**, **Genehmigung**, **Ablehnen** und **Review**.

#### Layout-Karten

Auf dem Tab **Layouts** ist jedes Layout des ausgewählten Bildschirms eine Karte. Eine Karte zeigt den Layoutnamen, ob es zu Ihrer Organisation gehört (**Benutzerdefiniert**) oder das **Systemstandard**-Layout ist, wann es zuletzt bearbeitet wurde und ob eine Auswahlregel darauf verweist (**Not targeted by rules** oder **Target of n rules**). **Edit** öffnet das Layout im Layout Builder. **Klon** kopiert es unter einem von Ihnen gewählten Namen; als Name wird der Layoutname gefolgt von **(Clone)** vorgeschlagen, und ein bereits vergebener Name erhält eine Nummer, zum Beispiel **(2)**. **Delete** entfernt ein benutzerdefiniertes Layout nach Ihrer Bestätigung; ein Layout, auf das noch eine Auswahlregel verweist, lässt sich erst löschen, wenn Sie die Regel ändern oder entfernen. Das Systemstandard-Layout lässt sich nur ansehen (**View** statt **Edit**) und klonen, nicht ändern oder löschen. **New layout** fragt nach einem Namen und öffnet den Layout Builder mit dem neuen, leeren Layout. Wo pro Typ nur ein Layout möglich ist (der herkunftsbasierte Builder), öffnet DocBits das vorhandene Layout und weist Sie darauf hin, statt ein zweites anzulegen. Der Filter über den Karten wechselt zwischen **All**, **My layouts** und **System**-Layouts.

#### Der Layout Builder

**Edit** öffnet den [Layout Builder](navigating-the-layout-manager.md):

* **Struktur**, **Felder** und **Elemente** auf der linken Seite – das Layout als Baum, jedes Feld des Dokumenttyps mit einem Zähler der bereits platzierten Felder sowie die Gruppen und Formularelemente, die sich auf die Arbeitsfläche ziehen lassen.
* Die **Arbeitsfläche** in der Mitte zeigt das Layout so, wie es der Anwender sieht. **Hauptlayout** und **Tabelle** wechseln zwischen der Seite und einer Positionstabelle, **Dokument** öffnet das Beispieldokument daneben.
* Der Bereich **Eigenschaften** auf der rechten Seite folgt dem ausgewählten Element; seine Einstellungen sind in **Darstellung**, **Verhalten**, **Werte & Listen** und **Automatisierung** gruppiert. Gruppen und horizontale Trennlinien haben zusätzlich **Borders & spacing**, und Tabellenelemente haben einen Abschnitt **Table**.

**Speichern** in der Kopfzeile speichert das Layout; zuvor prüft DocBits das Layout auf Probleme wie einen fehlenden Namen, ein doppelt verwendetes Feld oder eine leere Gruppe. Die Prüfung, Rückgängig und Wiederholen, die JSON-Schaltflächen und die Layout-Einstellungen beschreibt [Änderungen speichern und anwenden](save-and-apply-changes.md).

#### Welches Layout ein Dokument erhält

Der Tab **Auswahlregeln** jedes Bildschirms enthält die Regeln, die das Layout auswählen, und die Zeile **FALLBACK** ist das Standardlayout, das verwendet wird, wenn keine Regel passt. Regeln werden bei jedem Öffnen eines Dokuments geprüft, sodass eine gespeicherte Layoutänderung auch für bereits früher verarbeitete Dokumente gilt. Siehe [Layout-Auswahlregeln](layout-selection-rules.md).

#### Bewährte Vorgehensweisen

* Gruppieren Sie zusammengehörige Felder und setzen Sie die Felder, die Benutzer zuerst brauchen, an den Anfang jeder Gruppe.
* Klonen Sie das Standardlayout und passen Sie die Kopie an, statt bei null anzufangen, damit alle Layouts dieselbe Grundstruktur behalten. Das Systemstandard-Layout lässt sich nur ansehen.
* Einstellungen für Pflichtfelder, Validierung und OCR gehören zum Feld, nicht zum Layout; ein Layout bestimmt nur, was wo angezeigt wird.
* Öffnen Sie nach einer Änderung ein echtes Dokument des Typs und prüfen Sie das Ergebnis. Die Layouts für die Bildschirme Validierung, Genehmigung, Ablehnung und Prüfung sind getrennt.

#### Verwandte Seiten

* [Im Layout Builder navigieren](navigating-the-layout-manager.md)
* [Konfigurieren von Feldeigenschaften](configuring-field-properties.md)
* [Verwendung der Vorlagenvorschau](using-the-template-preview.md)
* [Änderungen speichern und anwenden](save-and-apply-changes.md)
* [Layout-Auswahlregeln](layout-selection-rules.md)
* [Fehlerbehebung](troubleshooting.md)

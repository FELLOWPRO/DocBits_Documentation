# EDI-Einstellungen

Electronic Data Interchange (EDI) ist der automatisierte Austausch von Geschäftsdokumenten wie Bestellungen, Auftragsbestätigungen, Versandanzeigen und Rechnungen zwischen Unternehmen. In DocBits steuern die EDI-Einstellungen, wie eine eingehende EDI-Nachricht (zum Beispiel eine X12-810-Rechnung oder eine 850-Bestellung) gelesen, in XML umgewandelt und den DocBits-Feldern zugeordnet wird, sodass sie wie jedes andere Dokument verarbeitet wird.

## Wo Sie die Einstellungen finden

**Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, öffnen Sie dann **E-Doc** beim Dokumenttyp, den Sie konfigurieren möchten (zum Beispiel Rechnung oder Bestellung), und klappen Sie das Format **EDI** auf. Diese Dateien werden normalerweise von Administratoren gepflegt. Ändern Sie diese Dateien nur, wenn Sie die Formate elektronischer Dokumente für Ihre Organisation pflegen.

## Die vier Konfigurationsdateien

Eine EDI-Vorlage besteht aus bis zu vier Dateien je Dokumenttyp. DocBits wendet sie in dieser Reihenfolge an:

| Schritt | Datei | Typ | Was sie bewirkt | Anleitung |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Gruppiert wiederkehrende EDI-Segmente (zum Beispiel `N1` bis `N4`), sodass zusammengehörige Segmente als eine Einheit gelesen werden. | [Anleitung zum Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Wandelt die geparste EDI-Nachricht in das strukturierte XML um, das DocBits verwendet. | [Anleitung zur Transformation](edi-transformation-file-guide.md) |
| 3 | Extraction Paths | JSON | Ordnet XPath-Ausdrücke in diesem XML DocBits-Feldern und Tabellenspalten zu. | [Anleitung zu Extraction Paths](edi-extraction-paths-file-guide.md) |
| 4 | Preview | XSLT | Steuert die lesbare Darstellung des strukturierten Dokuments. | [Anleitung zur Vorschau](edi-preview-file-guide.md) |

Referenztabellen auf Feldebene je Nachrichtentyp finden Sie unter [EDI-Zuordnungen](edi-mappings/README.md). Kurze Anleitungen gibt es auf der Seite [EDI-Videos](edi-videos.md). Beachten Sie, dass eine [Gutschrift als Rechnung erkannt werden kann](../credit-note-recognized-as-invoice.md), wenn der Typcode nicht korrekt zugeordnet ist.

## So funktionieren Versionen

Jede Datei hat in der Kopfzeile ihrer Detailseite ein Versions-Dropdown mit dem Status jeder Version (**Aktiv**, **Genehmigt** oder **Entwurf**). Die aktive Version kann nicht direkt bearbeitet werden: Wählen Sie **Bearbeiten**, um einen Entwurf zu erstellen, ändern und testen Sie den Entwurf und aktivieren Sie ihn dann mit dem Häkchen im Dropdown. Das Aktivieren einer Version ersetzt für neue Dokumente die bisher aktive Version; testen Sie daher vor dem Aktivieren.

## Empfehlungen

* Testen Sie jeden Entwurf mit **Alle Schritte ausführen** und einem repräsentativen EDI-Dokument, das Sie unter **Beispieldokument** auswählen, bevor Sie ihn aktivieren.
* Halten Sie nach Möglichkeit pro Entwurf nur eine Änderung vor, damit Sie erkennen, welche Änderung einen Unterschied verursacht hat.
* Frühere Versionen bleiben zur Orientierung im Versions-Dropdown. Eine auf den Standard zurückgesetzte oder gelöschte Datei verliert alle ihre benutzerdefinierten Versionen.
* Halten Sie fest, warum eine Änderung vorgenommen wurde, zum Beispiel in Ihrem eigenen Änderungsprotokoll.

Wenn etwas nicht wie erwartet funktioniert, lesen Sie die [Fehlerbehebung](troubleshooting-5.md).

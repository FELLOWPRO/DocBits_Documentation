# EDI-Vorschau: Dateileitfaden

Die Datei **PREVIEW** steuert, wie ein strukturiertes EDI-Dokument für Menschen lesbar dargestellt wird. In DocBits ist sie eine **XSLT**-Konfiguration, getrennt von der JSON-Zuordnung **EXTRACTION PATHS**. Verwenden Sie diese Anleitung, wenn Sie die Formate elektronischer Dokumente für Ihre Organisation pflegen.

## Die Preview-Datei finden

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und öffnen Sie **E-Doc** beim betreffenden Dokumenttyp.
2. Klappen Sie das elektronische Format auf, zum Beispiel **EDI**.
3. Wählen Sie die Karte **Preview** (Typ XSLT). Diese Karte ist die Stylesheet-Datei; zum Testen verwenden Sie auf der Detailseite **Beispieldokument** und **Alle Schritte ausführen** (siehe unten).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-de.png" alt="Liste des EDI-Formats mit den getrennten Zeilen PREVIEW (XSLT) und EXTRACTION PATHS (JSON)"><figcaption>Wählen Sie den Schritt Preview (XSLT) des EDI-Formats.</figcaption></figure>

## Editor und Versionen verstehen

Die Kopfzeile der Detailseite zeigt das Format und ein Versions-Dropdown. **Aktiv** kennzeichnet die aktuell verwendete Version. Der Editor enthält ein XSLT-Stylesheet. Sein HTML und CSS steuern Layout und Aussehen; XSLT fügt Werte aus dem strukturierten Dokument ein. **Formatieren** ordnet den Quelltext zur besseren Lesbarkeit an und aktiviert keine Version.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-preview-de.png" alt="Detailseite PREVIEW (XSLT) mit aktiver Version, Stylesheet und Schaltfläche Formatieren"><figcaption>Das Stylesheet PREVIEW und seine Versionen.</figcaption></figure>

**Bearbeiten** (oder der Stift im Versions-Dropdown) erstellt einen **Entwurf** für Änderungen. Aktivieren Sie den Entwurf nach der Prüfung Ihrer Änderungen mit seinem Häkchen im Dropdown. Eine aktivierte Version ersetzt die bisher aktive. Löschen Sie mit dem Papierkorb-Symbol nur einen nicht benötigten Entwurf. **Speichern** ist deaktiviert, solange das Stylesheet kein wohlgeformtes XML ist.

## Eine Vorschau testen

Wählen Sie ein **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. Prüfen Sie das angezeigte Dokument darauf, ob Beschriftungen, Werte und Tabellenzeilen lesbar sind.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="Testbereich der Preview-XSLT mit einem Feld für die Dokument-ID und der Schaltfläche Test (ältere Ansicht, englische Oberfläche)"><figcaption>Testen Sie die ausgewählte Preview-Version mit einem echten Beispieldokument vor der Aktivierung (ältere Ansicht).</figcaption></figure>

Für die Zuordnung von Feldern zum XML verwenden Sie die [Anleitung zu Extraction Paths](edi-extraction-paths-file-guide.md). Zum Quellumwandlungsschritt siehe die [Anleitung zur Transformation](edi-transformation-file-guide.md). Der [EDI-Videoleitfaden](edi-videos.md) bietet eine Schritt-für-Schritt-Vorführung.

# EDI-Vorschau: Dateileitfaden

Die Datei **PREVIEW** steuert, wie ein strukturiertes EDI-Dokument für Menschen lesbar dargestellt wird. In DocBits ist sie eine **XSLT**-Konfiguration, getrennt von der JSON-Zuordnung **EXTRACTION PATHS**. Verwenden Sie diese Anleitung, wenn Sie die Formate elektronischer Dokumente für Ihre Organisation pflegen.

## Die Preview-Datei finden

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und öffnen Sie **E-Doc** beim betreffenden Dokumenttyp.
2. Klappen Sie das elektronische Format auf, zum Beispiel **EDI**.
3. Wählen Sie die Karte **Vorschau** (Typ XSLT). Diese Karte ist die Stylesheet-Datei; zum Testen verwenden Sie auf der Detailseite **Beispieldokument** und **Alle Schritte ausführen** (siehe unten).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-de.png" alt="Das EDI-Format in der E-Doc-Verwaltung mit den Karten Transformation, Extraktionspfade und Vorschau, verbunden durch Pfeile, und der Strukturbeschreibung darunter, jeweils mit Standard und ihrem Typ"><figcaption><p>Die drei Schritte des EDI-Formats und die Strukturbeschreibung.</p></figcaption></figure>

## Editor und Versionen verstehen

Die Kopfzeile der Detailseite zeigt das Format und ein Versions-Dropdown. **Aktiv** kennzeichnet die aktuell verwendete Version. Der Editor enthält ein XSLT-Stylesheet. Sein HTML und CSS steuern Layout und Aussehen; XSLT fügt Werte aus dem strukturierten Dokument ein. **Formatieren** ordnet den Quelltext zur besseren Lesbarkeit an und aktiviert keine Version.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-preview-code-20261207-de.png" alt="Der Schritt Vorschau des EDI-Formats im Tab Code mit dem Versions-Dropdown (v1 Aktiv), der Schaltfläche Bearbeiten, einem Hinweis zum Umwandeln in eine Builder-Vorlage, der Schaltfläche Format und dem XSLT-Stylesheet"><figcaption><p>Das Stylesheet der Vorschau und seine Version.</p></figcaption></figure>

**Bearbeiten** (oder der Stift im Versions-Dropdown) erstellt einen **Entwurf** für Änderungen. Aktivieren Sie den Entwurf nach der Prüfung Ihrer Änderungen mit seinem Häkchen im Dropdown. Eine aktivierte Version ersetzt die bisher aktive. Löschen Sie mit dem Papierkorb-Symbol nur einen nicht benötigten Entwurf. **Speichern** ist deaktiviert, solange das Stylesheet kein wohlgeformtes XML ist.

## Eine Vorschau testen

Wählen Sie ein **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. Prüfen Sie das angezeigte Dokument darauf, ob Beschriftungen, Werte und Tabellenzeilen lesbar sind.

Für die Zuordnung von Feldern zum XML verwenden Sie die [Anleitung zu Extraction Paths](edi-extraction-paths-file-guide.md). Zum Quellumwandlungsschritt siehe die [Anleitung zur Transformation](edi-transformation-file-guide.md). Der [EDI-Videoleitfaden](edi-videos.md) bietet eine Schritt-für-Schritt-Vorführung.

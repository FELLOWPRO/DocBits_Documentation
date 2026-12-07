# EDI-Transformationsdatei: Leitfaden

Die Konfiguration **TRANSFORMATION** wandelt die EDI-Eingabe in das strukturierte XML um, das DocBits verwendet. Sie ist ein **XSLT**-Stylesheet. Dieser Leitfaden richtet sich an Personen, die ein Format für elektronische Dokumente pflegen; zur Prüfung einer Änderung benötigen Sie ein repräsentatives EDI-Dokument.

## Die Transformation öffnen

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen** und öffnen Sie **E-Doc** für den Dokumenttyp, den Sie konfigurieren möchten.
2. Klappen Sie das Format **EDI** auf. Seine Schritte werden als Pipeline-Karten angezeigt. Wählen Sie die Karte **Transformation** (Typ XSLT). Die Screenshots zeigen den Dokumenttyp **Bestellung**; die Schritte sind für andere Dokumenttypen dieselben.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-de.png" alt="Das EDI-Format in der E-Doc-Verwaltung mit den Karten Transformation, Extraktionspfade und Vorschau, verbunden durch Pfeile, und der Strukturbeschreibung darunter, jeweils mit Standard und ihrem Typ"><figcaption><p>Die drei Schritte des EDI-Formats und die Strukturbeschreibung.</p></figcaption></figure>

## Stylesheet und Version lesen

Die Kopfzeile zeigt das Format und ein Dropdown mit seinen Versionen; **Aktiv** kennzeichnet die aktuell verwendete Version. Das Stylesheet erscheint im Editor. Das gezeigte Beispiel kopiert mit `xsl:value-of` Werte wie die Bestellnummer (`//BEG/BEG03`) und das Bestelldatum aus der EDI-Eingabe in eine XML-Struktur `PURCHASE_ORDER`, mit einer `ORDER_LINE` je `PO1`-Position. Eine Rechnungstransformation funktioniert genauso, erzeugt aber eine Rechnungsstruktur. Ihr Dokument kann andere EDI-Pfade verwenden. **Formatieren** ordnet den Quelltext zur besseren Lesbarkeit an; es aktiviert keine Version. Wenn Sie einen Standardschritt bearbeiten, erstellt DocBits zuerst die eigene Kopie Ihrer Organisation.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-de.png" alt="Der Schritt Transformation des EDI-Formats im Tab Code mit dem Versions-Dropdown (v4 Aktiv), der Schaltfläche Bearbeiten, dem Feld Beispieldokument und dem XSLT-Stylesheet"><figcaption><p>Die aktive EDI-Transformation einer Bestellung im Tab Code.</p></figcaption></figure>

**Bearbeiten** (oder der Stift im Versions-Dropdown) erstellt einen **Entwurf** für Änderungen. Prüfen und testen Sie den Entwurf, bevor Sie ihn mit seinem Häkchen im Dropdown aktivieren. Eine aktivierte Version ersetzt die bisher aktive. Das Papierkorb-Symbol löscht einen nicht benötigten Entwurf; es wird nur bei inaktiven Entwürfen angeboten, wenn mehr als eine Version existiert.

## Vor der Aktivierung testen

Wählen Sie ein **Beispieldokument** (eines der neuesten Dokumente dieses Formats oder eine eingefügte Dokument-ID bzw. URL) und klicken Sie auf **Alle Schritte ausführen**. Prüfen Sie die zurückgegebene Ausgabe anhand des Originaldokuments und Ihrer erwarteten XML-Felder.

Nach der Transformation ordnet DocBits mit den [Extraction Paths](edi-extraction-paths-file-guide.md) XML-Werte Feldern zu. Die [Preview-Datei](edi-preview-file-guide.md) steuert die lesbare Darstellung. Eine Schritt-für-Schritt-Vorführung bietet der [EDI-Videoleitfaden](edi-videos.md).

## Dokumenttyp und Aktivierung

* Eine organisationsspezifische (benutzerdefinierte) Datei hat für das erkannte Format des elektronischen Dokuments Vorrang vor dem Standard.
* Prüfen Sie, welcher Knoten des transformierten XML den Dokumenttyp (`invoice_type`) liefert; der Pfad hängt vom Format ab. Eine gerenderte Vorschau belegt nicht den gespeicherten Dokumenttyp.
* **Speichern** sichert einen Entwurf; aktivieren Sie ihn nach dem Testen mit dem Häkchen. Speichern ist deaktiviert, solange das XSLT kein wohlgeformtes XML ist.

Zu Gutschriften, die als Rechnungen angezeigt werden (Typcodes 381/261), siehe die [Anleitung zur Fehlerbehebung bei der Klassifizierung](../credit-note-recognized-as-invoice.md).

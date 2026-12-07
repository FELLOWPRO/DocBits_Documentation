# EDI-Extraktionspfade: Dateileitfaden

Die Konfiguration **Extraction Paths** teilt DocBits mit, wo die Dokumentwerte in einem strukturierten EDI-/XML-Dokument zu finden sind. Sie ordnet Dokumentfelder und Tabellenspalten XPath-Ausdrücken zu. Ändern Sie diese Konfiguration nur, wenn Sie die Formate elektronischer Dokumente für Ihre Organisation pflegen.

## Die Extraktionspfade öffnen

1. Gehen Sie zu **Einstellungen → Dokumentenverarbeitung → Dokumenttypen**.
2. Öffnen Sie **E-Doc** beim Dokumenttyp, den Sie konfigurieren möchten. Die Screenshots unten zeigen eine **Bestellung**; die Schritte sind für andere Dokumenttypen dieselben.
3. Klappen Sie das Format **EDI** auf und wählen Sie die Karte **Extraction paths** (Typ JSON).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-de.png" alt="Vorhandenes EDI-Format mit seinen vier konfigurierten Attributen, darunter Extraction Paths (JSON)"><figcaption>EDI hat getrennte Schritte Transformation, Preview und Extraction Paths.</figcaption></figure>

Wenn Sie eine andere EDI-Komponente ändern müssen, verwenden Sie die entsprechende Anleitung zur [Transformation](edi-transformation-file-guide.md) oder zur [Vorschau](edi-preview-file-guide.md).

## Die Zuordnung lesen

Die Kopfzeile der Detailseite zeigt das Format und ein Versions-Dropdown; das Badge **Aktiv** kennzeichnet die aktuell verwendete Version. Die JSON-Zuordnung steht im Editor. **Formatieren** ordnet das JSON zur besseren Lesbarkeit an; es aktiviert keine Version.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-extraction-paths-de.png" alt="Aktives Attribut Extraction Paths: JSON-Konfiguration mit XPath-Ausdrücken für die Extraktion"><figcaption>Die aktive EDI-Zuordnung einer Bestellung.</figcaption></figure>

Das JSON hat zwei Hauptteile:

* `fields` ordnet ein DocBits-Feld wie `invoice_id` dem XPath des Werts im XML zu.
* `tables` kennzeichnet mit `row_path` eine wiederkehrende Zeile und ordnet jede Tabellenspalte mit ihrem `name` und `path` zu.

Die gezeigte Bestellungszuordnung enthält zum Beispiel `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Ihre Tabelle `order_table` verwendet `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, und jeder Spaltenpfad (zum Beispiel `ITEM_NUMBER/text()`) ist relativ zu einer Zeile. Ihre XML-Struktur und die DocBits-Feldnamen können abweichen; kopieren Sie Pfade aus Ihrem eigenen Beispieldokument und nicht aus diesem Beispiel.

## Eine Änderung erstellen und prüfen

**Bearbeiten** (oder der Stift im Versions-Dropdown) erstellt einen **Entwurf**. Nehmen Sie Ihre JSON-Änderungen in diesem Entwurf vor. **Speichern** ist deaktiviert, solange das JSON ungültig ist. Prüfen Sie Feldnamen und Pfade anhand Ihres XML, bevor Sie den Entwurf aktivieren. Das Häkchen des Entwurfs im Dropdown aktiviert diese Version; das Aktivieren einer neuen Version ersetzt die bisher aktive. Verwenden Sie das Papierkorb-Symbol nur, um einen nicht benötigten Entwurf zu löschen.

Wählen Sie ein **Beispieldokument** und klicken Sie auf **Alle Schritte ausführen**. Vergleichen Sie die zurückgegebenen Werte mit dem Quelldokument.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="Testbereich der Extraction Paths mit einem Feld für die Dokument-ID und der Schaltfläche Test (ältere Ansicht, englische Oberfläche)"><figcaption>Testen Sie die ausgewählte Zuordnung mit einem echten EDI-Beispieldokument, bevor Sie einen Entwurf aktivieren (ältere Ansicht).</figcaption></figure>

Ihr eigenes Dokument steht nicht in der Beispielliste? Fügen Sie seine Dokument-ID oder URL in **Beispieldokument** ein; öffnen Sie das hochgeladene Dokument in DocBits, um seine ID zu kopieren. Hintergrundinformationen zu diesen Dateien finden Sie unter [EDI-Einstellungen](README.md) und im [EDI-Videoleitfaden](edi-videos.md).

## Wirksame Regeln und Aktivierung

Wenn eine elektronische Gutschrift als Rechnung erscheint, folgen Sie der [Anleitung zur Fehlerbehebung bei der Klassifizierung](../credit-note-recognized-as-invoice.md). Sie behandelt die wirksame benutzerdefinierte bzw. Standardquelle, Typcodes, Extraction Paths und sicheres Aktivieren.

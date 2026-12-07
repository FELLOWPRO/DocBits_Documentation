# FatturaPA: Attribut in Rechnungspositionen anzeigen

FatturaPA ist das italienische Format für elektronische Rechnungen (die unterstützten Formate finden Sie in der [Italien-Anleitung](supported-electronic-documents/italy.md)). Diese Seite erklärt, wo Sie ein Positionsattribut, wie eine Bestellnummer, prüfen, bevor Sie dessen Mapping oder die Rechnungsvorschau ändern. Verwenden Sie sie, wenn ein Wert aus dem XML in der Rechnungstabelle des Validierungsbildschirms fehlt oder wenn er zwar extrahiert wird, aber in der Rechnungsvorschau nicht erscheint. **Fügen Sie keine zweite `PURCHASE_ORDER`-Spalte hinzu, ohne zuvor das aktive Mapping zu prüfen:** das Standard-Mapping enthält bereits eine.

## Die drei FatturaPA-Dateien finden

Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Dokumenttypen → Invoice → E-Doc** und klappen Sie dann **FATTURAPA** auf. Die aktuelle Liste enthält drei verschiedene Dateien:

* **TRANSFORMATION (XSLT)** liest die FatturaPA-XML-Quelldatei und erzeugt die normalisierten Rechnungsdaten.
* **PREVIEW (XSLT)** erstellt aus diesen Daten die visuelle HTML/PDF-artige Rechnungsvorschau.
* **EXTRACTION PATHS (JSON)** bildet die normalisierten Werte auf DocBits-Felder und Tabellenspalten ab.

<figure><img src="../../../../../.gitbook/assets/dbdc-625-fatturapa-list-de-20261010.png" alt="E-Doc-Einstellungen mit FATTURAPA und Transformation, Preview und Extraction Paths"><figcaption><p>Die FATTURAPA-Dateiliste in den E-Doc-Einstellungen.</p></figcaption></figure>

## Den extrahierten Positionswert prüfen

Öffnen Sie **EXTRACTION PATHS (JSON)**. Suchen Sie in der aktiven Version das `tables`-Array und dessen `columns`. Die Standardversion enthält bereits `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Prüfen Sie den Wert in einer echten Testrechnung, bevor Sie ihn ändern. Benötigen Sie ein weiteres Attribut, ermitteln Sie dessen Wert in den normalisierten Daten und fügen Sie dann in einer Entwurfsversion einen eigenen Spaltennamen und den zugehörigen Pfad hinzu.

<figure><img src="../../../../../.gitbook/assets/dbdc-625-fatturapa-json-de-20261010.png" alt="FATTURAPA Extraction Paths JSON mit aktiver Version und einer vorhandenen PURCHASE_ORDER-Tabellenspalte"><figcaption><p>Das aktive JSON-Extraktionsmapping enthält bereits eine Bestellnummer-Spalte.</p></figcaption></figure>

## Transformation oder Vorschau nur bei Bedarf ändern

Wenn der normalisierte Wert fehlt, prüfen Sie **TRANSFORMATION (XSLT)** und den XML-Quellpfad, der ihn liefern soll. Eine Änderung hier wirkt sich auf die Daten aus, die nachfolgende Mapping- und Preview-Schritte verwenden. Wird der Wert korrekt extrahiert, in der visuellen Rechnung aber nicht angezeigt, prüfen Sie **PREVIEW (XSLT)** und die betreffende Tabellenzeile in dieser Vorlage. Die beiden XSLT-Dateien haben unterschiedliche Zwecke.

<figure><img src="../../../../../.gitbook/assets/dbdc-625-fatturapa-transformation-de-20261010.png" alt="FATTURAPA aktive Transformation XSLT erzeugt normalisierte INVOICE-Daten"><figcaption><p>Die Transformation liest die XML-Quelldatei und erzeugt die normalisierten Rechnungsfelder.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-625-fatturapa-preview-de-20261010.png" alt="FATTURAPA aktive Preview XSLT mit HTML-Ausgabe und Rechnungstabellen-Stilen"><figcaption><p>Die Preview steuert die visuelle Rechnungsausgabe.</p></figcaption></figure>

Verwenden Sie den Stift auf einer Versionskarte, um eine Änderung vorzubereiten. Prüfen Sie den Entwurf und verwenden Sie **Preview** mit einer repräsentativen FatturaPA-Rechnung, bevor Sie ihn aktivieren. Das Aktivieren eines Entwurfs ändert die Ausgabe für alle künftigen FatturaPA-Rechnungen Ihrer Organisation, testen Sie daher zuerst.

Gehen Sie nicht von einem festen Ursprungsland für alle elektronischen Dokumente aus. Prüfen Sie Land, Währung und Zahlenformat der Rechnung anhand des Quelldokuments und der Konfiguration Ihrer Organisation.

# XRechnung-Konfiguration

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits-Anleitung für E-Rechnungen: XRechnung und ZUGFeRD (Factur-X) verarbeiten, Daten validieren und Workflows automatisieren
{% endembed %}

XRechnung wird wie die anderen elektronischen Dokumentformate konfiguriert. Ändern Sie diese Dateien nur, wenn Sie die elektronischen Dokumentformate Ihrer Organisation pflegen; dafür benötigen Sie Administratorrechte.

## Wo Sie die Konfiguration finden

**Einstellungen → Dokumentenverarbeitung → Dokumenttypen**, öffnen Sie **E-Doc** beim Dokumenttyp (in der Regel Rechnung) und klappen Sie das XRechnung-Format auf. Das Format listet seine Konfigurationsdateien mit Status (Default oder Custom), Typ, Version und Datum der letzten Änderung auf. Die Dateien öffnen, bearbeiten und testen Sie genauso wie bei EDI; siehe die [EDI-Einstellungen](../edi/README.md).

## Die drei Dateien

| Datei | Typ | Was sie tut |
| :--- | :--- | :--- |
| Transformation | XSLT | Wandelt das XML der eingehenden XRechnung in das strukturierte XML um, mit dem DocBits arbeitet. Sie liest Werte mit Ausdrücken wie `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Siehe die [Anleitung zur Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | XPath-Ausdrücke, die Werte dieses XML den DocBits-Feldern und Tabellenspalten zuordnen, zum Beispiel `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Um ein Feld hinzuzufügen, ergänzen Sie dafür einen Pfad. Siehe die [Anleitung zu Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Steuert die lesbare Darstellung des Dokuments. Siehe die [Anleitung zur Preview](../edi/edi-preview-file-guide.md) und die [Standard-Vorschau](standard-preview.md). |

Ein Wert muss zuerst von der Transformation geliefert werden, bevor ein Extraction Path ihn übernehmen kann: Um einen zusätzlichen Wert wie eine Kundenreferenz zu extrahieren, ergänzen Sie ihn in der Transformation und danach seinen Pfad in den Extraction Paths.

## Ändern und testen

Aktive Versionen lassen sich nicht direkt bearbeiten. Legen Sie mit dem Stiftsymbol einen Entwurf an, ändern Sie ihn, testen Sie ihn mit **Sample document** und **Run all steps** anhand einer hochgeladenen XRechnung und aktivieren Sie ihn dann mit dem Häkchen. Das Aktivieren einer Version ersetzt die bisher aktive; frühere Versionen bleiben in der Versionsliste erhalten.

## Dokumenttyp und Gutschriften

Eine organisationsspezifische Datei (Custom) hat Vorrang vor der Default-Datei für das erkannte Format. Prüfen Sie, welcher Knoten des transformierten XML den Dokumenttyp (`invoice_type`) liefert. Zu Gutschriften (Codes 381/261), die als Rechnungen angezeigt werden, siehe [Elektronische Gutschrift wird als Rechnung erkannt](../credit-note-recognized-as-invoice.md). Die Feldzuordnung steht auf der Seite [CII-Feldzuordnung](xrechnung-3-0.md).

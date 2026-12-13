# Tabellenextraktion für Kostenelemente

Kostenelemente sind Gebühren oder andere Beträge, die als eigene Zeilen in einer Rechnungstabelle erscheinen, zum Beispiel Fracht oder eine Verpackungsgebühr, und die Sie anders verbuchen möchten als gewöhnliche Artikel. Ist diese Funktion aktiviert und enthält das Dokument extrahierte Zeilen, kann DocBits diese Zeilen anhand der für die Organisation konfigurierten Kostenelemente klassifizieren. Ein Prüfer kann die Klassifizierung einer Zeile in der Dokumenttabelle korrigieren.

## Einstellung aktivieren

1. **Settings → Document Processing → Classification and Extraction** öffnen (Seitenleistengruppe **Document Processing**).
2. Auf **General** bleiben und **Extraction** aufklappen.
3. **Table extraction for costing element** unterhalb der für die Tabellenextraktion angeforderten Felder suchen. Ein Administrator kann diesen Schalter für die Organisation einschalten.

<figure><img src="../../../../.gitbook/assets/costing-table-extraction-setting-en.png" alt="The Extraction section of the Classification and Extraction settings with the switches Table Extraction, AI Table extraction, Use Table Extraction Vision, Use Structured Extraction, Table extraction for costing element, Auto extract tax code, Save extraction rules, Extract hidden fields and the AI model selector"><figcaption><p><em>Abbildung · Englisch</em> — Der Schalter <strong>Table extraction for costing element</strong> befindet sich zwischen <strong>Use Structured Extraction (AI)</strong> und <strong>Auto extract tax code</strong>.</p></figcaption></figure>

{% hint style="info" %}
Der Schalter allein erzeugt keine Kostenelemente oder Rechnungszeilen. Zuerst die Elemente konfigurieren und die benötigten Daten importieren. Die verknüpfte [Anleitung zur Einrichtung von Kostenelementen](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) erläutert das M3-Beispiel. Die übrigen Extraktionseinstellungen sind unter [Classification and Extraction](README.md) beschrieben.
{% endhint %}

## Zeile prüfen oder korrigieren

Ein Dokument öffnen, dessen Rechnungstabelle extrahierte Zeilen enthält, und das Kostenelement-Symbol neben der betreffenden Zeile prüfen. Das Symbol auswählen, um die verfügbaren Klassifizierungen zu öffnen. Das korrekte konfigurierte Kostenelement wählen oder **Uncategorize** wählen, wenn die Zeile ein gewöhnlicher Artikel ist. Anschließend die resultierende Zeile und die Summen prüfen, bevor das Dokument gespeichert wird.

Fehlt das Symbol oder eine Klassifizierung, zunächst prüfen, ob das Dokument extrahierte Zeilen enthält, die Funktion aktiviert ist und ein Kostenelement für die Organisation konfiguriert wurde.

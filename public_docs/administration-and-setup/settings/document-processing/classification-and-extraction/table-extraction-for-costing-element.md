# Tabellenextraktion für Kostenelemente

Kostenelemente sind Gebühren oder andere Beträge, die als eigene Zeilen in einer Rechnungstabelle erscheinen, zum Beispiel Fracht oder eine Verpackungsgebühr, und die Sie anders verbuchen möchten als gewöhnliche Artikel. Ist diese Funktion aktiviert und enthält das Dokument extrahierte Zeilen, kann DocBits diese Zeilen anhand der für die Organisation konfigurierten Kostenelemente klassifizieren. Ein Prüfer kann die Klassifizierung einer Zeile in der Dokumenttabelle korrigieren.

## Einstellung aktivieren

1. Öffnen Sie als Administrator **Klassifizierung Und Extraktion** in den Einstellungen. Falls der Menüpunkt fehlt, rufen Sie in Ihrer DocBits-Umgebung `/settings/classify-extract` auf.
2. Klappen Sie auf dem Reiter **Allgemein** den Bereich **Extraktion** auf.
3. Aktivieren Sie unterhalb der angeforderten Felder **Tabellenextraktion für Kalkulationselement**.

<figure><img src="../../../../.gitbook/assets/doc-type-charge-0101-de.png" alt="Schalter „Tabellenextraktion für Kalkulationselement“ über „Steuercode automatisch extrahieren“" width="800"><figcaption><p>Der obere Schalter aktiviert die Erkennung von Kostenelementen. Im Beispiel ist er ausgeschaltet.</p></figcaption></figure>

{% hint style="info" %}
Der Schalter allein erzeugt keine Kostenelemente oder Rechnungszeilen. Zuerst die Elemente konfigurieren und die benötigten Daten importieren. Die verknüpfte [Anleitung zur Einrichtung von Kostenelementen](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/table-extraction-for-costing-element.md) erläutert das M3-Beispiel. Die übrigen Extraktionseinstellungen sind unter [Klassifizierung Und Extraktion](README.md) beschrieben.
{% endhint %}

## Zeile prüfen oder korrigieren

Ein Dokument öffnen, dessen Rechnungstabelle extrahierte Zeilen enthält, und das Kostenelement-Symbol neben der betreffenden Zeile prüfen. Das Symbol auswählen, um die verfügbaren Klassifizierungen zu öffnen. Das korrekte konfigurierte Kostenelement wählen oder **Uncategorize** wählen, wenn die Zeile ein gewöhnlicher Artikel ist. Anschließend die resultierende Zeile und die Summen prüfen, bevor das Dokument gespeichert wird.

Fehlt das Symbol oder eine Klassifizierung, zunächst prüfen, ob das Dokument extrahierte Zeilen enthält, die Funktion aktiviert ist und ein Kostenelement für die Organisation konfiguriert wurde.

# Positionen im Export

Was mit der Positionstabelle geschieht, wenn ein Dokument freigegeben und exportiert wird, hängt von der Exportmethode ab. Diese Seite erklärt, welche Spalten DocBits verlassen, welche Pflicht sind und warum ein Export weniger Zeilen zeigen kann als der Validierungsbildschirm.

## Zwei Arten von Export

| Exportmethode | Was für die Tabelle gesendet wird |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | Die Tabelle so, wie sie im Validierungsbildschirm steht: jede nicht versteckte [Tabellenspalte](../../global-settings/document-types/table-columns/README.md) jeder Zeile, mit Wert, formatiertem Wert und Konfidenz. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (Infor ERP / SAP BODs) | Nicht die Rohtabelle. DocBits bildet daraus **Wareneingangszeilen** (receipt lines) und **Kostenzeilen** (cost lines) (siehe unten) und bildet sie mit dem unter [Exportieren nach INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md) konfigurierten Mapping auf die BOD-Felder ab. |

Die Exportmethoden in der Tabelle sind die technischen Bezeichner der Exporttypen, die Sie unter [Export](.) konfigurieren. JSON-/XML-Methoden (Webhook, SFTP) senden die Tabelle unverändert. Die Infor-Methoden senden, was DocBits daraus für das ERP ableitet.

## Wareneingangszeilen und Kostenzeilen (Infor-Exporte)

Eine ERP-Rechnungszeile ist entweder eine **Wareneingangszeile** (sie gleicht einen Bestelleingang aus) oder eine **Kostenzeile** (sie bucht einen Betrag auf ein Sachkonto mit Dimensionen). DocBits entscheidet pro Rechnungsposition:

* **Wareneingangszeilen** entstehen aus dem **Bestellabgleich (PO-Matching)**. Jede Rechnungsposition, die einer Bestellposition zugeordnet wurde (Dashboard → PO Match, oder automatisch mit *PO auto match*), wird zu einer Wareneingangszeile mit Bestellnummer, Bestellposition, Wareneingangszeile sowie der zugeordneten Menge und dem Betrag. Eine Rechnung ohne Bestellabgleich hat **keine Wareneingangszeilen**; die Exportvorschau zeigt dann `receipt_lines: []`, was korrekt ist und kein Fehler.
* **Kostenzeilen** entstehen aus dem **Buchungssatz**, den der Kontierungsschritt (oder Auto Accounting) erzeugt: Sachkonto, Dimensionen, Betrag, Menge pro Zeile. Eine Rechnung ohne Buchungssatz hat keine Kostenzeilen.
* **Steuerzeilen** werden aus den Steuerbeträgen im Kopf gebildet, nicht aus der Tabelle.

Für Infor-Exporte ist die Positionstabelle also die *Eingabe* für Bestellabgleich und Kontierung; was das ERP erhält, ist das Ergebnis dieser beiden Schritte. Eine Position, die weder einer Bestellung zugeordnet noch kontiert ist, erreicht das ERP nicht.

{% hint style="warning" %}
Damit der Bestellabgleich funktioniert, muss die Tabelle die Standardspalten **Artikelnummer, Einzelpreis, Menge und Gesamtbetrag** haben. Ist eine davon versteckt, zeigt der Validierungsbildschirm *Line Item Table is missing Mandatory column for PO* (In der Positionstabelle fehlt eine obligatorische Spalte für die Bestellung), und es können keine Wareneingangszeilen gebildet werden.
{% endhint %}

## Pflichtspalten und der Freigabedialog

Bevor ein Dokument freigegeben werden kann, prüft DocBits die Tabelle:

1. Jede Spalte mit **Erforderlich** (**Einstellungen → Dokumenttypen → Tabellenspalten**) muss in jeder Zeile einen Wert haben.
2. Jede Zeile muss die **Positionssummenprüfung** bestehen: `Summe = Menge × Einzelpreis + Zuschläge − Rabatt` innerhalb der erlaubten Toleranz. Die mitgelieferten Validierungsregeln erlauben 0,02; die eingebaute Prüfung, die bei ausgeschalteten Validierungsregeln läuft, erlaubt standardmäßig 0,05. Fehlgeschlagene Zeilen werden markiert; die Meldung nennt den erwarteten und den tatsächlichen Wert.
3. Die **Summe der Positionssummen** wird mit dem Nettobetrag im Kopf verglichen. Eine Abweichung löst eine Warnung aus. Sie hält das Dokument zurück, bis Sie **Zur Kenntnis genommen** wählen.

Der Freigabedialog listet auf, was noch fehlt. Mit **Tabellenvalidierung überspringen** (Dokumenttypen → Weitere Einstellungen) kann ein Administrator die Tabelle eines Dokumenttyps als gültig behandeln lassen; Positionssummen und erforderliche Spalten blockieren das Dokument dann nicht mehr, ihre Meldungen können aber weiterhin in den Zeilen erscheinen. Die Kopfprüfungen bleiben.

Details zu den Meldungen: [Tabellenauszug Fehlerbehebung](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#meldungen-an-der-tabelle).

## Leere Tabelle

* **JSON- / XML-Exporte** lassen eine Tabelle ohne Zeilen weg. Hat das Dokument keine andere Tabelle, enthält das Standard-JSON `tables: []`. Das empfangende System muss mit einer fehlenden Tabelle umgehen können.
* **Infor-Exporte** ohne Wareneingangszeilen und ohne Kostenzeilen senden nur den Kopf und die Steuerzeilen. Die meisten ERP-Systeme lehnen eine Rechnung ohne Zeilen ab: Konfigurieren Sie Auto Accounting oder eine Standard-Kostenzeile für solche Dokumenttypen, oder leiten Sie sie an einen anderen Export weiter.
* Ein Dokumenttyp **ohne Tabelle** (keine Tabelle konfiguriert) sendet nie Positionsdaten; das ist bei Dokumenttypen wie Auftragsbestätigungen, die auf Kopfebene abgeglichen werden, so vorgesehen.

## Vor der Freigabe prüfen

Meldet das ERP fehlende Zeilen, prüfen Sie zuerst die beiden Eingaben: Wurde die Rechnungszeile einer Bestellzeile zugeordnet, oder gibt es für sie einen Buchungssatz? Der Support oder Ihr DocBits-Partner kann außerdem die Exportvorschau des Dokuments lesen.

Für Partner mit API- oder MCP-Zugang: Das MCP-Tool `get_export_preview(doc_id)` liefert eine Zusammenfassung. Sie ist nicht die Datei, die an das ERP gesendet wird.

| Teil der Vorschau | Inhalt |
| --- | --- |
| `fields` | Die Kopffelder mit Wert und formatiertem Wert |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Werden nur aus Rechnungszeilen gefüllt, die einer Bestellung zugeordnet wurden. Ohne Bestellabgleich sind alle drei leer. |
| `invoice_data` → `header_charges` | Zuschläge auf Kopfebene, die sich aus dem Bestellabgleich ergeben |
| `invoice_data` → `cost_lines` | Der Schlüssel ist vorhanden, für die Rechnung aber immer leer. DocBits bildet die Kostenzeilen erst beim Export aus dem Buchungssatz. |
| `debit_note_data`, `credit_note_data` | Dieselbe Struktur für Belastungsanzeigen und Gutschriften. Hier können `cost_lines` gefüllt sein, mit Abweichungen aus dem Bestellabgleich. |

Leere `cost_lines` in der Vorschau beweisen daher nicht, dass der Buchungssatz fehlt, und leere `tax_lines` nicht, dass der Export keine Steuerzeilen enthält. Einen Eintrag `tables` hat die Vorschau nicht. Lesen Sie die Tabelle für JSON- oder XML-Exporte mit `get_extracted_tables(doc_id)`.

## Weitere Seiten

* [Export](README.md): Exportkonfigurationen und -methoden
* [Tabellenspalten](../../global-settings/document-types/table-columns/README.md)
* [Exportieren nach INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): BOD-Feldzuordnungen für Wareneingangs-, Kosten- und Steuerzeilen

# Analysezertifikate im COA-Dashboard

Sie möchten ein bestimmtes Analysezertifikat (Certificate of Analysis, COA) prüfen? Das COA-Dashboard listet die für Sie sichtbaren Zertifikate Ihrer Organisation auf. Über die Dokument-ID gelangen Sie vom Listeneintrag direkt zur Prüfung.

## Zugriff klären

Ihre Organisation muss die Einstellung `COA_DASHBOARD` aktiviert haben. Wenn der Eintrag fehlt oder statt der Liste eine Meldung erscheint, bitten Sie die Administration, die Freischaltung und Ihre Zugriffsrechte zu prüfen. Bei weiteren Fragen hilft der [technische Support](technical-support-in-docbits/README.md).

<figure><img src="../../.gitbook/assets/diagnostic-coa-de-20261231.png" alt="Meldung „Aktion nicht erlaubt“ beim Aufruf des COA-Dashboards"><figcaption><p>Bei gesperrtem Zugriff erscheint diese Meldung. Über „Dashboard“ gelangen Sie zur allgemeinen Übersicht zurück.</p></figcaption></figure>

## Ein Zertifikat finden

1. Geben Sie die Dokument-ID in die Suche ein. Die Liste reagiert bereits beim Tippen und springt bei einer neuen Suche auf die erste Seite.
2. Öffnen Sie das Schieberegler-Symbol neben dem Suchfeld, um die Treffer nach Status einzugrenzen. Entfernen Sie die Einschränkungen im Filtermenü oder wählen Sie den Gesamtzähler über der Liste, um wieder alle Zertifikate zu sehen.
3. Das Aktualisierungssymbol neben den Spalteneinstellungen lädt die Liste mit den aktiven Filtern neu. Unter der Tabelle wechseln Sie die Seite und wählen 10, 20, 25 oder 50 Dokumente pro Seite.

## Die Spalten lesen

Die folgende Tabelle erläutert einen **fiktiven Datensatz**. Die Feldnamen dienen zur Zuordnung der Spalten.

| Feld | Bedeutung | Beispiel |
| --- | --- | --- |
| `Document_id` | Eindeutige Kennung des Zertifikats | COA-001 |
| `Status` | Bearbeitungsstand als farbige Markierung | In Prüfung |
| `Filename` | Name der hochgeladenen Datei | Probe-001.pdf |
| `Created_on` | Datum und Uhrzeit der Erstellung | 12.10.2026 um 09:30 Uhr |
| `Sub_org_name` | Zugehörige Unterorganisation | Labor Nord |

Sortieren Sie mit den Pfeilen im Spaltenkopf. Ziehen Sie die Spalten an die gewünschte Position. DocBits speichert die Anordnung für Ihr Benutzerkonto. Über das Spaltensymbol neben der Suche können Sie [Spalten ein- und ausblenden](dashboard/change-document-columns.md).

## Dokument prüfen

Wählen Sie die passende Zeile. Im [Validierungsbildschirm](validation-screen/README.md) unter `/certificate-of-analysis/:id` können Sie die ausgelesenen Werte prüfen, den Feldern Barcodes zuordnen und das Dokument speichern oder exportieren.

Weitere Hinweise finden Sie in der [Dashboard-Übersicht](dashboard/README.md) und unter [Dokumente filtern](dashboard/filtering-documents.md).

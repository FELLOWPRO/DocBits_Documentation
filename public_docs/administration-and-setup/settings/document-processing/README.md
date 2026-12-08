# Dokumentenverarbeitung

Die **Dokumentenverarbeitung** steuert, wie DocBits Dokumente liest, klassifiziert, mit weiteren Daten anreichert, validiert und exportiert und wie lange es sie aufbewahrt. Sie finden die Einstellungen unter **Einstellungen** in der Gruppe **Dokumentenverarbeitung**.

Die meisten Bereiche ändern das Verhalten für **jedes neue Dokument** der Organisation. Prüfen Sie eine Änderung zuerst mit einem Testdokument und ändern Sie jeweils nur einen Bereich, damit Sie erkennen, welche Änderung welche Wirkung hatte.

| Bereich | Wofür er dient | Wann Sie ihn ändern |
| --- | --- | --- |
| [Dokumenttypen](../global-settings/document-types/README.md) | Felder, Tabellen und Optionen je Dokumenttyp. | Wenn ein Dokumenttyp andere Felder oder ein anderes Verhalten braucht. |
| [Importieren](import/README.md) | Automatischer Import per FTP/SFTP und E-Mail. | Wenn Dokumente automatisch eintreffen sollen. |
| [OCR-Einstellungen](ocr-settings.md) | Wie Text aus Dokumenten gelesen wird. | Wenn Text fehlt oder falsch gelesen wird. |
| [Klassifizierung und Extraktion](classification-and-extraction/README.md) | Wie der Dokumenttyp erkannt und Werte extrahiert werden. | Wenn Dokumente dem falschen Typ zugeordnet werden oder Werte fehlen. |
| [Stammdaten-Lookup](master-data-lookup.md) | Vergleicht extrahierte Werte mit Ihren Stammdaten. | Wenn Werte ergänzt oder mit Referenzdaten geprüft werden sollen. |
| [Wertelisten](list-of-values.md) | Listen zulässiger Werte für Felder. | Wenn ein Feld nur definierte Werte akzeptieren soll. |
| [Regelverwaltung](rule-manager/README.md) | Regeln zur Auflösung von Abweichungen zwischen Rechnungs- und Bestelldaten. | Wenn der Bestellabgleich oder der Export eigene Auflösungsregeln braucht. |
| [Entscheidungsbäume](decision-trees/README.md) | Regelbasiertes Routing und regelbasierte Entscheidungen. | Wenn Dokumente nach Bedingungen weitergeleitet oder bepreist werden sollen. |
| [E-Documents](e-documents/README.md) | Validierung elektronischer Rechnungen (zum Beispiel XRechnung, ZUGFeRD). | Wenn eingehende elektronische Rechnungen gegen Standards geprüft werden sollen. |
| [Fälligkeitsberechnung](due-date-calculation.md) | Wie Fälligkeits- und Skontodaten aus Zahlungsbedingungen abgeleitet werden. | Wenn Fälligkeiten von Ihren Zahlungsbedingungen abweichen. |
| [Export](export/README.md) | Wohin und wie verarbeitete Dokumente exportiert werden. | Wenn Dokumente DocBits auf anderem Weg verlassen sollen. |
| [Modul](module/README.md) | Schalter für optionale Module, zum Beispiel Bestellung und Finanzen. | Wenn ein Modul aktiviert oder deaktiviert werden soll. |
| [Dokumentenablauf](documents-expiry.md) | Wie lange Dokumente aufbewahrt werden, bevor sie gelöscht werden. | Wenn sich Aufbewahrungsregeln ändern. |

## Wo Sie bei einem Problem beginnen

| Was Sie prüfen möchten | Anleitung |
| --- | --- |
| Text fehlt oder wird falsch gelesen | [Allgemeine OCR-Einstellungen](ocr-settings.md#allgemeine-ocr-einstellungen) |
| Ein Wert soll mit Referenzdaten verglichen werden | [Stammdaten-Lookup](master-data-lookup.md) oder [Wertelisten](list-of-values.md) |
| Eine Fälligkeit ist unerwartet | [Fälligkeitsberechnung](due-date-calculation.md) |
| Ein Dokument soll DocBits verlassen | [Export](export/README.md) |
| Eine Regel soll ein Dokument weiterleiten oder ändern | [Entscheidungsbäume](decision-trees/README.md) |

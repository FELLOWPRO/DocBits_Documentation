# Fehlercodes im Prüfbericht

Suchen Sie im [Prüfbericht](validation-report.md) nach dem Code. Steht dort eine XML-Zeile, springen Sie mit **Im XML anzeigen** zur betreffenden Stelle. Klären Sie Lesefehler zuerst, denn sie können weitere Prüfungen verhindern.

## Datei und eingebettetes XML

| Code | Was Sie tun können |
| --- | --- |
| `PDF-UNREADABLE` | Prüfen Sie, ob sich die Originaldatei öffnen lässt. Fordern Sie bei einer beschädigten Datei eine neue Kopie an. |
| `PDFA-NOT-A3` | Prüfen Sie die PDF/A-Version und Ihre [Einstellung für ältere PDF-Varianten](validation-questions.md). Bitten Sie den Absender gegebenenfalls um einen neuen PDF/A-3-Export. |
| `FX-AF-MISSING` | DocBits findet die zugehörige Rechnungs-XML nicht. Lassen Sie den Lieferanten die Datei mit eingebettetem XML neu erzeugen. |
| `XML-PARSE` | Lesen Sie Zeile und Spalte in der Meldung. Bei einem fehlerhaften XML-Tag muss der Absender die Datei korrigieren. |
| `XSD-VALIDATION-ERROR` | Das XML ist lesbar, weicht aber vom erwarteten Schema ab. Geben Sie dem Absender den Elementnamen und den XML-Pfad aus dem Bericht. |

## Version, Profil und Umfang der Prüfung

| Code | Was Sie tun können |
| --- | --- |
| `VAL-VERSION-NOT-ALLOWED` | Vergleichen Sie die angegebene XRechnung-Version mit den [akzeptierten Versionen](validation-setup.md). Vereinbaren Sie bei Bedarf eine andere Version mit dem Lieferanten. |
| `VAL-PROFILE-NOT-ALLOWED` | Prüfen Sie das ZUGFeRD- oder Factur-X-Profil im XML. Klären Sie mit der Administration, ob dieses Profil für den Dokumenttyp vorgesehen ist. |
| `VAL-VERSION-NO-BUNDLE` | Für diese Version fehlt das Regelwerk. DocBits konnte weder das XML-Schema noch die Geschäftsregeln prüfen. Das kann bei XRechnung 4.0 Preview vorkommen. |
| `VAL-FORMAT-UNSUPPORTED` | Für die Formatkennung fehlt ein passendes Regelwerk. Dieser Befund allein stoppt die Verarbeitung nicht. Lassen Sie das Format prüfen. |
| `VAL-RULES-NOT-CHECKED` | DocBits konnte keine Geschäftsregeln anwenden. Geben Sie Format, Profil und Prüfzeitpunkt an die Administration weiter. |

## Lieferant, Käufer und Beträge

| Code | Was Sie tun können |
| --- | --- |
| `BR-CO-26` | Bitten Sie den Lieferanten um mindestens eine Verkäuferkennung im XML (BT-29, BT-30 oder BT-31). |
| `BR-DE-15` | Bei der XRechnung fehlt die Käuferreferenz (BT-10). Teilen Sie dem Lieferanten die vereinbarte Referenz mit. |
| `VAL-BUYER-REFERENCE-MISSING` | Ihre Organisation verlangt die Käuferreferenz auch für dieses Format. Prüfen Sie die Vorgabe im Assistenten. |
| `VAL-AMOUNT-SUM-MISMATCH` | Vergleichen Sie den gemeldeten Betrag mit der berechneten Summe und der [Rundungstoleranz](validation-questions.md). |

## Bankverbindung und Steuerkategorie

| Code | Was Sie tun können |
| --- | --- |
| `VAL-IBAN-CHECKSUM` | Die Prüfsumme stimmt nicht. Lassen Sie den Lieferanten die IBAN prüfen und die Rechnung korrigieren. |
| `VAL-IBAN-COUNTRY-NOT-ALLOWED` | Vergleichen Sie das Länderpräfix der IBAN mit der Ländereinstellung Ihrer Organisation. |
| `VAL-BIC-MISSING` | Ihre Organisation verlangt bei Überweisungen einen BIC. Prüfen Sie Zahlungsart und Bankangaben. |
| `VAL-BIC-INVALID` | Der BIC hat ein ungültiges Format. Bitten Sie den Lieferanten, ihn zu überprüfen. |
| `VAL-VAT-REVERSE-CHARGE-NOT-ACCEPTED` | Die Steuerkategorie `AE` fällt unter Reverse Charge. Klären Sie intern, ob Sie diesen Fall annehmen. |
| `VAL-VAT-INTRA-COMMUNITY-NOT-ACCEPTED` | Die Steuerkategorie `K` steht für eine innergemeinschaftliche Lieferung. Prüfen Sie die Annahmeregel im Assistenten. |

## Nach der Klärung

Hat der Lieferant die Rechnung korrigiert, verarbeiten Sie die neue Datei als eigenes Dokument. Haben Sie eine Einstellung geändert, starten Sie die Verarbeitung der ursprünglichen Rechnung erneut. Vergleichen Sie den Prüfzeitpunkt und das verwendete Regelwerk im neuen Bericht. [Weitere Schritte und Ablehnung](validation-next-step-and-reject.md)

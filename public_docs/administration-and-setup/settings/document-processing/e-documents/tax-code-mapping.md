# E-Rechnungs-Steuerkategorien ERP-Steuercodes zuordnen

E-Rechnungen können eine Umsatzsteuerkategorie wie **S** statt des Steuercodes des ERP enthalten. Das **eDoc Steuercode-Mapping** definiert die vorgesehene Umsetzung. Es ist von der Bearbeitung von Steuerbeträgen und von den E-Rechnungs-Prüfregeln getrennt.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-page-20261207-de.png" alt="Die Seite Steuercode-Mapping mit der Schaltfläche Mapping hinzufügen und einer leeren Tabelle"><figcaption><p>Steuercode-Mapping mit leerer Tabelle. Einträge fügen Sie mit „Mapping hinzufügen“ hinzu.</p></figcaption></figure>

## Voraussetzungen

Sie benötigen Administratorrechte; die Seite steht anderen Benutzern nicht zur Verfügung. Änderungen gelten nur für die aktuelle Organisation. Halten Sie Steuerland, Umsatzsteuerkategorie und Steuersatz der betroffenen Rechnungen bereit sowie den mit Ihrer ERP-Verwaltung abgestimmten ERP-Steuercode.

## Zuordnung hinzufügen

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → E-Dokumente → Steuercode-Mapping**. Die Tabelle listet vorhandene Einträge mit den Spalten **Steuerland**, **E-Rechnungs-Steuerkategorie**, **Steuersatz (%)**, **ERP-Steuercode**, **Unter-Organisationen** und **Aktiv**. Eine leere Tabelle zeigt nur die Kopfzeile.
2. Wählen Sie **Mapping hinzufügen**.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-form-20261207-de.png" alt="Der Dialog Steuercode-Mapping hinzufügen, bevor ein Eintrag gespeichert wurde"><figcaption><p>Das Formular, bevor ein Eintrag gespeichert wurde.</p></figcaption></figure>
3. Geben Sie das **Steuerland** als zweistelligen ISO-Code ein, beispielsweise `DE`. Das Feld ist ein Pflichtfeld.
4. Wählen Sie die **E-Rechnungs-Steuerkategorie** (Standard: **S — Standard rate**). Die Liste ist fest vorgegeben und enthält die zehn Kategorien unten. Sie haben unterschiedliche Bedeutungen; tauschen Sie sie nicht aus, um eine Fehlermeldung zu umgehen.

<figure><img src="../../../../.gitbook/assets/edoc-tax-mapping-category-20261207-de.png" alt="Die Liste der zehn E-Rechnungs-Steuerkategorien im Dialog Steuercode-Mapping hinzufügen"><figcaption><p>Die fest vorgegebene Liste der Umsatzsteuerkategorien.</p></figcaption></figure>
5. Geben Sie optional den **Steuersatz (%)** ein. Leer bedeutet: jeder Steuersatz dieser Kategorie.
6. Geben Sie den **ERP-Steuercode** ein. Leer bedeutet, dass die Rohkategorie ausdrücklich unverändert exportiert werden darf; verwenden Sie dies nur, wenn das Ziel die Kategorie akzeptiert. Solche Einträge erscheinen mit einem orangefarbenen Badge **Ohne Mapping erlaubt**.
7. Wählen Sie optional genau eine der **Unter-Organisationen** (Einfachauswahl). Leer bedeutet: Das Mapping gilt für die gesamte Organisation. Für mehrere Unterorganisationen legen Sie je einen Eintrag an.
8. Wählen Sie **Hinzufügen**. Neue Einträge sind immer aktiv; die Spalte **Aktiv** dient nur der Anzeige (grünes Häkchen).
9. Testen Sie eine repräsentative E-Rechnung mit einem kontrollierten Exportziel und testen Sie auch ein fehlendes Mapping, um den Fehlerfall zu prüfen.

| Code | Bedeutung |
|---|---|
| S | Regulärer Steuersatz (Standard rate) |
| AA | Ermäßigter Steuersatz (Lower rate) |
| Z | Nullsatz (Zero rated) |
| E | Steuerbefreit (Exempt from tax) |
| AE | Umkehrung der Steuerschuldnerschaft (VAT reverse charge) |
| K | Innergemeinschaftlich steuerbefreit (Intra-community exempt) |
| G | Ausfuhr außerhalb der EU (Export outside the EU) |
| O | Außerhalb des Steuerumfangs (Outside scope of tax) |
| L | Kanarische Inseln (IGIC) |
| M | Ceuta/Melilla (IPSI) |

Die Kategoriebezeichnungen werden in jeder Oberflächensprache auf Englisch angezeigt.

Eine deutsche Rechnung mit der Kategorie `S` und dem Satz `19` benötigt beispielsweise den dafür eingerichteten ERP-Code. Entnehmen Sie den tatsächlichen Code Ihrer ERP-Konfiguration; ein Demonstrationscode ist kein Produktivstandard.

## Eingaberegeln

* Das Steuerland muss aus genau zwei Buchstaben bestehen.
* Der ERP-Steuercode darf höchstens 50 Zeichen lang sein und keinen Unterstrich (`_`) enthalten.
* Für dieselbe Kombination aus Land, Kategorie, Steuersatz und Unterorganisation darf nur ein aktiver Eintrag existieren. Andernfalls lehnt DocBits den Eintrag mit der Meldung „An active mapping with this key already exists“ ab.

## Welcher Eintrag verwendet wird

Passen mehrere Einträge zu einer Rechnungszeile, gewinnt der spezifischste: Ein Eintrag für die Unterorganisation hat Vorrang vor einem organisationsweiten Eintrag, und ein Eintrag mit exaktem Steuersatz hat Vorrang vor einem Eintrag nur für die Kategorie. Sind zwei Einträge gleich spezifisch, ist die Zuordnung mehrdeutig und der Export bricht mit einem Fehler ab; vermeiden Sie daher überlappende Einträge.

## Was beim Export geschieht

Vor einem Export ersetzt DocBits die Roh-Umsatzsteuerkategorien (wie `S` oder `Z`) in Steuercode-Feldern und in den Steuerspalten von Tabellen durch den zugeordneten ERP-Steuercode. Hat eine Kategorie keinen Eintrag, bricht der Export mit einem Fehler ab, statt einen ungültigen Steuercode an das ERP zu senden. Ein Eintrag mit leerem ERP-Code lässt die Rohkategorie durch. Änderungen gelten nur für spätere Exporte; frühere Exporte werden nicht verändert.

## Zuordnung ändern oder löschen

Einträge lassen sich nicht bearbeiten. Um einen Eintrag zu ändern, löschen Sie ihn mit dem roten Papierkorbsymbol in der letzten Spalte (Dialog bestätigen) und legen ihn erneut an. Das Löschen ist endgültig und wirkt sich nur auf zukünftige Exporte aus.

## Fehler beheben

Vergleichen Sie bei einem Fehler wegen fehlender Zuordnung Land, Kategorie, Steuersatz und Unterorganisation der Rechnung mit Ihren Einträgen. Prüfen Sie die Antwort der Integration, bevor Sie einen Export mit unklarem Zielergebnis wiederholen.

Siehe [E-Rechnungs-Prüfung](validation-rules/README.md) und [Export](../export/README.md).

# Erweiterte Einstellungen

In einigen Dokumenten können Tabellenstrukturen komplex sein - über mehrere Zeilen reichen, gruppierte Informationen enthalten oder unnötige zusätzliche Zeilen enthalten. Die _Erweiterten Einstellungen_ im Trainingsmodus ermöglichen es Ihnen, die Tabellenauswertung für solche Fälle fein abzustimmen, um Genauigkeit und Konsistenz zu verbessern.

Um auf diese Einstellungen zuzugreifen, aktivieren Sie den **Trainingsmodus** und klicken Sie auf das **Einstellungen**-Zahnrad-Symbol in der oberen Aktionsleiste:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Anzahl der Kopfzeilen

**Verwenden Sie diese Einstellung, um festzulegen, wie viele Zeilen den Tabellenkopf bilden.**

Einige Tabellen haben mehrzeilige Kopfzeilen. Zum Beispiel erstreckt sich der Kopf dieser Tabelle über zwei Zeilen:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Stellen Sie die **Anzahl der Kopfzeilen** entsprechend ein:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### Warum ist das wichtig?

Wenn Sie dies nicht einstellen, könnte DocBits die zweite Zeile als Daten anstelle eines Teils des Kopfes behandeln, was zu Extraktionsfehlern führen könnte:

**Vorher:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Nachher:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Zusätzliche Zeilen in den Papierkorb verschieben

**Verwenden Sie dies, um unerwünschte mehrzeilige Einträge wie Überlaufbeschreibungen zu verwerfen.**

In diesem Beispiel läuft die Beschreibung über mehrere Zeilen, aber nur die erste Zeile ist relevant:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Aktivieren Sie **Zusätzliche Zeilen in den Papierkorb verschieben**, um den Überlauf zu entfernen:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Ergebnis nach Zuordnung:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Mindestanzahl gruppierte Zeilen

**Verwenden Sie dies, wenn Zeilen unter einer Hauptzeile gruppiert werden müssen (z. B. Positionen mit mehreren Unterzeilen).**

Hier sind nur drei von sechs Zeilen relevant. Zwei Schlüsselspalten sind zugeordnet (z. B. Position, Beschreibung), während andere als benutzerdefinierte Felder behandelt werden.

Beginnen Sie mit der Einstellung von **Anzahl der Kopfzeilen** und der **Mindestanzahl gruppierte Zeilen**:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

Aktivieren Sie auch **Zusätzliche Zeilen in den Papierkorb verschieben**, um irrelevante Daten zu bereinigen.

Definieren Sie dann die Gruppierungsschlüsselspalte, z. B. _Position_:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Ergebnis:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Umgekehrte Gruppierung

**Verwenden Sie dies, wenn die Gruppierungszeile** _**nach**_ **den Zeilen erscheint, die sie gruppieren soll.**

Wenn die Zeile, die mit anderen Daten gruppiert werden soll, _über_ dem Gruppierungsschlüssel erscheint, aktivieren Sie diese Option:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Aktivieren Sie **Umgekehrte Gruppierung**, gruppieren Sie nach einer Hauptspalte (z. B. Nettobetrag) und verwenden Sie **Zusätzliche Zeilen in den Papierkorb verschieben**, wenn nötig:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Endresultat:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Zusammenfassung

Verwenden Sie die _Erweiterten Einstellungen_, um DocBits beizubringen, wie komplexere oder inkonsistente Tabellenstrukturen genau behandelt werden sollen. Diese Einstellungen verbessern die Extraktionsgenauigkeit, indem sie berücksichtigen:

* Mehrzeilige Kopfzeilen
* Mehrzeilige Beschreibungen
* Gruppierte Positionen
* Umgekehrte Reihenfolge gruppierte Daten

Durch Aktivieren dieser Optionen während des Trainings stellt DocBits sicher, dass die richtige Struktur für zukünftige Dokumente mit demselben Layout gespeichert wird.

**Passende Anleitungen** · [Positionsfelder und Tabellen trainieren](README.md) · [Dokumententraining](../README.md)

# Erweiterte Einstellungen

Eine Bestellposition hat drei Zeilen, die nächste nur eine. Woran erkennt DocBits, welche Zeilen zusammengehören? Im Trainingsmodus legen Sie fest, wo der Tabellenkopf endet, welche Zeilen eine Position bilden und wie DocBits Text an Spaltengrenzen trennt.

Öffnen Sie die Tabellenextraktion und schalten Sie den **Trainingsmodus** ein. Wenn noch keine Tabelle erkannt wurde, nutzen Sie die automatische Tabellenerkennung. Klicken Sie über der erkannten Tabelle auf das Zahnrad **Einstellungen**. Klappen Sie **Erweiterte Einstellungen** auf, um die Optionen für die Gruppierung zu sehen.

<figure><img src="../../../../.gitbook/assets/training-advanced-gear-20270101-de.png" alt="Trainingsmodus eingeschaltet und Zahnrad mit dem Hinweis „Einstellungen“" width="591"><figcaption></figcaption></figure>

## Anzahl der Kopfzeilen

Zählen Sie die Zeilen mit Spaltennamen und Einheiten. Steht „Preis“ oben und „in EUR“ direkt darunter, gehören beide Zeilen zum Tabellenkopf.

<figure><img src="../../../../.gitbook/assets/training-example-header-two-lines-20270101-de.png" alt="Tabellenkopf mit Spaltennamen in der ersten Zeile und Währungsangaben in der zweiten" width="700"><figcaption><p>Tabellenkopf mit Spaltennamen in der ersten Zeile und Währungsangaben in der zweiten</p></figcaption></figure>

Setzen Sie **Anzahl der Kopfzeilen** in diesem Beispiel auf **2**.

<figure><img src="../../../../.gitbook/assets/training-advanced-header-20270101-de.png" alt="Anzahl der Kopfzeilen auf 2 eingestellt" width="700"><figcaption></figcaption></figure>

### Warum ist das wichtig?

Bei nur einer Kopfzeile kann die zweite Zeile als Position in der Tabelle landen. Vergleichen Sie die erste extrahierte Position mit dem Beleg.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png" alt="Vor der Korrektur erscheint die zweite Kopfzeile als Datenzeile."><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png" alt="Nach der Korrektur beginnt die Tabelle mit der ersten Position."><figcaption></figcaption></figure>

## Zusätzliche Zeilen in den Papierkorb verschieben

Manchmal läuft eine Beschreibung über mehrere Zeilen. Prüfen Sie vor dem Entfernen, ob die Folgezeilen wichtige Angaben wie Artikelnummern enthalten.

<figure><img src="../../../../.gitbook/assets/training-example-overflow-doc-20270101-de.png" alt="Artikel mit mehrzeiligen Beschreibungen im Beleg" width="700"><figcaption><p>Artikel mit mehrzeiligen Beschreibungen im Beleg</p></figcaption></figure>

Wenn nur die erste Zeile benötigt wird, wählen Sie unter **Zusätzliche Zeilen verschieben nach** den **Papierkorb**.

<figure><img src="../../../../.gitbook/assets/training-advanced-trash-20270101-de.png" alt="Papierkorb als Ziel für zusätzliche Zeilen ausgewählt" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png" alt="Extrahierte Tabelle mit einer Zeile pro Position"><figcaption></figcaption></figure>

## Mindestanzahl gruppierte Zeilen

Gehören je zwei Zeilen zu einer Position, bilden sechs Belegzeilen drei Positionen. Tragen Sie für **Minimum gruppierter Zeilen** den Wert **2** ein. Dieser Wert legt fest, ab wie vielen Zeilen DocBits eine Gruppe zusammenfasst.

<figure><img src="../../../../.gitbook/assets/training-advanced-min-20270101-de.png" alt="Minimum der gruppierten Zeilen auf 2 eingestellt" width="700"><figcaption></figcaption></figure>

Sind die zusätzlichen Zeilen nach der Zuordnung überflüssig, wählen Sie auch hier **Papierkorb**.

<figure><img src="../../../../.gitbook/assets/training-advanced-mintrash-20270101-de.png" alt="Zwei Kopfzeilen, mindestens zwei Zeilen je Gruppe und Papierkorb als Ziel" width="700"><figcaption></figcaption></figure>

Öffnen Sie das Menü der Spalte mit dem Gruppenschlüssel, zum Beispiel *Position*, und wählen Sie **Zeilen gruppieren**. Prüfen Sie danach, ob jede Position nur einmal erscheint.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png" alt="Spaltenmenü mit der Funktion zum Gruppieren der Zeilen"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png" alt="Ergebnis der Gruppierung nach Position"><figcaption></figcaption></figure>

## Maximal gruppierte Zeilen

Eine Position besteht normalerweise aus zwei oder drei Zeilen. Setzen Sie **Maximal gruppierte Zeilen** auf **3**. Ein Block mit vier Zeilen bleibt dann ungruppiert und kann einzeln geprüft werden. Lassen Sie das Feld leer, wenn Sie keine Obergrenze benötigen.

<figure><img src="../../../../.gitbook/assets/training-advanced-max-20270101-de.png" alt="Untergrenze 2 und Obergrenze 3 für die Zeilen einer Gruppe" width="700"><figcaption></figcaption></figure>

## Eindeutige Gruppenspalten

Taucht derselbe Gruppenschlüssel mehrfach auf, aktivieren Sie **Eindeutige Gruppenspalten**. DocBits zeigt den Wert nur beim ersten Vorkommen an. Bei weiteren Gruppen mit diesem Schlüssel bleibt die Schlüsselzelle leer. Die übrigen Spalten behalten ihre Werte.

<figure><img src="../../../../.gitbook/assets/training-advanced-unique-20270101-de.png" alt="Eindeutige Gruppenspalten aktiviert" width="700"><figcaption></figcaption></figure>

## Umgekehrte Gruppierung

Steht die Positionsnummer unter der Beschreibung, gehören die Zeilen oberhalb des Schlüssels zu dieser Position.

<figure><img src="../../../../.gitbook/assets/training-example-reverse-doc-20270101-de.png" alt="Beschreibung oberhalb der Zeile mit Positionsnummer und Betrag" width="700"><figcaption><p>Beschreibung oberhalb der Zeile mit Positionsnummer und Betrag</p></figcaption></figure>

Aktivieren Sie **Gruppierung umkehren** und gruppieren Sie nach der Spalte mit dem Schlüssel. Kontrollieren Sie besonders die erste und die letzte Position.

<figure><img src="../../../../.gitbook/assets/training-advanced-reverse-20270101-de.png" alt="Gruppierung umkehren aktiviert und Papierkorb für zusätzliche Zeilen ausgewählt" width="700"><figcaption></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png" alt="Die Beschreibungen sind den darunterstehenden Positionen zugeordnet."><figcaption></figcaption></figure>

## Texttrennung

Stehen Beschreibung und Menge zusammen in einer Zelle, prüfen Sie zuerst die Position der Trennlinie zwischen den beiden Spalten. Aktivieren Sie dann **Texttrennung**. DocBits trennt den Text bei der erneuten Extraktion genau an dieser Linie.

<figure><img src="../../../../.gitbook/assets/training-advanced-split-20270101-de.png" alt="Texttrennung als letzte Option in den erweiterten Einstellungen ausgewählt" width="700"><figcaption></figcaption></figure>

Das Kontrollkästchen öffnet eine Rückfrage. Klicken Sie auf **Weiter**, um die Tabelle erneut zu extrahieren. Mit **Abbrechen** kehren Sie zu den Einstellungen zurück. Kontrollieren Sie anschließend die Werte auf beiden Seiten der Trennlinie.

<figure><img src="../../../../.gitbook/assets/training-advanced-confirm-20270101-de.png" alt="Rückfrage vor der erneuten Tabellenextraktion mit Abbrechen und Weiter" width="360"><figcaption></figcaption></figure>

## Zusammenfassung

Vergleichen Sie vor dem Speichern der Regeln die Zahl der Positionen, die erste und letzte Zeile sowie Mengen und Beträge mit dem Original. Prüfen Sie auch eine Position mit mehrzeiliger Beschreibung. Gespeicherte Regeln können für weitere Dokumente desselben Typs mit gleichem Layout gelten.

**Passende Anleitungen** · [Positionsfelder und Tabellen trainieren](README.md) · [Dokumententraining](../README.md)

# Frühere Dokumente einbeziehen

DocBits zeichnet ein Touchless-Ergebnis auf, **während ein Dokument die Verarbeitung durchläuft**. Ein Dokument, das vor der Aktivierung von Touchless Intelligence abgeschlossen wurde, hat noch kein Ergebnis und fehlt daher in jeder Kennzahl des Berichts. Der hier beschriebene Scan berechnet diese Ergebnisse aus dem Dokumentverlauf nachträglich, sodass der Bericht auch die Zeit vor der Aktivierung der Funktion abdeckt.

Sie brauchen das nur einmal. Nach dem Scan erhält jedes neue Dokument sein Ergebnis live.

## Den Scan starten

Ein Administrator startet ihn in den Einstellungen, nicht im Bericht:

1. Öffnen Sie **Einstellungen → Modul → Dashboards & Analytics** (Seitenleistengruppe **Dokumentenverarbeitung**, Karte **Dashboards**).
2. Stellen Sie sicher, dass **Analytics dashboard** eingeschaltet ist. Die Scan-Karte erscheint nur, solange es eingeschaltet ist.
3. Wählen Sie in der Karte **Frühere Dokumente in den Touchless-Report aufnehmen** die Schaltfläche **Frühere Dokumente scannen**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-de.png" alt="Scan für frühere Dokumente mit dem Status Noch nicht ausgeführt"><figcaption><p>Hier wurde noch kein Scan gestartet. Wenn nur der Status angezeigt wird, bitten Sie einen Administrator, den Scan in den Moduleinstellungen zu starten.</p></figcaption></figure>

Der Scan umfasst die **letzten 12 Monate**. Er liest nur den Dokumentverlauf und ergänzt Berichtsdaten. Er verändert weder ein Dokument noch eine Einstellung. Dürfen Sie den Scan nicht starten, antwortet DocBits mit der Meldung **Keine Berechtigung, den Scan zu starten.**

## Was Sie während des Laufs sehen

| Anzeige | Bedeutung |
| --- | --- |
| **Noch nicht ausgeführt** | Der Scan wurde nie gestartet. |
| **Scan läuft…** | Dokumente werden gelesen. Ein Balken und ein Prozentwert zeigen den Fortschritt, und eine Zeile wie **1.200 von 4.000 Dokumenten gescannt** nennt die Zahlen. |
| **Gescannt – Ergebnisse werden berechnet** | Alle Dokumente sind gelesen. Die Zeile **n Dokumente werden noch berechnet** zählt herunter, während die Berichtskennzahlen abgeleitet werden. |
| **Abgeschlossen** | Fertig. Die Zeile **n frühere Dokumente sind Teil des Reports** nennt, wie viele hinzugekommen sind. |
| **Abgebrochen – bereits gescannte Dokumente bleiben erhalten** | Sie haben **Scan abbrechen** gewählt. Nichts, was bereits gescannt wurde, geht verloren. |
| **Reagiert nicht mehr – Neustart möglich** | Der Scan ist stehen geblieben, zum Beispiel weil ein Dienst neu gestartet wurde. Wählen Sie **Scan fortsetzen**. |
| **Fehlgeschlagen** | Der Scan konnte nicht abgeschlossen werden. Wählen Sie **Scan fortsetzen**, um es erneut zu versuchen. |

**Scan abbrechen** steht zur Verfügung, solange der Scan läuft. **Scan fortsetzen** erscheint nach einem Abbruch, einem Fehler oder einem Stillstand, solange noch Dokumente fehlen, und setzt dort fort, wo der Scan geendet hat. Hat jedes Dokument der 12 Monate sein Ergebnis, gibt es nichts mehr zu starten.

Erscheint die Zeile **n Dokumente konnten nicht gescannt werden**, konnte DocBits das Ergebnis dieser Dokumente nicht nachträglich berechnen. Sie werden gesondert gezählt und halten den Scan nicht auf. Ist die Zahl groß, wenden Sie sich mit der Zahl an den DocBits-Support.

## Wie ein Ergebnis nachträglich berechnet wird

DocBits spielt den aufgezeichneten Verlauf jedes Dokuments durch **dieselben Regeln**, die ein Live-Dokument beurteilen. Ein nachträglich berechnetes und ein Live-Dokument werden daher nach einem einheitlichen Regelwerk den Ergebnissen (Pure Touchless, Nur Freigabe, Manueller Eingriff, Prozessausnahmen) zugeordnet. DocBits speichert ein nachträglich berechnetes Ergebnis mit einer Kennzeichnung, damit es sich von einer Live-Beobachtung unterscheiden lässt.

### Was der Verlauf nicht zeigen kann

* **Eine Korrektur, die den Status nie verändert hat.** Hat eine Person ein Feld oder eine Tabelle korrigiert und sich der Dokumentstatus nicht geändert, enthält der Verlauf keine Spur davon. Ein solches Dokument kann touchless wirken, obwohl es das nicht war.
* **Dokumente ohne brauchbaren Verlauf.** Hier verwendet DocBits den Benutzer, der das Dokument zuletzt gespeichert hat. Eine falsche Annahme kann ein Dokument nur als bearbeitet zählen, nie als touchless.

Behandeln Sie die Zahlen des nachträglich berechneten Zeitraums als **gute Schätzung, nicht als exakte Zählung**. Zahlen aus der Zeit nach dem Scan sind exakt, weil sie live aufgezeichnet werden. Wenn Sie einen Zeitraum vor und nach der Aktivierung der Funktion vergleichen, weisen Sie darauf hin, dass der frühere Teil nachträglich berechnet ist.

## Den Bericht danach lesen

Wählen Sie nach **Abgeschlossen** im Bericht **90D**. Die früheren Dokumente sind in den Kennzahlen und im Trend enthalten. Ein Dokument, das lange zurückliegend abgeschlossen wurde und als **Prozessausnahmen** mit dem Grund **In der Pipeline stecken geblieben** zählt, wird im Abschnitt **In der Pipeline stecken geblieben** der Seite [Dashboard bedienen](touchless-dashboard.md) erklärt.

## Weiterführende Seiten

* [Touchless Intelligence](.)
* [Dashboard bedienen](touchless-dashboard.md)
* [Kennzahlen und Berechnung](touchless-metrics.md)

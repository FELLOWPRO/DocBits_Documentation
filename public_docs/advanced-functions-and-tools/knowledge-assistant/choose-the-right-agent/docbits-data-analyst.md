# DocBits Datenanalyst · Mit Tabellen rechnen

Der Einkauf braucht einen Betrag für die betroffenen Bestellungen. Die Zeilen für P8 und stornierte Aufträge würden die Summe verfälschen.

## So bereiten Sie die Übung vor

[Übungspaket herunterladen (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/P7-V57-de.zip)

Das ZIP enthält sechs fiktive PDFs und eine CSV-Datei. Entpacken Sie es. Für den ersten Versuch genügt K57.pdf. Für den Vergleich aller fünf Agenten benötigen Sie eine eigene Übungswissensbasis.

**Dateien** · B57.csv · B57.pdf

1. Öffnen Sie in Company Brain die Wissensbasen. Erstellen Sie eine dokumentenbasierte Wissensbasis und nennen Sie sie P7 Demo · V57. Verwenden Sie einen Testbereich mit eingeschränktem Zugriff.
2. Öffnen Sie vor dem Hochladen die erweiterten Einstellungen. Aktivieren Sie die RAG-Suche für Textstellen und für die Wiki-Übung zusätzlich die automatische Erstellung von Wiki-Seiten. Für Beziehungen folgen Sie zuerst der Anleitung zum Wissensgraphen.

Speichern Sie die Wissensbasis. Fügen Sie die sieben entpackten Dateien als Dokumente hinzu und starten Sie die Verarbeitung. Prüfen Sie die Dateiliste. Die Textsuche kann bereits funktionieren, während das Wiki und der Graph noch aufgebaut werden.

## Im Chat ausprobieren

1. Öffnen Sie einen neuen Chat. Klicken Sie unter dem Eingabefeld auf den aktuellen Agenten und wählen Sie den Namen aus der Tabelle. Tippen Sie @V57 und wählen Sie die Wissensbasis in der Trefferliste. Ein einzelner Dateitreffer begrenzt die Frage auf diese Datei.
2. Prüfen Sie vor dem Senden den Namen über dem Eingabefeld. Entfernen Sie fremde Quellen mit dem Kreuz. Beschränken Sie den Zugriff zusätzlich über die Berechtigungen.
3. Wählen Sie die Wissensbasis mit B57.csv. Lesen Sie die Rechenregel in B57.pdf. Dort steht auch die Währung. Aus der CSV-Datei allein lässt sich nicht erkennen, ob die Beträge in Euro angegeben sind. Fragen Sie nach Produkt, Status, Menge und Einzelpreis. Lassen Sie sich die verwendeten Zeilen nennen und vergleichen Sie die Summe mit der Originaltabelle.

Wenn Sie nur einzelne Dateien sehen, prüfen Sie, ob Sie in der richtigen Organisation sind und Leserechte für die Wissensbasis besitzen. Wählen Sie unter den Treffern die Sammlung mit dem Ordnersymbol.

```text
Wie hoch ist der bestätigte Nettowert für P7 je Werk und insgesamt? Multipliziere Menge mit Einzelpreis und schließe Stornos aus. Antworte auf Deutsch in höchstens drei kurzen Sätzen mit Quellen.
```

<figure><img src="../../../.gitbook/assets/cb-select-de-in4.png" alt="Ausgangsfrage · DocBits Datenanalyst"><figcaption><p>Ausgangsfrage · DocBits Datenanalyst</p></figcaption></figure>

## Antwort aus dem Test

Die Aufnahme zeigt einen Test mit den deutschen Originalen der Übungsdateien. Im Download finden Sie die Fassung in Ihrer Sprache. Dateikennungen und Zahlen bleiben gleich. Wortlaut und Fundstellen können sich unterscheiden.

<figure><img src="../../../.gitbook/assets/cb-select-de-out4.png" alt="DocBits Datenanalyst · B57.csv · B57.pdf"><figcaption><p>DocBits Datenanalyst · B57.csv · B57.pdf</p></figcaption></figure>

Öffnen Sie die angeführte Quelle und vergleichen Sie die Antwort mit der Kontrolllösung. Fehlt ein Quellenlink, öffnen Sie die Datei direkt in der Wissensbasis. Eine Antwort allein zeigt noch nicht, welches Werkzeug der Agent tatsächlich genutzt hat.

### Kontrolllösung

Für P7 ergeben B01 und B02 im Werk Nord zusammen 1900 EUR. B03 im Werk Süd ergibt 1200 EUR. Der bestätigte Nettowert ist 3100 EUR. B04 ist storniert und B05 gehört zu P8. Der Betrag ist ein Bestellwert, keine Prognose für Mehrkosten.

Nur bestätigte Bestellungen für P7 zählen zum betroffenen Nettowert. Die Spalte Menge enthält Stückzahlen. Der Einzelpreis ist in EUR angegeben. Stornierte Zeilen zählen nicht mit.

| Bestellung | Werk | Produkt | Status | Menge | Einzelpreis (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Nord | P7 | Bestätigt | 10 | 120 |
| B02 | Nord | P7 | Bestätigt | 5 | 140 |
| B03 | Süd | P7 | Bestätigt | 8 | 150 |
| B04 | Nord | P7 | Storniert | 3 | 120 |
| B05 | West | P8 | Bestätigt | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Wenn etwas fehlt

Wenn die Tabelle nicht gefunden wird, prüfen Sie den Import der CSV- oder Excel-Datei und die Spaltennamen. B57.pdf allein enthält keine Beträge. Bei einer Abweichung kontrollieren Sie Status, Produkt und Zahlenformat.

## Zehn Fragen zum Kopieren

Die erste Frage entspricht dem Test. Die weiteren neun Fragen sind Übungen für Ihre eigene Wissensbasis. Die Quellenhinweise in den Aufnahmen beziehen sich auf die Beispieldaten.

1. Wie hoch ist der bestätigte Nettowert für P7 je Werk und insgesamt? Multipliziere Menge mit Einzelpreis und schließe Stornos aus.
2. Wie viele bestätigte Bestellungen für P7 enthält die Tabelle?
3. Wie viele Stück P7 sind je Werk bestätigt?
4. Wie hoch ist der Wert der stornierten Bestellung?
5. Welche Zeilen hast du für den bestätigten Wert von P7 verwendet?
6. Wie hoch ist der bestätigte Nettowert von P8?
7. Wie groß ist die Differenz zwischen den bestätigten Werten von P7 und P8?
8. Welcher Anteil des bestätigten P7-Werts entfällt auf Werk Süd?
9. Was wäre das Ergebnis für P7, wenn man das Storno fälschlich einbezieht?
10. Stimmen die Summen der Werke mit dem Gesamtwert aller bestätigten Bestellungen überein?

## Wann Sie wechseln sollten

Wenn Sie wissen wollen, ob die Bestellung vom Nachtrag erfasst wird, wechseln Sie zum Vertragsvergleich. Für den Zusammenhang zwischen Bestellung und Linie brauchen Sie zusätzlich einen Verwendungsnachweis.

[Standard](standard.md) · [Gründlich](thorough.md) · [Wiki-Fragen](wiki-questioner.md) · [Wissensgraph-Experte](knowledge-graph-expert.md)

## Im Team weiterarbeiten

Für wiederkehrende Prüfungen können Sie einen eigenen Agenten mit den benötigten Lesezugriffen einrichten. Testen Sie den Auftrag zuerst im Chat. Beschränken Sie eine spätere Automatisierung auf einen internen Entwurf und prüfen Sie den Verlauf vor jedem regelmäßigen Einsatz.

### Anweisung für den eigenen Agenten

```text
Berechne für jede neue Bestellliste die bestätigten Nettowerte je Produkt und Werk. Gib Filter, verwendete Zeilen und eine Kontrollsumme aus. Lege unvollständige Zeilen zur Prüfung vor.
```

[Zusammenarbeit mehrerer Agenten](../multi-agent.md) · [Eigene Agenten einrichten](../agents.md) · [Automatisierungen](../automations.md) · [Wissensbasis und Suche](../knowledge-bases-and-search.md)

[Zurück zur Auswahl](../choose-the-right-agent.md)

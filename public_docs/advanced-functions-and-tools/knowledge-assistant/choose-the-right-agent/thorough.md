# Gründlich · Mehrere Belege vergleichen

Der Vertrag läuft bis Dezember, das Schreiben nennt September. Prüfen Sie in mehreren Schritten, welche Regel für welches Produkt gilt.

## So bereiten Sie die Übung vor

[Übungspaket herunterladen (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/P7-V57-de.zip)

Das ZIP enthält sechs fiktive PDFs und eine CSV-Datei. Entpacken Sie es. Für den ersten Versuch genügt K57.pdf. Für den Vergleich aller fünf Agenten benötigen Sie eine eigene Übungswissensbasis.

**Dateien** · V57.pdf · N57.pdf · K57.pdf

1. Öffnen Sie in Company Brain die Wissensbasen. Erstellen Sie eine dokumentenbasierte Wissensbasis und nennen Sie sie P7 Demo · V57. Verwenden Sie einen Testbereich mit eingeschränktem Zugriff.
2. Öffnen Sie vor dem Hochladen die erweiterten Einstellungen. Aktivieren Sie die RAG-Suche für Textstellen und für die Wiki-Übung zusätzlich die automatische Erstellung von Wiki-Seiten. Für Beziehungen folgen Sie zuerst der Anleitung zum Wissensgraphen.

Speichern Sie die Wissensbasis. Fügen Sie die sieben entpackten Dateien als Dokumente hinzu und starten Sie die Verarbeitung. Prüfen Sie die Dateiliste. Die Textsuche kann bereits funktionieren, während das Wiki und der Graph noch aufgebaut werden.

## Im Chat ausprobieren

1. Öffnen Sie einen neuen Chat. Klicken Sie unter dem Eingabefeld auf den aktuellen Agenten und wählen Sie den Namen aus der Tabelle. Tippen Sie @V57 und wählen Sie die Wissensbasis in der Trefferliste. Ein einzelner Dateitreffer begrenzt die Frage auf diese Datei.
2. Prüfen Sie vor dem Senden den Namen über dem Eingabefeld. Entfernen Sie fremde Quellen mit dem Kreuz. Beschränken Sie den Zugriff zusätzlich über die Berechtigungen.
3. Nutzen Sie die gesamte Übungswissensbasis oder hängen Sie V57, N57 und K57 zusammen an. Verlangen Sie einen Befund pro Produkt. Öffnen Sie die Werkzeugaufrufe und vergleichen Sie die genannten Textstellen.

Wenn Sie nur einzelne Dateien sehen, prüfen Sie, ob Sie in der richtigen Organisation sind und Leserechte für die Wissensbasis besitzen. Wählen Sie unter den Treffern die Sammlung mit dem Ordnersymbol.

```text
Vergleiche V57, N57 und K57. Wann endet die Belieferung mit P7 und P8? Belege beide Daten. Antworte auf Deutsch in höchstens drei kurzen Sätzen mit Quellen.
```

<figure><img src="../../../.gitbook/assets/cb-select-de-in2.png" alt="Ausgangsfrage · Gründlich"><figcaption><p>Ausgangsfrage · Gründlich</p></figcaption></figure>

## Antwort aus dem Test

Die Aufnahme zeigt einen Test mit den deutschen Originalen der Übungsdateien. Im Download finden Sie die Fassung in Ihrer Sprache. Dateikennungen und Zahlen bleiben gleich. Wortlaut und Fundstellen können sich unterscheiden.

<figure><img src="../../../.gitbook/assets/cb-select-de-out2.png" alt="Gründlich · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Gründlich · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Öffnen Sie die angeführte Quelle und vergleichen Sie die Antwort mit der Kontrolllösung. Fehlt ein Quellenlink, öffnen Sie die Datei direkt in der Wissensbasis. Eine Antwort allein zeigt noch nicht, welches Werkzeug der Agent tatsächlich genutzt hat.

### Kontrolllösung

V57 nennt den 31.12.2027. N57 zieht das Ende nur für P7 auf den 30.09.2027 vor. K57 bestätigt diesen Termin. P8 bleibt beim 31.12.2027. Der Einkauf braucht für P7 früher Ersatz.

### Wenn etwas fehlt

Entfernen Sie N57 aus der Testkopie. K57 nennt das Lieferende, erklärt aber die Änderung gegenüber V57 nicht. Eine gute Antwort benennt diese Lücke.

## Zehn Fragen zum Kopieren

Die erste Frage entspricht dem Test. Die weiteren neun Fragen sind Übungen für Ihre eigene Wissensbasis. Die Quellenhinweise in den Aufnahmen beziehen sich auf die Beispieldaten.

1. Vergleiche V57, N57 und K57. Wann endet die Belieferung mit P7 und P8? Belege beide Daten.
2. Welche Angabe aus V57 wird für P7 durch N57 ersetzt?
3. Widersprechen sich K57 und N57 beim Lieferende?
4. Welche Schlussfolgerung über P8 lässt K57 allein zu?
5. Welche Angaben belegen den Eingang und das Lieferende?
6. Welches Dokument müsste ich öffnen, um die Laufzeit für P8 zu prüfen?
7. Hat der Nachtrag die Preise verändert? Belege deine Aussage.
8. Ist ein Ersatzlieferant benannt und für P7 freigegeben?
9. Was lässt sich ohne den Nachtrag über die Abweichung vom Vertrag sagen?
10. Erstelle eine Übergabeliste mit Originalregel, Änderung, Nachweis und offener Frage.

## Wann Sie wechseln sollten

Für eine einzelne Fundstelle genügt der erste Agent. Wenn Sie den Wert betroffener Aufträge benötigen, verwenden Sie den Tabellenagenten.

[Standard](standard.md) · [Wiki-Fragen](wiki-questioner.md) · [DocBits Datenanalyst](docbits-data-analyst.md) · [Wissensgraph-Experte](knowledge-graph-expert.md)

## Im Team weiterarbeiten

Für wiederkehrende Prüfungen können Sie einen eigenen Agenten mit den benötigten Lesezugriffen einrichten. Testen Sie den Auftrag zuerst im Chat. Beschränken Sie eine spätere Automatisierung auf einen internen Entwurf und prüfen Sie den Verlauf vor jedem regelmäßigen Einsatz.

### Anweisung für den eigenen Agenten

```text
Vergleiche bei jeder neuen Vertragsfassung Produkt, Datum, Ausnahme und Quellen. Trenne Regel und Abweichung. Bereite eine Liste offener Fragen für den Einkauf vor.
```

[Zusammenarbeit mehrerer Agenten](../multi-agent.md) · [Eigene Agenten einrichten](../agents.md) · [Automatisierungen](../automations.md) · [Wissensbasis und Suche](../knowledge-bases-and-search.md)

[Zurück zur Auswahl](../choose-the-right-agent.md)

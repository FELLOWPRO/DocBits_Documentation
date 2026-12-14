# Wissensgraph-Experte · Abhängigkeiten verfolgen

Ein Lieferant kann mehrere Produkte liefern. Für die Einsatzplanung zählt, welche Linien genau das gekündigte Produkt verwenden.

## So bereiten Sie die Übung vor

[Übungspaket herunterladen (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/P7-V57-de.zip)

Das ZIP enthält sechs fiktive PDFs und eine CSV-Datei. Entpacken Sie es. Für den ersten Versuch genügt K57.pdf. Für den Vergleich aller fünf Agenten benötigen Sie eine eigene Übungswissensbasis.

**Dateien** · R57.pdf

1. Öffnen Sie in Company Brain die Wissensbasen. Erstellen Sie eine dokumentenbasierte Wissensbasis und nennen Sie sie P7 Demo · V57. Verwenden Sie einen Testbereich mit eingeschränktem Zugriff.
2. Öffnen Sie vor dem Hochladen die erweiterten Einstellungen. Aktivieren Sie die RAG-Suche für Textstellen und für die Wiki-Übung zusätzlich die automatische Erstellung von Wiki-Seiten. Für Beziehungen folgen Sie zuerst der Anleitung zum Wissensgraphen.

## Den Wissensgraphen einschalten

Der Eintrag fehlt im Chat? Prüfen Sie zuerst die Organisation und danach die einzelne Wissensbasis. Sie benötigen die passenden Verwaltungsrechte. Wenn Sie den Organisationsbereich nicht sehen, wenden Sie sich an Ihre Administration.

### 1. Organisation freischalten

Öffnen Sie in Company Brain die Einstellungen und wechseln Sie zu Organisation. Suchen Sie unter Funktionen den Wissensgraphen. Prüfen Sie, ob Sie sich in der gewünschten Organisation befinden. Der Schalter gilt für die gesamte Organisation.

<figure><img src="../../../.gitbook/assets/cb-select-de-setting.png" alt="Organisation freischalten"><figcaption><p>Organisation freischalten</p></figcaption></figure>

Aktivieren Sie den Schalter und warten Sie auf die Bestätigung. Der Hinweis am Schalter nennt eine Wartezeit von bis zu 30 Sekunden. Öffnen Sie Company Brain danach neu und prüfen Sie die Agentenauswahl. Fehlt der Eintrag trotz aktivem Schalter? Öffnen Sie **Wissensbasen**, warten Sie, bis die Liste geladen ist, und klicken Sie dort auf **Neuer Chat**. Prüfen Sie die Auswahl unter dem Eingabefeld erneut.

### 2. Extraktion in der Wissensbasis aktivieren

Öffnen Sie die Einstellungen der Übungswissensbasis. Klappen Sie Erweitert auf, wählen Sie Wissensgraph und aktivieren Sie die Extraktion von Entitäten und Beziehungen. Entitäten sind hier Lieferant, Pumpe, Werk und Linie.

<figure><img src="../../../.gitbook/assets/cb-select-de-graph.png" alt="Extraktion in der Wissensbasis aktivieren"><figcaption><p>Extraktion in der Wissensbasis aktivieren</p></figcaption></figure>

### 3. Beziehungstypen auswählen

Geben Sie die drei Beziehungstypen unten einzeln ein. Klicken Sie nach jedem Begriff auf den Vorschlag. Prüfen Sie, dass drei getrennte Einträge mit einem kleinen Kreuz stehen bleiben. Eingegebener Text allein kann beim Verlassen des Feldes verschwinden.

`liefert` · `nutzt` · `betreibt`

Die drei Begriffe unten beschreiben Beziehungen im Beispiel. Verwenden Sie für Ihre eigenen Dateien die dort üblichen Bezeichnungen. Die automatische Suche nach neuen Beziehungstypen ist für diese Übung nicht erforderlich.

<figure><img src="../../../.gitbook/assets/cb-select-de-tags.png" alt="Beziehungstypen auswählen"><figcaption><p>Beziehungstypen auswählen</p></figcaption></figure>

### 4. Beispieltext testen

Kopieren Sie den folgenden Absatz aus R57 in das Feld für den Beispieltext. Starten Sie die Extraktion. Prüfen Sie die Beziehungsliste von links nach rechts. Falls nur eine allgemeine Fehlermeldung erscheint, kontrollieren Sie zuerst die ausgewählten Beziehungstypen.

```text
Demo Nord liefert P7. Werk Nord nutzt P7 in Linie L1. Werk Süd nutzt P7 in Linie L2. Werk West nutzt ausschließlich P8 in Linie L3. Die Umstellung betrifft die Linien, die P7 einsetzen. Es gibt keine Angaben zu Unterlieferanten.
```

<figure><img src="../../../.gitbook/assets/cb-select-de-rels.png" alt="Beispieltext testen"><figcaption><p>Beispieltext testen</p></figcaption></figure>

Beim Test waren vier Beziehungen sichtbar. Eine davon verbindet Demo Nord mit P7. Die Linien standen im Text. Prüfen Sie, ob der Graph auch die Verbindung vom Werk zur Linie enthält. Falls eine Verbindung fehlt, vergleichen Sie den Beispieltext und die ausgewählten Beziehungstypen.

Speichern Sie die Einstellungen und fügen Sie die Dateien hinzu. Prüfen Sie bei schon vorhandenen Dokumenten, ob Beziehungen erzeugt wurden. Testen Sie bei Bedarf eine erneute Verarbeitung in einer separaten Übungskopie.

Im Wiki zeigt die Graphansicht Verweise zwischen Seiten. Für die fachliche Frage brauchen Sie die aus den Dokumenten extrahierten Beziehungen. Fragen Sie nach den Quellen, wenn eine Verbindung nur in der Zusammenfassung steht.

Speichern Sie die Wissensbasis. Fügen Sie die sieben entpackten Dateien als Dokumente hinzu und starten Sie die Verarbeitung. Prüfen Sie die Dateiliste. Die Textsuche kann bereits funktionieren, während das Wiki und der Graph noch aufgebaut werden.

## Im Chat ausprobieren

1. Öffnen Sie einen neuen Chat. Klicken Sie unter dem Eingabefeld auf den aktuellen Agenten und wählen Sie den Namen aus der Tabelle. Tippen Sie @V57 und wählen Sie die Wissensbasis in der Trefferliste. Ein einzelner Dateitreffer begrenzt die Frage auf diese Datei.
2. Prüfen Sie vor dem Senden den Namen über dem Eingabefeld. Entfernen Sie fremde Quellen mit dem Kreuz. Beschränken Sie den Zugriff zusätzlich über die Berechtigungen.
3. Richten Sie die Extraktion wie unten beschrieben ein. Fragen Sie nach dem Weg vom Lieferanten über das Produkt zum Werk und zur Linie. Öffnen Sie R57 und prüfen Sie jede Verbindung einzeln.

Wenn Sie nur einzelne Dateien sehen, prüfen Sie, ob Sie in der richtigen Organisation sind und Leserechte für die Wissensbasis besitzen. Wählen Sie unter den Treffern die Sammlung mit dem Ordnersymbol.

```text
Welche Werke und Linien sind über P7 mit Demo Nord verbunden? Zeige die Beziehungen mit Quellen. Antworte auf Deutsch in höchstens drei kurzen Sätzen mit Quellen.
```

<figure><img src="../../../.gitbook/assets/cb-select-de-in5.png" alt="Ausgangsfrage · Wissensgraph-Experte"><figcaption><p>Ausgangsfrage · Wissensgraph-Experte</p></figcaption></figure>

## Antwort aus dem Test

Die Aufnahme zeigt einen Test mit den deutschen Originalen der Übungsdateien. Im Download finden Sie die Fassung in Ihrer Sprache. Dateikennungen und Zahlen bleiben gleich. Wortlaut und Fundstellen können sich unterscheiden.

<figure><img src="../../../.gitbook/assets/cb-select-de-out5.png" alt="Wissensgraph-Experte · R57.pdf"><figcaption><p>Wissensgraph-Experte · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-de-proof.png" alt="Werkzeugaufrufe prüfen"><figcaption><p>Werkzeugaufrufe prüfen</p></figcaption></figure>

Öffnen Sie die angeführte Quelle und vergleichen Sie die Antwort mit der Kontrolllösung. Fehlt ein Quellenlink, öffnen Sie die Datei direkt in der Wissensbasis. Eine Antwort allein zeigt noch nicht, welches Werkzeug der Agent tatsächlich genutzt hat.

### Kontrolllösung

Demo Nord liefert P7. Werk Nord nutzt P7 in L1 und Werk Süd in L2. Werk West nutzt P8 in L3. Allein der gemeinsame Lieferant macht L3 noch nicht zu einer betroffenen Linie.

### Wenn etwas fehlt

Ohne R57 fehlen die Angaben zu den Linien. Eine Textsuche kann eine Antwort liefern, obwohl im Graphen eine Kante fehlt. Prüfen Sie Werkzeugaufrufe und Beziehungsliste, bevor Sie eine Verbindung als extrahiert ansehen.

## Zehn Fragen zum Kopieren

Die erste Frage entspricht dem Test. Die weiteren neun Fragen sind Übungen für Ihre eigene Wissensbasis. Die Quellenhinweise in den Aufnahmen beziehen sich auf die Beispieldaten.

1. Welche Werke und Linien sind über P7 mit Demo Nord verbunden? Zeige die Beziehungen mit Quellen.
2. Welche Produkte liefert Demo Nord laut den Quellen?
3. Welche Linie im Werk Nord setzt P7 ein?
4. Welche Pumpe wird in L2 eingesetzt?
5. Warum gehört L3 nicht zur Umstellung von P7?
6. Welche Werke hängen von demselben Pumpentyp ab?
7. Welche Nachweise sind mit P7 verbunden?
8. Welche Verbindung besteht zwischen Demo Nord und Werk West?
9. Für welche Verbindungen fehlt ein Beleg über Unterlieferanten?
10. Welche Linien müsste der Einkauf bei einem Ausfall von P7 ansprechen?

## Wann Sie wechseln sollten

Für die Berechnung des Auftragswerts verwenden Sie den Tabellenagenten. Für Regeln oder Zuständigkeiten öffnen Sie das Wiki.

[Standard](standard.md) · [Gründlich](thorough.md) · [Wiki-Fragen](wiki-questioner.md) · [DocBits Datenanalyst](docbits-data-analyst.md)

## Im Team weiterarbeiten

Für wiederkehrende Prüfungen können Sie einen eigenen Agenten mit den benötigten Lesezugriffen einrichten. Testen Sie den Auftrag zuerst im Chat. Beschränken Sie eine spätere Automatisierung auf einen internen Entwurf und prüfen Sie den Verlauf vor jedem regelmäßigen Einsatz.

### Anweisung für den eigenen Agenten

```text
Ermittle für jede Lieferantenmeldung die betroffenen Produkte, Werke und Linien. Gib für jede Verbindung die Quelle an. Kennzeichne indirekte Verbindungen und fehlende Nachweise für die Werkleitung.
```

[Zusammenarbeit mehrerer Agenten](../multi-agent.md) · [Eigene Agenten einrichten](../agents.md) · [Automatisierungen](../automations.md) · [Wissensbasis und Suche](../knowledge-bases-and-search.md)

[Zurück zur Auswahl](../choose-the-right-agent.md)

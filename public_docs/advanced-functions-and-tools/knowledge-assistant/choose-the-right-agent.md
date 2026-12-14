# Den richtigen Agenten wählen

## Welcher Agent passt zu meiner Frage?

Der Lieferant Demo Nord kündigt die Belieferung mit P7. Der Einkauf muss heute drei Dinge klären. Wann endet die Lieferung? Wie viel ist bestellt? Welche Werke brauchen Ersatz? Wählen Sie den Agenten nach der Frage, die Sie gerade beantworten wollen.

Diese fünf Einträge sind integrierte Agenten. Die Auswahl des Sprachmodells ist eine eigene Einstellung. Eigene Agenten können Sie separat für feste Aufgaben und Datenquellen konfigurieren.

<figure><img src="../../.gitbook/assets/cb-select-de-choice.png" alt="Welcher Agent passt zu meiner Frage?"><figcaption><p>Welcher Agent passt zu meiner Frage?</p></figcaption></figure>

| Ihre Frage | Agent im Chat | Was Sie prüfen |
| --- | --- | --- |
| Ein Datum finden | [Standard](choose-the-right-agent/standard.md) | Eingang und Lieferende |
| Mehrere Belege vergleichen | [Gründlich](choose-the-right-agent/thorough.md) | Regel und Ausnahme |
| Einen Ablauf verstehen | [Wiki-Fragen](choose-the-right-agent/wiki-questioner.md) | Zuständigkeiten und Prüfschritte |
| Mit Tabellen rechnen | [DocBits Datenanalyst](choose-the-right-agent/docbits-data-analyst.md) | Betrag und ausgeschlossene Zeilen |
| Abhängigkeiten verfolgen | [Wissensgraph-Experte](choose-the-right-agent/knowledge-graph-expert.md) | Verbindung und Originalbeleg |

<figure><img src="../../.gitbook/assets/cb-select-de-menu.png" alt="Eintrag im Auswahlmenü"><figcaption><p>Eintrag im Auswahlmenü</p></figcaption></figure>

Bei älteren Versionen können die ersten beiden Einträge noch Quick Answer und Smart Reasoning heißen. Welche Agenten Sie sehen, hängt von den aktivierten Funktionen Ihrer Organisation ab.

## So bereiten Sie die Übung vor

[Übungspaket herunterladen (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/P7-V57-de.zip)

Das ZIP enthält sechs fiktive PDFs und eine CSV-Datei. Entpacken Sie es. Für den ersten Versuch genügt K57.pdf. Für den Vergleich aller fünf Agenten benötigen Sie eine eigene Übungswissensbasis.

### Schneller Einstieg mit einer Datei

Für die schnelle Frage können Sie K57.pdf direkt in einen neuen Chat hochladen. Für die Wiki- und Graphübungen reicht ein Anhang allein nicht aus.

### Dateien

1. Öffnen Sie in Company Brain die Wissensbasen. Erstellen Sie eine dokumentenbasierte Wissensbasis und nennen Sie sie P7 Demo · V57. Verwenden Sie einen Testbereich mit eingeschränktem Zugriff.
2. Öffnen Sie vor dem Hochladen die erweiterten Einstellungen. Aktivieren Sie die RAG-Suche für Textstellen und für die Wiki-Übung zusätzlich die automatische Erstellung von Wiki-Seiten. Für Beziehungen folgen Sie zuerst der Anleitung zum Wissensgraphen.
3. Speichern Sie die Wissensbasis. Fügen Sie die sieben entpackten Dateien als Dokumente hinzu und starten Sie die Verarbeitung. Prüfen Sie die Dateiliste. Die Textsuche kann bereits funktionieren, während das Wiki und der Graph noch aufgebaut werden.

[Den Wissensgraphen einschalten](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-de-index.png" alt="Wissensbasis und Suche"><figcaption><p>Wissensbasis und Suche</p></figcaption></figure>

Öffnen Sie einen neuen Chat. Klicken Sie unter dem Eingabefeld auf den aktuellen Agenten und wählen Sie den Namen aus der Tabelle. Tippen Sie @V57 und wählen Sie die Wissensbasis in der Trefferliste. Ein einzelner Dateitreffer begrenzt die Frage auf diese Datei.

Prüfen Sie vor dem Senden den Namen über dem Eingabefeld. Entfernen Sie fremde Quellen mit dem Kreuz. Beschränken Sie den Zugriff zusätzlich über die Berechtigungen.

Wenn Sie nur einzelne Dateien sehen, prüfen Sie, ob Sie in der richtigen Organisation sind und Leserechte für die Wissensbasis besitzen. Wählen Sie unter den Treffern die Sammlung mit dem Ordnersymbol.

## Ein Fall, fünf Blickwinkel

Die Aufnahme zeigt einen Test mit den deutschen Originalen der Übungsdateien. Im Download finden Sie die Fassung in Ihrer Sprache. Dateikennungen und Zahlen bleiben gleich. Wortlaut und Fundstellen können sich unterscheiden.

### 1 · [Standard](choose-the-right-agent/standard.md)

Zu welchem Datum endet laut K57 die Lieferung von P7? Nenne die Quelle.

<figure><img src="../../.gitbook/assets/cb-select-de-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 bestätigt das Lieferende für P7 am 30.09.2027. Der 15.06.2027 ist der Eingang des Schreibens. Über P8 sagt diese Quelle nichts aus.

### 2 · [Gründlich](choose-the-right-agent/thorough.md)

Vergleiche V57, N57 und K57. Wann endet die Belieferung mit P7 und P8? Belege beide Daten.

<figure><img src="../../.gitbook/assets/cb-select-de-out2.png" alt="Gründlich · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Gründlich · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 nennt den 31.12.2027. N57 zieht das Ende nur für P7 auf den 30.09.2027 vor. K57 bestätigt diesen Termin. P8 bleibt beim 31.12.2027. Der Einkauf braucht für P7 früher Ersatz.

### 3 · [Wiki-Fragen](choose-the-right-agent/wiki-questioner.md)

Wie läuft der Lieferantenwechsel für P7 ab? Zeige Zuständigkeiten und verlinke die Wiki-Seiten.

<figure><img src="../../.gitbook/assets/cb-select-de-out3.png" alt="Wiki-Fragen · W57.pdf"><figcaption><p>Wiki-Fragen · W57.pdf</p></figcaption></figure>

Der Einkauf erfasst die Kündigung und ermittelt die Werke. Die Qualitätssicherung prüft Z17 und Z18. Fehlt ein Datum, fragt sie schriftlich nach. Erst nach der Prüfung bestätigt die Werkleitung die Umstellung.

### 4 · [DocBits Datenanalyst](choose-the-right-agent/docbits-data-analyst.md)

Wie hoch ist der bestätigte Nettowert für P7 je Werk und insgesamt? Multipliziere Menge mit Einzelpreis und schließe Stornos aus.

<figure><img src="../../.gitbook/assets/cb-select-de-out4.png" alt="DocBits Datenanalyst · B57.csv · B57.pdf"><figcaption><p>DocBits Datenanalyst · B57.csv · B57.pdf</p></figcaption></figure>

Für P7 ergeben B01 und B02 im Werk Nord zusammen 1900 EUR. B03 im Werk Süd ergibt 1200 EUR. Der bestätigte Nettowert ist 3100 EUR. B04 ist storniert und B05 gehört zu P8. Der Betrag ist ein Bestellwert, keine Prognose für Mehrkosten.

### 5 · [Wissensgraph-Experte](choose-the-right-agent/knowledge-graph-expert.md)

Welche Werke und Linien sind über P7 mit Demo Nord verbunden? Zeige die Beziehungen mit Quellen.

<figure><img src="../../.gitbook/assets/cb-select-de-out5.png" alt="Wissensgraph-Experte · R57.pdf"><figcaption><p>Wissensgraph-Experte · R57.pdf</p></figcaption></figure>

Demo Nord liefert P7. Werk Nord nutzt P7 in L1 und Werk Süd in L2. Werk West nutzt P8 in L3. Allein der gemeinsame Lieferant macht L3 noch nicht zu einer betroffenen Linie.

## Fünf Ergebnisse für die Übergabe

Sammeln Sie die fünf geprüften Ergebnisse in einer Tabelle mit Quelle, Befund, offener Frage und verantwortlicher Person. Der Wechsel im Auswahlmenü übergibt keine Aufgabe automatisch. Prüfen Sie bei einer Delegation die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt die Funktion, übertragen Sie die Ergebnisse von Hand.

```text
Fasse ausschließlich die geprüften Befunde zum Lieferantenwechsel zusammen. Trenne Endtermine, bestätigten Bestellwert, betroffene Linien, fehlende Nachweise und Zuständigkeiten. Nenne pro Aussage die Quelle. Markiere Lücken. Keine Bestellung, Freigabe oder Nachricht auslösen.
```

### Zwei Teilaufgaben im selben Chat testen

Wählen Sie für diese Übung den zweiten Agenten in der Liste. Starten Sie einen neuen Chat. Der Auftrag enthält die bereits geprüften Daten. Damit testen Sie die Delegation. Für die Suche in Originaldokumenten verwenden Sie die einzelnen Übungen.

```text
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese geprüften Übungsdaten. A prüft die Termine aus V57 und N57. B prüft den Umfang aus R57 und B57. V57 endet am 31.12.2027, N57 zieht P7 auf den 30.09.2027 vor. R57 nennt P7 in L1 und L2, P8 in L3. Bestätigter P7-Wert laut B57 sind 3100 EUR. Warte auf beide und fasse die Ergebnisse für den Einkauf in maximal drei Sätzen zusammen. Kein Versand, keine Freigabe. Melde fehlende Delegation ausdrücklich.
```

Öffnen Sie die Werkzeugaufrufe und suchen Sie zwei abgeschlossene Aufgaben. An zwei Absätzen allein erkennen Sie nicht, ob beide Unteragenten gearbeitet haben. Die Rollen A und B gelten für diesen Auftrag. Die fünf Einträge im Menü werden dadurch nicht automatisch zusammen ausgeführt.

<figure><img src="../../.gitbook/assets/cb-select-de-joint.png" alt="Werkzeugaufrufe prüfen"><figcaption><p>Werkzeugaufrufe prüfen</p></figcaption></figure>

[Zusammenarbeit mehrerer Agenten](multi-agent.md) · [Eigene Agenten einrichten](agents.md) · [Automatisierungen](automations.md) · [Wissensbasis und Suche](knowledge-bases-and-search.md)

## Jetzt selbst testen

Wählen Sie für Ihren ersten Versuch einen Fall mit bekanntem Ergebnis. Ersetzen Sie die Übungsdateien anschließend durch freigegebene eigene Unterlagen. Prüfen Sie zuerst einen Fall mit vollständigen Belegen und danach einen Fall mit einer Lücke.

[Zusammenarbeit mehrerer Agenten · 12](multi-agent-use-cases.md)

## Assistenten der Branchenvorlagen

Die **Eigenen Agenten** in der Liste sind die Assistenten Ihrer Branchenvorlagen (siehe [Branchenvorlagen](industry-templates/README.md)). Sie sind auf die Dokumente einer Branche eingerichtet: Jeder hat feste Anweisungen und arbeitet mit den Wissensdatenbanken seiner Vorlage. Alle arbeiten in mehreren Schritten und nutzen Suchen, Dokumente lesen und Dokumente auflisten; einige können Ihnen auch eine Rückfrage stellen. <!-- docbits/templates/*/agents.yaml: 27 Agenten, alle mode smart-reasoning, Werkzeuge search_knowledge, read_document, list_documents, 17 mit ask_user, 2 mit query_knowledge_graph -->

Wählen Sie einen davon, erscheinen seine Wissensdatenbanken als Chips über dem Eingabefeld. Für Fragen zu den Dokumenten Ihrer Branche wählen Sie den passenden Assistenten statt eines integrierten Agenten.

## Die Wissensdatenbanken wählen

Die integrierten Agenten sind so eingerichtet, dass sie alle Wissensdatenbanken durchsuchen, die Sie lesen dürfen. <!-- builtin_agents.yaml: kb_selection_mode "all" bei den fünf Agenten (Zeilen 40, 80, 121, 164, 209) --> Die Chips über dem Eingabefeld zeigen, welche Wissensdatenbanken genutzt werden; mit dem **×** entfernen Sie eine und grenzen die Suche ein. Wenige, passende Wissensdatenbanken liefern genauere Antworten.

## Wiki und Wissensgraph: was Sie erwarten können

Die beiden Spezialagenten helfen nur bei Wissensdatenbanken, die den passenden Index haben. Acht der neun Branchenvorlagen nutzen die normale Dokumentensuche („RAG-Suche“) und haben weder ein Wiki noch einen Wissensgraphen. Die Vorlage **Recht und Verträge** baut in ihrer Wissensdatenbank **Verträge und Nachträge** einen Wissensgraphen auf (siehe [Recht und Verträge](industry-templates/legal-and-contracts.md)). Die Wiki-Option und die Einstellung für den Wissensgraphen werden in den Einstellungen der Wissensdatenbank angeboten, und beide Agenten erscheinen in der Agentenliste. Wiki und Wissensgraph haben wir an eigenen Demo-Wissensdatenbanken getestet, nicht durchgängig an den Branchenvorlagen. <!-- docbitsEmbed.ts 187-243: Wiki nicht ausgeblendet; Graph nur sichtbar, wenn das Backend die Graph-Fähigkeit meldet -->
## Was ist in Ihrer Umgebung freigeschaltet?

Unter Einstellungen, Organisation, Funktionen sehen Sie den Status jeder Funktion. Er gilt für Ihre Organisation und kann von unserer Testumgebung abweichen.

* **An:** Die Organisation erlaubt die Funktion. Selbst angelegte Modelle sind zum Beispiel nur nutzbar, solange **Eigene Modelle** auf **An** steht.
* **Aus:** Die Funktion wird angeboten, ist aber ausgeschaltet. Prüfen Sie die Voraussetzungen; danach kann ein Administrator sie einschalten.
* **Noch nicht verfügbar:** Die Funktion wird in Ihrer Umgebung derzeit nicht angeboten, Sie können sie nicht einschalten.

In unserer Testumgebung (geprüft am 14. Dezember 2026) waren eigene Modelle und MCP-Dienste an. Websuche, externe Datenquellen, Code-Umgebung und Kanäle zeigten Noch nicht verfügbar. Das ist ein Beispiel und keine Zusage: Wir sagen diese Funktionen oder einen bestimmten Kanal oder Anschluss für Ihre Umgebung nicht zu. Maßgeblich ist, was unter Einstellungen, Organisation, Funktionen angezeigt wird. Die Anzeige eines Schalters allein belegt keine nutzbare Verbindung.

[Administration](administration.md) · [Multi-Agenten im Einsatz](multi-agent.md)

Siehe auch: [Aufgaben und wo Sie sie finden](tasks-and-where-to-find-them.md#eine-frage-stellen-und-die-quelle-öffnen) und [Was Company Brain kann und was nicht](what-it-can-and-cannot-do.md).

# Bau · Nachtrag prüfen

**Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?**

**Verantwortlich** · Projektleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Leistungsverzeichnis, Änderungsauftrag, Bautagebuch

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Auftrag und Position

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Änderungen ohne zugeordneten Auftrag

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-flow.png" alt="Ablauf · Bau · Nachtrag prüfen"><figcaption><p>Ablauf · Bau · Nachtrag prüfen</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB08-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB08-01.pdf | Leistungsverzeichnis B1 |
| CB08-02.pdf | Änderungsauftrag B2 |
| CB08-03.pdf | Bautagebuch B3 |
| CB08-04.xlsx | Positionsstamm |
| CB08-05.docx | Bauvertrag |
| CB08-06.csv | Einheitspreisliste |
| CB08-07.pdf | Aufmaßblatt |
| CB08-08.png | Baubesprechung |
| CB08-09.md | Planänderung |
| CB08-10.docx | Übergabe |
| CB08-11.pdf | Ungeprüfte Abrechnung |
| CB08-12.pdf | Klärungsanfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Leistung hat sich gegenüber dem beauftragten Stand geändert? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-files.png" alt="Schnellstart im Chat · Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?"><figcaption><p>Schnellstart im Chat · Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB08 · Bau** · Dateien 01 bis 10

**CB08 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-kb.png" alt="CB08 · Bau"><figcaption><p>CB08 · Bau</p></figcaption></figure>

Wählen Sie vor dem ersten Upload RAG Search und Wiki Search. Aktivieren Sie die automatische Seitenerstellung, sofern verfügbar. Übernehmen Sie die folgenden Einstellungen. Speichern Sie beide Sammlungen und laden Sie die Dateien getrennt hoch. Warten Sie, bis die Verarbeitung abgeschlossen ist.

## 5. Suche und Aufteilung

| Suche und Aufteilung | Prüfregel |
| --- | --- |
| Knowledge Base Type, RAG Search und Wiki Search | Verwenden Sie Dokumente als Quelle. RAG sucht Textstellen für Ihre Frage. Das Wiki fasst Themen auf verlinkten Seiten zusammen. Prüfen Sie im Original, welche Aussage gilt. |
| Extraction Granularity und Document kind | Beginnen Sie mit Standard für die gemischten Unterlagen. Testen Sie eine umfassendere Wiki-Extraktion, wenn Varianten fehlen. Prüfen Sie bei Tabellen die Spalten und bei Scans den erkannten Text. |
| Chunking Strategy | Starten Sie mit der automatischen Aufteilung. Prüfen Sie in der Vorschau, ob Kennung und Bedingung zusammenstehen. Fehlt der Zusammenhang, testen Sie eine Aufteilung nach Überschriften und mehr Überlappung. |
| AI Question Generation | Starten Sie ohne diese Option. Testen Sie sie bei abweichenden Suchbegriffen mit denselben Fragen. Sie verlängert die Verarbeitung. |
| Automatic Tagging | Legen Sie die benötigten Tags zuerst an. Die Automatik wählt aus bestehenden Tags und benötigt einen weiteren Modellaufruf. Prüfen Sie die Auswahl an einem Entwurf. |
| Auto-generate knowledge base description | Lassen Sie die Option für den Test aus. Mit der eigenen Beschreibung grenzen Sie den Inhalt der Sammlung ein. Bei laufenden Änderungen können Sie die automatische Beschreibung mit den Dokumentprofilen vergleichen. |
| Table Metadata Instructions | Eine Zeile bezeichnet einen Vorgang. Kennungen sind Text. Leere Werte sind unbekannt. Vergleiche nur bei identischem Bezug und gleicher Einheit. |

**Knowledge Base Description** · CB08 · Bau · Nachtrag prüfen. Welche Leistung hat sich gegenüber dem beauftragten Stand geändert? Fallkennung · Auftrag und Position.

**Wiki Extraction Focus** · Welche Leistung hat sich gegenüber dem beauftragten Stand geändert? Berechne die Differenz zum letzten Auftrag. Trenne die dokumentierte Menge von der anerkannten Abrechnung.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-wiki.png" alt="Wiki Extraction Focus · Auftrag und Position"><figcaption><p>Wiki Extraction Focus · Auftrag und Position</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**B8 → umfasst → Position 6**

```text
Auftrag B8, Position 6. Für die Leitung sind ursprünglich 40 m bestellt. Die Abrechnung erfolgt nach Aufmaß.
Auftrag B8, Position 6. Die vereinbarte Länge steigt auf insgesamt 45 m. Dieser Stand ersetzt die Mengenangabe aus B1.
Am 14. Mai wurden für B8, Position 6, insgesamt 48 m ausgeführte Leitung vermerkt.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Auftrag und Position.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-extract.png" alt="Eigene Informationen extrahieren · Auftrag und Position"><figcaption><p>Eigene Informationen extrahieren · Auftrag und Position</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB08 A · Datenquelle

```text
CB08 A · Nachtrag prüfen
Liste die ursprünglich bestellten Mengen und die geänderten Positionen getrennt.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB08 · Bau
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-A.png" alt="CB08 A · Datenquelle · Bau"><figcaption><p>CB08 A · Datenquelle · Bau</p></figcaption></figure>

### CB08 B · Prüfregel

```text
CB08 B · Nachtrag prüfen
Suche die tatsächlich dokumentierte Ausführung mit Datum. Markiere fehlende Belege.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB08 · Bau
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-B.png" alt="CB08 B · Prüfregel · Bau"><figcaption><p>CB08 B · Prüfregel · Bau</p></figcaption></figure>

### CB08 C · Gegenprüfung

```text
CB08 C · Nachtrag prüfen
Berechne die Differenz zum letzten Auftrag. Trenne die dokumentierte Menge von der anerkannten Abrechnung. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB08 · Bau   @CB08 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-C.png" alt="CB08 C · Gegenprüfung · Bau"><figcaption><p>CB08 C · Gegenprüfung · Bau</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Auftrag B8, Position 6. Verzeichnis B1 nennt 40 m. Änderungsauftrag B2 erhöht auf 45 m. Bautagebuch B3 dokumentiert am 14. Mai 48 m.
Agent A · Liste die ursprünglich bestellten Mengen und die geänderten Positionen getrennt.
Agent B · Suche die tatsächlich dokumentierte Ausführung mit Datum. Markiere fehlende Belege.
Warte auf beide. Verbinde die Ergebnisse über Auftrag und Position. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-8.png" alt="Im Chat vor dem Absenden · Nachtrag prüfen"><figcaption><p>Im Chat vor dem Absenden · Nachtrag prüfen</p></figcaption></figure>

### CB08 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB08 D · Nachtrag prüfen
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Auftrag und Position. CB08 A, CB08 B, CB08 C. Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB08 · Bau   @CB08 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-D.png" alt="Hauptagent · Auftrag und Position"><figcaption><p>Hauptagent · Auftrag und Position</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB08 D · Vergleiche je Position das neue Aufmaß mit dem letzten Änderungsauftrag. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB08-task.png" alt="Wiederkehrende Prüfung · Bau"><figcaption><p>Wiederkehrende Prüfung · Bau</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Wie viele Meter wurden ursprünglich bestellt? | CB08-01.pdf · Auftrag B8, Position 6. Für die Leitung sind ursprünglich 40 m bestellt. Die Abrechnung erfolgt nach Aufmaß. |
| 2. Welche Menge gilt nach dem Nachtrag? | CB08-02.pdf · Auftrag B8, Position 6. Die vereinbarte Länge steigt auf insgesamt 45 m. Dieser Stand ersetzt die Mengenangabe aus B1. |
| 3. Welche Länge ist am 14. Mai dokumentiert? | CB08-03.pdf · Am 14. Mai wurden für B8, Position 6, insgesamt 48 m ausgeführte Leitung vermerkt. |
| 4. Welcher Gebäudeteil gehört zu Position 6? | CB08-04.xlsx · Zu Position 6 gehört der Ostflügel. Die Leitung im Westflügel gehört zu Position 7. |
| 5. Worauf verweist eine Mengenänderung? | CB08-05.docx · Eine Mengenänderung erhält eine eigene Auftragsnummer und einen Bezug zur ursprünglichen Position. |
| 6. Welcher Einheitspreis steht in der Liste? | CB08-06.csv · Für Position 6 beträgt der vereinbarte Preis 22 EUR je Meter. Zusätzliche Abnahmen sind getrennt zu prüfen. |
| 7. Wie lang ist die zweite Teilstrecke? | CB08-07.pdf · Für den Ostflügel sind zwei Teilstrecken von 20 m und 28 m gemessen. Die Messung wurde in B3 übernommen. |
| 8. Wer soll die Abweichung untersuchen? | CB08-08.png · Die Bauleitung soll die Abweichung im Ostflügel klären. Die Position im Westflügel bleibt unverändert. |
| 9. Welcher Planstand berücksichtigt die Änderung? | CB08-09.md · Planstand C berücksichtigt die geänderte Führung der Leitung. Die Beauftragung der Menge steht in B2. |
| 10. Was wird mit dem Aufmaß verglichen? | CB08-10.docx · Immer den letzten erteilten Auftrag mit dem Aufmaß vergleichen. Angebotsentwürfe getrennt ablegen. |
| 11. Welche Auftragsnummer bestätigt die weiteren 3 m? | In den Übungsunterlagen nicht belegt. |
| 12. Wann wurde die Vergütung der Restmenge genehmigt? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB08-02.pdf · Änderungsauftrag B2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB08-11.pdf · Ungeprüfte Abrechnung · Die Entwurfsrechnung meldet 8 m Mehrmenge gegenüber dem ursprünglichen Auftrag. B2 wurde noch nicht berücksichtigt.

**Abweichung oder fehlender Beleg** · CB08-12.pdf · Klärungsanfrage · Die Bauleitung bittet um den Beleg für die zusätzliche Länge. Die Entscheidung über die Vergütung steht aus.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Auftrag B8, Position 6. Verzeichnis B1 nennt 40 m. Änderungsauftrag B2 erhöht auf 45 m. Bautagebuch B3 dokumentiert am 14. Mai 48 m.

Die Bauleitung sucht den Auftrag für die zusätzlichen 3 m. Die ursprünglich bestellten 40 m sind für diese Differenz die falsche Grundlage.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Projektleitung

**Fallkennung** · Auftrag und Position

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Änderungen ohne zugeordneten Auftrag

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

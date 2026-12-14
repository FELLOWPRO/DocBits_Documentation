# Service · Reklamation

**Hat der neue Fehler dieselbe Ursache wie der letzte?**

**Verantwortlich** · Serviceleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Störungstickets, Versionshinweise, Einsatzberichte

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Baureihe und Version

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Fälle mit belegter Lösung beim ersten Gespräch

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-flow.png" alt="Ablauf · Service · Reklamation"><figcaption><p>Ablauf · Service · Reklamation</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB04-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB04-01.pdf | Störungsticket F1 |
| CB04-02.pdf | Einsatzbericht F2 |
| CB04-03.pdf | Prüfplan F3 |
| CB04-04.xlsx | Geräteverzeichnis |
| CB04-05.docx | Servicevereinbarung |
| CB04-06.csv | Versionshinweis |
| CB04-07.pdf | Supportverlauf |
| CB04-08.png | Diagnosebogen |
| CB04-09.md | Wartungsnotiz |
| CB04-10.docx | Übergabe |
| CB04-11.pdf | Ungeprüfte Notiz |
| CB04-12.pdf | Offene Rückfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Hat der neue Fehler dieselbe Ursache wie der letzte? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-files.png" alt="Schnellstart im Chat · Hat der neue Fehler dieselbe Ursache wie der letzte?"><figcaption><p>Schnellstart im Chat · Hat der neue Fehler dieselbe Ursache wie der letzte?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB04 · Service** · Dateien 01 bis 10

**CB04 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-kb.png" alt="CB04 · Service"><figcaption><p>CB04 · Service</p></figcaption></figure>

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

**Knowledge Base Description** · CB04 · Service · Reklamation. Hat der neue Fehler dieselbe Ursache wie der letzte? Fallkennung · Baureihe und Version.

**Wiki Extraction Focus** · Hat der neue Fehler dieselbe Ursache wie der letzte? Prüfe die Vermutung zum Kabelbruch gegen die jeweilige Version. Benenne den fehlenden Test.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-wiki.png" alt="Wiki Extraction Focus · Baureihe und Version"><figcaption><p>Wiki Extraction Focus · Baureihe und Version</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Hat der neue Fehler dieselbe Ursache wie der letzte?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**M4 → meldet → E7**

```text
Das Gerät M4 meldet nach dem Start E7. Installiert ist Version 3.2. Ein Neustart hat die Meldung nicht beseitigt.
Am Vorgängergerät M4 mit Version 3.1 trat E7 nach einem Kabelbruch auf. Nach dem Austausch blieb die Meldung aus.
Für M4 mit Version 3.2 ist ein eigener Test vorgesehen. Der Prüfplatz ist reserviert. Es liegt noch kein Protokoll vor.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Baureihe und Version.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-extract.png" alt="Eigene Informationen extrahieren · Baureihe und Version"><figcaption><p>Eigene Informationen extrahieren · Baureihe und Version</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB04 A · Datenquelle

```text
CB04 A · Reklamation
Vergleiche Symptome, Baureihe und Softwarestand. Behandle Ähnlichkeiten als Hinweise.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-A.png" alt="CB04 A · Datenquelle · Service"><figcaption><p>CB04 A · Datenquelle · Service</p></figcaption></figure>

### CB04 B · Prüfregel

```text
CB04 B · Reklamation
Prüfe, welche Maßnahmen bei genau diesem Stand dokumentiert wurden und ob der Fehler wiederkam.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB04 · Service
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-B.png" alt="CB04 B · Prüfregel · Service"><figcaption><p>CB04 B · Prüfregel · Service</p></figcaption></figure>

### CB04 C · Gegenprüfung

```text
CB04 C · Reklamation
Prüfe die Vermutung zum Kabelbruch gegen die jeweilige Version. Benenne den fehlenden Test. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB04 · Service   @CB04 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-C.png" alt="CB04 C · Gegenprüfung · Service"><figcaption><p>CB04 C · Gegenprüfung · Service</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Hat der neue Fehler dieselbe Ursache wie der letzte?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Ticket F1 meldet E7 bei Modell M4 mit Version 3.2. Bericht F2 beschreibt E7 bei M4 mit Version 3.1 nach einem Kabelbruch. Ein Test für 3.2 fehlt.
Agent A · Vergleiche Symptome, Baureihe und Softwarestand. Behandle Ähnlichkeiten als Hinweise.
Agent B · Prüfe, welche Maßnahmen bei genau diesem Stand dokumentiert wurden und ob der Fehler wiederkam.
Warte auf beide. Verbinde die Ergebnisse über Baureihe und Version. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-4.png" alt="Im Chat vor dem Absenden · Reklamation"><figcaption><p>Im Chat vor dem Absenden · Reklamation</p></figcaption></figure>

### CB04 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB04 D · Reklamation
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Baureihe und Version. CB04 A, CB04 B, CB04 C. Hat der neue Fehler dieselbe Ursache wie der letzte?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB04 · Service   @CB04 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-D.png" alt="Hauptagent · Baureihe und Version"><figcaption><p>Hauptagent · Baureihe und Version</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB04 D · Ordne neue E7-Meldungen nach Version. Liste ungeprüfte Ursachen separat. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB04-task.png" alt="Wiederkehrende Prüfung · Service"><figcaption><p>Wiederkehrende Prüfung · Service</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Bei welcher Version tritt der neue Fehler auf? | CB04-01.pdf · Das Gerät M4 meldet nach dem Start E7. Installiert ist Version 3.2. Ein Neustart hat die Meldung nicht beseitigt. |
| 2. Welche Ursache wurde beim Vorgängergerät gefunden? | CB04-02.pdf · Am Vorgängergerät M4 mit Version 3.1 trat E7 nach einem Kabelbruch auf. Nach dem Austausch blieb die Meldung aus. |
| 3. Welcher Nachweis steht für die neue Version aus? | CB04-03.pdf · Für M4 mit Version 3.2 ist ein eigener Test vorgesehen. Der Prüfplatz ist reserviert. Es liegt noch kein Protokoll vor. |
| 4. Welche Seriennummer hat das aktuelle Gerät? | CB04-04.xlsx · M4 am Standort Ost trägt die Seriennummer 430. Das Vorgängergerät trug die Nummer 419. |
| 5. Welche Angaben erhält die technische Leitung? | CB04-05.docx · Bei wiederholten Störungen erhält die technische Leitung die Fallnummern und Versionsstände beider Geräte. |
| 6. Was änderte sich beim Start? | CB04-06.csv · Seit Version 3.2 wird die Selbstprüfung beim Start früher ausgelöst. Die Beschreibung von E7 bleibt gleich. |
| 7. Wie oft trat die Meldung in einer Schicht auf? | CB04-07.pdf · Die Kundin meldete die Störung um 10 Uhr. Die Meldung trat dreimal innerhalb einer Schicht auf. |
| 8. Was fehlt neben dem bekannten Versionsstand? | CB04-08.png · Für die Analyse werden Startprotokoll und Versionsstand benötigt. Der Versionsstand wurde bereits erfasst. |
| 9. Welches Bauteil wurde im April erneuert? | CB04-09.md · Gerät 430 erhielt im April ein neues Bedienteil. Ein Austausch des Kabels ist nicht vermerkt. |
| 10. Was fragt der Kundendienst bei E7 zuerst? | CB04-10.docx · Bei E7 immer nach der Versionsnummer fragen. Gleiche Fehlercodes hatten in der Vergangenheit unterschiedliche Ursachen. |
| 11. Welche Ursache wurde am aktuellen Gerät bestätigt? | In den Übungsunterlagen nicht belegt. |
| 12. An welchem Tag war die aktuelle Störung endgültig behoben? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB04-02.pdf · Einsatzbericht F2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB04-11.pdf · Ungeprüfte Notiz · Vermutung aus dem Bereitschaftsdienst. Vermutlich wieder ein Kabelbruch. Das Gerät wurde noch nicht untersucht.

**Abweichung oder fehlender Beleg** · CB04-12.pdf · Offene Rückfrage · Bitte das nächste Prüfergebnis zum Ticket hinzufügen. Danach kann über die weitere Bearbeitung entschieden werden.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Ticket F1 meldet E7 bei Modell M4 mit Version 3.2. Bericht F2 beschreibt E7 bei M4 mit Version 3.1 nach einem Kabelbruch. Ein Test für 3.2 fehlt.

Der Fehlercode stimmt überein. Für die neuere Version ist die Ursache offen. Der Service fordert das Prüfprotokoll an.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Serviceleitung

**Fallkennung** · Baureihe und Version

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Fälle mit belegter Lösung beim ersten Gespräch

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

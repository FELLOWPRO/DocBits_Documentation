# Immobilien · Betriebskosten prüfen

**Welche Leistung wurde zweimal angesetzt?**

**Verantwortlich** · Objektverwaltung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Wartungsvertrag, Hausmeisterberichte, Rechnungen

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Objekt, Zeitraum und Leistung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Doppelt erfasste Positionen zur Nachprüfung

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-flow.png" alt="Ablauf · Immobilien · Betriebskosten prüfen"><figcaption><p>Ablauf · Immobilien · Betriebskosten prüfen</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB06-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB06-01.pdf | Wartungsvertrag V1 |
| CB06-02.pdf | Einsatzbericht V2 |
| CB06-03.pdf | Rechnung V3 |
| CB06-04.xlsx | Objektverzeichnis |
| CB06-05.docx | Preisblatt |
| CB06-06.csv | Leistungsbeschreibung |
| CB06-07.pdf | Hausmeisterbericht |
| CB06-08.png | Monatsliste |
| CB06-09.md | Nachtrag |
| CB06-10.docx | Übergabenotiz |
| CB06-11.pdf | Prüfentwurf |
| CB06-12.pdf | Anfrage an den Dienstleister |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Leistung wurde zweimal angesetzt? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-files.png" alt="Schnellstart im Chat · Welche Leistung wurde zweimal angesetzt?"><figcaption><p>Schnellstart im Chat · Welche Leistung wurde zweimal angesetzt?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB06 · Immobilien** · Dateien 01 bis 10

**CB06 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-kb.png" alt="CB06 · Immobilien"><figcaption><p>CB06 · Immobilien</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Immobilien · Betriebskosten prüfen. Welche Leistung wurde zweimal angesetzt? Fallkennung · Objekt, Zeitraum und Leistung.

**Wiki Extraction Focus** · Welche Leistung wurde zweimal angesetzt? Prüfe, ob ein zweiter Einsatz dokumentiert ist. Trenne die Auffälligkeit von einer bestätigten Doppelberechnung.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-wiki.png" alt="Wiki Extraction Focus · Objekt, Zeitraum und Leistung"><figcaption><p>Wiki Extraction Focus · Objekt, Zeitraum und Leistung</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Leistung wurde zweimal angesetzt?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**W4 → betrifft → Haus B**

```text
Haus B. Die Pauschale für Wartung W4 umfasst im März eine Anfahrt zum Objekt. Weitere Einsätze bedürfen einer eigenen Zuordnung.
Der Techniker dokumentiert im März einen Besuch bei Haus B zur Wartung W4. Eine zweite Anfahrt ist nicht aufgeführt.
Haus B, März. Zusätzlich zur Pauschale wird für W4 eine Anfahrt über 85 EUR berechnet.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Objekt, Zeitraum und Leistung.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-extract.png" alt="Eigene Informationen extrahieren · Objekt, Zeitraum und Leistung"><figcaption><p>Eigene Informationen extrahieren · Objekt, Zeitraum und Leistung</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB06 A · Datenquelle

```text
CB06 A · Betriebskosten prüfen
Ermittle je Objekt die in der Pauschale enthaltenen Leistungen.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB06 · Immobilien
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-A.png" alt="CB06 A · Datenquelle · Immobilien"><figcaption><p>CB06 A · Datenquelle · Immobilien</p></figcaption></figure>

### CB06 B · Prüfregel

```text
CB06 B · Betriebskosten prüfen
Ordne abgerechneten Zusatzleistungen die Einsatzberichte zu.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB06 · Immobilien
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-B.png" alt="CB06 B · Prüfregel · Immobilien"><figcaption><p>CB06 B · Prüfregel · Immobilien</p></figcaption></figure>

### CB06 C · Gegenprüfung

```text
CB06 C · Betriebskosten prüfen
Prüfe, ob ein zweiter Einsatz dokumentiert ist. Trenne die Auffälligkeit von einer bestätigten Doppelberechnung. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB06 · Immobilien   @CB06 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-C.png" alt="CB06 C · Gegenprüfung · Immobilien"><figcaption><p>CB06 C · Gegenprüfung · Immobilien</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Leistung wurde zweimal angesetzt?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Haus B im März. Vertrag V1 enthält die Anfahrt für Wartung W4. Bericht V2 bestätigt W4. Rechnung V3 berechnet dafür zusätzlich 85 EUR Anfahrt.
Agent A · Ermittle je Objekt die in der Pauschale enthaltenen Leistungen.
Agent B · Ordne abgerechneten Zusatzleistungen die Einsatzberichte zu.
Warte auf beide. Verbinde die Ergebnisse über Objekt, Zeitraum und Leistung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-6.png" alt="Im Chat vor dem Absenden · Betriebskosten prüfen"><figcaption><p>Im Chat vor dem Absenden · Betriebskosten prüfen</p></figcaption></figure>

### CB06 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB06 D · Betriebskosten prüfen
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Objekt, Zeitraum und Leistung. CB06 A, CB06 B, CB06 C. Welche Leistung wurde zweimal angesetzt?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB06 · Immobilien   @CB06 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-D.png" alt="Hauptagent · Objekt, Zeitraum und Leistung"><figcaption><p>Hauptagent · Objekt, Zeitraum und Leistung</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB06 D · Prüfe je Objekt und Monat, welche Anfahrt bereits in der Pauschale steckt. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB06-task.png" alt="Wiederkehrende Prüfung · Immobilien"><figcaption><p>Wiederkehrende Prüfung · Immobilien</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welche Fahrt ist in der Pauschale enthalten? | CB06-01.pdf · Haus B. Die Pauschale für Wartung W4 umfasst im März eine Anfahrt zum Objekt. Weitere Einsätze bedürfen einer eigenen Zuordnung. |
| 2. Wie viele Anfahrten dokumentiert der Bericht? | CB06-02.pdf · Der Techniker dokumentiert im März einen Besuch bei Haus B zur Wartung W4. Eine zweite Anfahrt ist nicht aufgeführt. |
| 3. Welcher Betrag wird zusätzlich berechnet? | CB06-03.pdf · Haus B, März. Zusätzlich zur Pauschale wird für W4 eine Anfahrt über 85 EUR berechnet. |
| 4. Welche Kennung trägt Haus B? | CB06-04.xlsx · Haus B gehört zur Liegenschaft Lindenhof. Die Objektkennung lautet B04. |
| 5. Was kostet eine gesondert beauftragte Fahrt? | CB06-05.docx · Eine gesondert beauftragte Zusatzfahrt kostet 85 EUR. Im Auftrag muss der Anlass genannt sein. |
| 6. Wie werden Ersatzteile abgerechnet? | CB06-06.csv · Zur Wartung W4 gehören die Sichtprüfung und ein Eintrag im Anlagenbuch. Ersatzteile werden getrennt ausgewiesen. |
| 7. Welcher Vorgang steht im Hausmeisterbericht? | CB06-07.pdf · Der Hausmeister öffnete dem Wartungsdienst den Technikraum. Der Besuch wurde unter W4 eingetragen. |
| 8. Welcher Vorgang gehört zu Haus C? | CB06-08.png · Im März sind W4 in Haus B und W5 in Haus C erfasst. Die Vorgänge gehören zu unterschiedlichen Objekten. |
| 9. Ab welchem Monat gilt die Änderung? | CB06-09.md · Ab April gilt eine neue Pauschale. Für März bleibt die bisherige Vereinbarung maßgeblich. |
| 10. Welche drei Merkmale sind abzugleichen? | CB06-10.docx · Vor einer Rückfrage Objekt, Monat und Wartungsnummer zusammen prüfen. Fahrtpreise allein sind kein Beleg für eine Doppelabrechnung. |
| 11. Wer hat eine zweite Fahrt beauftragt? | In den Übungsunterlagen nicht belegt. |
| 12. Wann ist eine Gutschrift eingegangen? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB06-01.pdf · Wartungsvertrag V1

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB06-11.pdf · Prüfentwurf · Im Entwurf wurde die Anfahrt für W4 als Zusatzfahrt markiert. Ein gesonderter Auftrag liegt dem Entwurf nicht bei.

**Abweichung oder fehlender Beleg** · CB06-12.pdf · Anfrage an den Dienstleister · Bitte ordnen Sie die Fahrtposition einem Einsatz zu. Eine Antwort wurde bisher nicht erfasst.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Haus B im März. Vertrag V1 enthält die Anfahrt für Wartung W4. Bericht V2 bestätigt W4. Rechnung V3 berechnet dafür zusätzlich 85 EUR Anfahrt.

Die Verwaltung klärt die 85 EUR mit dem Dienstleister. Die Zuordnung zu W4 begründet eine Rückfrage, noch keine Kürzung.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Objektverwaltung

**Fallkennung** · Objekt, Zeitraum und Leistung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Doppelt erfasste Positionen zur Nachprüfung

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

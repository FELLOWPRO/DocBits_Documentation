# Kundenbetreuung · Vertragsverlängerung

**Welche Zusagen aus dem letzten Gespräch sind noch offen?**

**Verantwortlich** · Kundenverantwortliche

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Gesprächsprotokoll, Vertrag, Nachtrag, Leistungsbericht

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Kundenkennung und Leistung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Zusagen mit ungeklärtem Status

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-flow.png" alt="Ablauf · Kundenbetreuung · Vertragsverlängerung"><figcaption><p>Ablauf · Kundenbetreuung · Vertragsverlängerung</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB12-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB12-01.pdf | Gesprächsprotokoll K1 |
| CB12-02.pdf | Nachtrag K2 |
| CB12-03.pdf | Leistungsnachweis K3 |
| CB12-04.xlsx | Kundenregister |
| CB12-05.docx | Rahmenvertrag |
| CB12-06.csv | Servicebeschreibung |
| CB12-07.pdf | Versandliste |
| CB12-08.png | Gesprächsvorbereitung |
| CB12-09.md | Interne Änderung |
| CB12-10.docx | Übergabenotiz |
| CB12-11.pdf | Ungeprüfter Vertriebsentwurf |
| CB12-12.pdf | Offene Anfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Zusagen aus dem letzten Gespräch sind noch offen? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-files.png" alt="Schnellstart im Chat · Welche Zusagen aus dem letzten Gespräch sind noch offen?"><figcaption><p>Schnellstart im Chat · Welche Zusagen aus dem letzten Gespräch sind noch offen?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB12 · Kundenbetreuung** · Dateien 01 bis 10

**CB12 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-kb.png" alt="CB12 · Kundenbetreuung"><figcaption><p>CB12 · Kundenbetreuung</p></figcaption></figure>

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

**Knowledge Base Description** · CB12 · Kundenbetreuung · Vertragsverlängerung. Welche Zusagen aus dem letzten Gespräch sind noch offen? Fallkennung · Kundenkennung und Leistung.

**Wiki Extraction Focus** · Welche Zusagen aus dem letzten Gespräch sind noch offen? Trenne Kundenwunsch, unterschriebene Zusage und tatsächliche Lieferung. Welche Berichte fehlen als Nachweis?

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-wiki.png" alt="Wiki Extraction Focus · Kundenkennung und Leistung"><figcaption><p>Wiki Extraction Focus · Kundenkennung und Leistung</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Zusagen aus dem letzten Gespräch sind noch offen?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**K4 → erhält laut Nachtrag → Wochenberichte**

```text
Kunde K4 wünscht täglichen Support. Der Kundenbetreuer hat die Anfrage zur Prüfung aufgenommen.
Für K4 wurden wöchentliche Berichte schriftlich bestätigt. Zum täglichen Support enthält dieser Nachtrag keine Zusage.
Für den letzten Monat liegt ein Monatsbericht vor. Einzelne Wochenberichte sind nicht beigefügt.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Kundenkennung und Leistung.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-extract.png" alt="Eigene Informationen extrahieren · Kundenkennung und Leistung"><figcaption><p>Eigene Informationen extrahieren · Kundenkennung und Leistung</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB12 A · Datenquelle

```text
CB12 A · Vertragsverlängerung
Unterscheide Kundenwunsch, mündliche Aussage und schriftlich bestätigte Zusage.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB12 · Kundenbetreuung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-A.png" alt="CB12 A · Datenquelle · Kundenbetreuung"><figcaption><p>CB12 A · Datenquelle · Kundenbetreuung</p></figcaption></figure>

### CB12 B · Prüfregel

```text
CB12 B · Vertragsverlängerung
Prüfe, zu welchen schriftlichen Zusagen es einen Leistungsnachweis gibt.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB12 · Kundenbetreuung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-B.png" alt="CB12 B · Prüfregel · Kundenbetreuung"><figcaption><p>CB12 B · Prüfregel · Kundenbetreuung</p></figcaption></figure>

### CB12 C · Gegenprüfung

```text
CB12 C · Vertragsverlängerung
Trenne Kundenwunsch, unterschriebene Zusage und tatsächliche Lieferung. Welche Berichte fehlen als Nachweis? Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB12 · Kundenbetreuung   @CB12 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-C.png" alt="CB12 C · Gegenprüfung · Kundenbetreuung"><figcaption><p>CB12 C · Gegenprüfung · Kundenbetreuung</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Zusagen aus dem letzten Gespräch sind noch offen?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Kunde K4. Protokoll K1 nennt den Wunsch nach täglichem Support. Nachtrag K2 bestätigt wöchentliche Berichte. Leistungsnachweis K3 enthält nur den Monatsbericht.
Agent A · Unterscheide Kundenwunsch, mündliche Aussage und schriftlich bestätigte Zusage.
Agent B · Prüfe, zu welchen schriftlichen Zusagen es einen Leistungsnachweis gibt.
Warte auf beide. Verbinde die Ergebnisse über Kundenkennung und Leistung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-12.png" alt="Im Chat vor dem Absenden · Vertragsverlängerung"><figcaption><p>Im Chat vor dem Absenden · Vertragsverlängerung</p></figcaption></figure>

### CB12 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB12 D · Vertragsverlängerung
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Kundenkennung und Leistung. CB12 A, CB12 B, CB12 C. Welche Zusagen aus dem letzten Gespräch sind noch offen?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB12 · Kundenbetreuung   @CB12 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-D.png" alt="Hauptagent · Kundenkennung und Leistung"><figcaption><p>Hauptagent · Kundenkennung und Leistung</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB12 D · Vergleiche pro Vertragsnachtrag die fälligen Berichte mit den vorhandenen Leistungsnachweisen. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB12-task.png" alt="Wiederkehrende Prüfung · Kundenbetreuung"><figcaption><p>Wiederkehrende Prüfung · Kundenbetreuung</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welchen Wunsch äußerte der Kunde? | CB12-01.pdf · Kunde K4 wünscht täglichen Support. Der Kundenbetreuer hat die Anfrage zur Prüfung aufgenommen. |
| 2. Welche Leistung wurde schriftlich bestätigt? | CB12-02.pdf · Für K4 wurden wöchentliche Berichte schriftlich bestätigt. Zum täglichen Support enthält dieser Nachtrag keine Zusage. |
| 3. Welche Berichtsart liegt als Nachweis vor? | CB12-03.pdf · Für den letzten Monat liegt ein Monatsbericht vor. Einzelne Wochenberichte sind nicht beigefügt. |
| 4. Wann ist die nächste Besprechung geplant? | CB12-04.xlsx · K4 wird vom Team Nord betreut. Die nächste Vertragsbesprechung findet im Juli statt. |
| 5. Welche Dokumente ergänzen den Leistungsumfang? | CB12-05.docx · Der Leistungsumfang wird durch bestätigte Nachträge ergänzt. Ansprechpartner ist die Kundenbetreuung. |
| 6. Was enthält der Wochenbericht? | CB12-06.csv · Der Wochenbericht enthält die offenen Anfragen und den Bearbeitungsstand. Die Monatsübersicht fasst die Zahlen zusammen. |
| 7. Welcher Kanal ist für den Monatsbericht eingetragen? | CB12-07.pdf · In der Liste ist ein Monatsbericht für K4 eingetragen. Der Versandkanal ist das Kundenportal. |
| 8. Was wird separat besprochen? | CB12-08.png · Die Kundenbetreuung sammelt Belege für die vereinbarten Leistungen. Neue Wünsche werden separat besprochen. |
| 9. Wann übernimmt die Vertretung? | CB12-09.md · Ab Juli betreut eine Vertretung den Kunden. Die Vertretung erhält die freigegebenen Vertragsunterlagen. |
| 10. Was muss die Vertretung vor einer Zusage prüfen? | CB12-10.docx · Im Gespräch wurde täglicher Support als Möglichkeit diskutiert. Vor einer Zusage den bestätigten Umfang prüfen. |
| 11. Wann wurde täglicher Support schriftlich zugesagt? | In den Übungsunterlagen nicht belegt. |
| 12. Wann ging der letzte Wochenbericht beim Kunden ein? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB12-02.pdf · Nachtrag K2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB12-11.pdf · Ungeprüfter Vertriebsentwurf · Täglicher Support ist bereits vereinbart. Der Entwurf stützt sich ausschließlich auf das Gespräch K1.

**Abweichung oder fehlender Beleg** · CB12-12.pdf · Offene Anfrage · Bitte die einzelnen Wochenberichte und Versandnachweise nachreichen. Die Unterlagen liegen noch nicht vor.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Kunde K4. Protokoll K1 nennt den Wunsch nach täglichem Support. Nachtrag K2 bestätigt wöchentliche Berichte. Leistungsnachweis K3 enthält nur den Monatsbericht.

Der Kundenbetreuer fragt nach den Wochenberichten. Für täglichen Support liegt hier nur ein Wunsch vor.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Kundenverantwortliche

**Fallkennung** · Kundenkennung und Leistung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Zusagen mit ungeklärtem Status

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

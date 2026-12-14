# Qualität · Wiederkehrende Abweichung

**Wurde die Abstellmaßnahme beim nächsten Los überprüft?**

**Verantwortlich** · Qualitätsleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Prüfprotokolle, Maßnahmenliste, Folgebericht

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Los und Maßnahmen-ID

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Maßnahmen ohne dokumentierte Nachprüfung

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-flow.png" alt="Ablauf · Qualität · Wiederkehrende Abweichung"><figcaption><p>Ablauf · Qualität · Wiederkehrende Abweichung</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB11-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB11-01.pdf | Prüfbericht Q1 |
| CB11-02.pdf | Maßnahmenprotokoll Q2 |
| CB11-03.pdf | Folgebericht Q3 |
| CB11-04.xlsx | Chargenregister |
| CB11-05.docx | Prüfvereinbarung |
| CB11-06.csv | Prüfplan |
| CB11-07.pdf | Wartungseintrag |
| CB11-08.png | Probenliste |
| CB11-09.md | Änderungsvermerk |
| CB11-10.docx | Übergabe |
| CB11-11.pdf | Ungeprüfter Monatsbericht |
| CB11-12.pdf | Offene Freigabe |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Wurde die Abstellmaßnahme beim nächsten Los überprüft? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-files.png" alt="Schnellstart im Chat · Wurde die Abstellmaßnahme beim nächsten Los überprüft?"><figcaption><p>Schnellstart im Chat · Wurde die Abstellmaßnahme beim nächsten Los überprüft?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB11 · Qualität** · Dateien 01 bis 10

**CB11 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-kb.png" alt="CB11 · Qualität"><figcaption><p>CB11 · Qualität</p></figcaption></figure>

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

**Knowledge Base Description** · CB11 · Qualität · Wiederkehrende Abweichung. Wurde die Abstellmaßnahme beim nächsten Los überprüft? Fallkennung · Los und Maßnahmen-ID.

**Wiki Extraction Focus** · Wurde die Abstellmaßnahme beim nächsten Los überprüft? Unterscheide den Abschluss der Arbeit vom Wirksamkeitsnachweis. Prüfe das Feld für Q9.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-wiki.png" alt="Wiki Extraction Focus · Los und Maßnahmen-ID"><figcaption><p>Wiki Extraction Focus · Los und Maßnahmen-ID</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Wurde die Abstellmaßnahme beim nächsten Los überprüft?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**M2 → betrifft → Q8**

```text
Los Q8, Maßnahme M2. Der Filter muss bis 15. Juni gewechselt werden. Für das nächste Los ist ein Messwert erforderlich.
Der Filterwechsel für Q8 wurde am 12. Juni als erledigt gemeldet. Die Wirkung wird getrennt geprüft.
Im Bericht für Los Q9 ist das Feld Messwert leer. Die Probe ist zur Prüfung vorgemerkt.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Los und Maßnahmen-ID.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-extract.png" alt="Eigene Informationen extrahieren · Los und Maßnahmen-ID"><figcaption><p>Eigene Informationen extrahieren · Los und Maßnahmen-ID</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB11 A · Datenquelle

```text
CB11 A · Wiederkehrende Abweichung
Ermittle je Abweichung die vereinbarte Maßnahme und das Soll-Datum.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB11 · Qualität
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-A.png" alt="CB11 A · Datenquelle · Qualität"><figcaption><p>CB11 A · Datenquelle · Qualität</p></figcaption></figure>

### CB11 B · Prüfregel

```text
CB11 B · Wiederkehrende Abweichung
Suche im Folgebericht den Wirksamkeitsnachweis. Ein Abschlussvermerk allein genügt nicht.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB11 · Qualität
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-B.png" alt="CB11 B · Prüfregel · Qualität"><figcaption><p>CB11 B · Prüfregel · Qualität</p></figcaption></figure>

### CB11 C · Gegenprüfung

```text
CB11 C · Wiederkehrende Abweichung
Unterscheide den Abschluss der Arbeit vom Wirksamkeitsnachweis. Prüfe das Feld für Q9. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB11 · Qualität   @CB11 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-C.png" alt="CB11 C · Gegenprüfung · Qualität"><figcaption><p>CB11 C · Gegenprüfung · Qualität</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Wurde die Abstellmaßnahme beim nächsten Los überprüft?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Los Q8, Maßnahme M2. Bericht Q1 verlangt bis 15. Juni einen Filterwechsel. Q2 meldet am 12. Juni erledigt. Für Folgelos Q9 fehlt in Q3 ein Messwert.
Agent A · Ermittle je Abweichung die vereinbarte Maßnahme und das Soll-Datum.
Agent B · Suche im Folgebericht den Wirksamkeitsnachweis. Ein Abschlussvermerk allein genügt nicht.
Warte auf beide. Verbinde die Ergebnisse über Los und Maßnahmen-ID. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-11.png" alt="Im Chat vor dem Absenden · Wiederkehrende Abweichung"><figcaption><p>Im Chat vor dem Absenden · Wiederkehrende Abweichung</p></figcaption></figure>

### CB11 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB11 D · Wiederkehrende Abweichung
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Los und Maßnahmen-ID. CB11 A, CB11 B, CB11 C. Wurde die Abstellmaßnahme beim nächsten Los überprüft?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB11 · Qualität   @CB11 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-D.png" alt="Hauptagent · Los und Maßnahmen-ID"><figcaption><p>Hauptagent · Los und Maßnahmen-ID</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB11 D · Prüfe für abgeschlossene Maßnahmen den Messwert des Folgeloses. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB11-task.png" alt="Wiederkehrende Prüfung · Qualität"><figcaption><p>Wiederkehrende Prüfung · Qualität</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Bis wann ist der Wechsel vorgesehen? | CB11-01.pdf · Los Q8, Maßnahme M2. Der Filter muss bis 15. Juni gewechselt werden. Für das nächste Los ist ein Messwert erforderlich. |
| 2. Wann wurde die Maßnahme als erledigt gemeldet? | CB11-02.pdf · Der Filterwechsel für Q8 wurde am 12. Juni als erledigt gemeldet. Die Wirkung wird getrennt geprüft. |
| 3. Welche Angabe fehlt im Folgebericht? | CB11-03.pdf · Im Bericht für Los Q9 ist das Feld Messwert leer. Die Probe ist zur Prüfung vorgemerkt. |
| 4. Auf welcher Linie wurden beide Lose hergestellt? | CB11-04.xlsx · Q9 folgt unmittelbar auf Q8. Beide Lose wurden auf Linie 4 hergestellt. |
| 5. Was muss für den Abschluss vorliegen? | CB11-05.docx · Für den Abschluss der Wirksamkeitsprüfung sind ein Messwert und eine Bewertung erforderlich. |
| 6. Wer bewertet das Ergebnis? | CB11-06.csv · Das Labor übernimmt die Messung. Die Qualitätssicherung bewertet das Ergebnis. |
| 7. Welcher Einsatz wurde eingebaut? | CB11-07.pdf · Beim Filterwechsel wurde der Einsatz F8 eingebaut. Der Wartungseintrag dokumentiert nur die Ausführung. |
| 8. Welche Probe gehört zu Q9? | CB11-08.png · Die Probe für Q9 trägt die Kennung L6. Die Liste enthält keinen Laborwert. |
| 9. Welche beiden Zustände sind getrennt zu pflegen? | CB11-09.md · Die Maßnahmenliste unterscheidet seit Juni zwischen ausgeführt und wirksam. Beide Felder sind getrennt zu pflegen. |
| 10. Welches Dokument ist bei einem leeren Messfeld anzufordern? | CB11-10.docx · Bei leeren Messfeldern fordert das Qualitätsteam das Laborprotokoll an. Ein Leerfeld ist kein Nullwert. |
| 11. Welcher Messwert wurde für Q9 festgestellt? | In den Übungsunterlagen nicht belegt. |
| 12. Wer hat die Wirksamkeit abschließend bestätigt? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB11-03.pdf · Folgebericht Q3

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB11-11.pdf · Ungeprüfter Monatsbericht · M2 ist wirksam. Diese Aussage wurde aus dem Erledigt-Vermerk übernommen. Eine Messung ist nicht beigefügt.

**Abweichung oder fehlender Beleg** · CB11-12.pdf · Offene Freigabe · Die abschließende Bewertung wartet auf die Laborunterlagen. Eine Bestätigung fehlt.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Los Q8, Maßnahme M2. Bericht Q1 verlangt bis 15. Juni einen Filterwechsel. Q2 meldet am 12. Juni erledigt. Für Folgelos Q9 fehlt in Q3 ein Messwert.

Der Filterwechsel ist dokumentiert. Die Qualitätssicherung fordert für Q9 den Messwert an, bevor sie die Wirksamkeit bestätigt.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Qualitätsleitung

**Fallkennung** · Los und Maßnahmen-ID

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Maßnahmen ohne dokumentierte Nachprüfung

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

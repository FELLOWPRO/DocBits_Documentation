# IT · Versionswechsel

**Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?**

**Verantwortlich** · Produktverantwortliche

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Release Notes, interne Anleitungen, bereinigte Supportfälle

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Version und Einstellung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Veraltete Schritte nach dem Update

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-flow.png" alt="Ablauf · IT · Versionswechsel"><figcaption><p>Ablauf · IT · Versionswechsel</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB10-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB10-01.pdf | Versionshinweis I1 |
| CB10-02.pdf | Arbeitsanweisung I2 |
| CB10-03.pdf | Supportticket I3 |
| CB10-04.xlsx | Anwendungsverzeichnis |
| CB10-05.docx | Redaktionsregel |
| CB10-06.csv | Abnahmeplan |
| CB10-07.pdf | Änderungsliste |
| CB10-08.png | Schulungsübersicht |
| CB10-09.md | Bildverzeichnis |
| CB10-10.docx | Übergabe |
| CB10-11.pdf | Veraltete Notiz |
| CB10-12.pdf | Offene Rückmeldung |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-files.png" alt="Schnellstart im Chat · Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?"><figcaption><p>Schnellstart im Chat · Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB10 · IT** · Dateien 01 bis 10

**CB10 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-kb.png" alt="CB10 · IT"><figcaption><p>CB10 · IT</p></figcaption></figure>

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

**Knowledge Base Description** · CB10 · IT · Versionswechsel. Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten? Fallkennung · Version und Einstellung.

**Wiki Extraction Focus** · Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten? Ermittle, ob sich der Vorgang selbst oder nur die Bezeichnung geändert hat. Suche die betroffene Stelle in der Anleitung.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-wiki.png" alt="Wiki Extraction Focus · Version und Einstellung"><figcaption><p>Wiki Extraction Focus · Version und Einstellung</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**R4 → ersetzt Sofortversand durch → Direktversand**

```text
Mit R4 heißt die bisherige Option Sofortversand jetzt Direktversand. Die Funktion bleibt an derselben Stelle.
Schritt 3 der Anleitung für R3 fordert die Auswahl von Sofortversand. Die Anleitung wurde vor dem Wechsel erstellt.
Nach dem Wechsel auf R4 findet die Vertretung in Schritt 3 die angegebene Option nicht mehr.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Version und Einstellung.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-extract.png" alt="Eigene Informationen extrahieren · Version und Einstellung"><figcaption><p>Eigene Informationen extrahieren · Version und Einstellung</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB10 A · Datenquelle

```text
CB10 A · Versionswechsel
Liste geänderte Einstellungen mit bisheriger und neuer Bezeichnung.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-A.png" alt="CB10 A · Datenquelle · IT"><figcaption><p>CB10 A · Datenquelle · IT</p></figcaption></figure>

### CB10 B · Prüfregel

```text
CB10 B · Versionswechsel
Suche Anleitungen und Fälle mit den alten Bezeichnungen. Nenne jeden betroffenen Schritt.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB10 · IT
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-B.png" alt="CB10 B · Prüfregel · IT"><figcaption><p>CB10 B · Prüfregel · IT</p></figcaption></figure>

### CB10 C · Gegenprüfung

```text
CB10 C · Versionswechsel
Ermittle, ob sich der Vorgang selbst oder nur die Bezeichnung geändert hat. Suche die betroffene Stelle in der Anleitung. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB10 · IT   @CB10 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-C.png" alt="CB10 C · Gegenprüfung · IT"><figcaption><p>CB10 C · Gegenprüfung · IT</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Release R4 benennt im Hinweis I1 die Option Sofortversand in Direktversand um. Anleitung I2 verwendet in Schritt 3 Sofortversand. Ticket I3 verweist auf Schritt 3.
Agent A · Liste geänderte Einstellungen mit bisheriger und neuer Bezeichnung.
Agent B · Suche Anleitungen und Fälle mit den alten Bezeichnungen. Nenne jeden betroffenen Schritt.
Warte auf beide. Verbinde die Ergebnisse über Version und Einstellung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-10.png" alt="Im Chat vor dem Absenden · Versionswechsel"><figcaption><p>Im Chat vor dem Absenden · Versionswechsel</p></figcaption></figure>

### CB10 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB10 D · Versionswechsel
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Version und Einstellung. CB10 A, CB10 B, CB10 C. Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB10 · IT   @CB10 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-D.png" alt="Hauptagent · Version und Einstellung"><figcaption><p>Hauptagent · Version und Einstellung</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB10 D · Prüfe bei neuen Releases die Begriffe in den Anleitungen und sammle betroffene Schritte. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB10-task.png" alt="Wiederkehrende Prüfung · IT"><figcaption><p>Wiederkehrende Prüfung · IT</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Wie heißt die Option seit R4? | CB10-01.pdf · Mit R4 heißt die bisherige Option Sofortversand jetzt Direktversand. Die Funktion bleibt an derselben Stelle. |
| 2. Welcher Schritt enthält die alte Bezeichnung? | CB10-02.pdf · Schritt 3 der Anleitung für R3 fordert die Auswahl von Sofortversand. Die Anleitung wurde vor dem Wechsel erstellt. |
| 3. Worauf verweist das Ticket? | CB10-03.pdf · Nach dem Wechsel auf R4 findet die Vertretung in Schritt 3 die angegebene Option nicht mehr. |
| 4. Wer pflegt die Anleitung? | CB10-04.xlsx · Der Versanddialog ist dem Modul Aufträge zugeordnet. Verantwortlich ist die Produktredaktion. |
| 5. Was muss neben dem Ablauf geprüft werden? | CB10-05.docx · Nach jeder Umbenennung prüft die Redaktion neben dem Ablauf auch Bildunterschriften und Suchbegriffe. |
| 6. Was soll die Testperson ohne Hilfe finden? | CB10-06.csv · Eine neue Person soll die Option mit der überarbeiteten Anleitung ohne Hilfe finden. Die Beobachtung wird im Testbogen erfasst. |
| 7. Was bleibt laut Änderungsliste unverändert? | CB10-07.pdf · Die Änderung ist unter Aufgabe U4 erfasst. Der Tastaturbefehl bleibt gleich. |
| 8. Welche Anleitung nutzt der Einführungskurs? | CB10-08.png · Der Einführungskurs verweist auf I2. Die nächste Schulung beginnt am Montag. |
| 9. Welche Version zeigt das alte Bild? | CB10-09.md · Die Aufnahme im Abschnitt Versand zeigt noch Version R3. Die Redaktion hat einen Austausch vorgemerkt. |
| 10. Welchen Link prüft das Team zusätzlich? | CB10-10.docx · Nach dem Austausch der Anleitung auch den Link im Ticket I3 öffnen. Die Supportantwort verweist auf denselben Abschnitt. |
| 11. Wer hat die neue Anleitung abgenommen? | In den Übungsunterlagen nicht belegt. |
| 12. Wie viele Personen haben den neuen Schritt erfolgreich getestet? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB10-01.pdf · Versionshinweis I1

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB10-11.pdf · Veraltete Notiz · Am Dialog wurde überhaupt nichts geändert. Die Aussage stammt aus einer Vorabversion ohne abschließende Prüfung.

**Abweichung oder fehlender Beleg** · CB10-12.pdf · Offene Rückmeldung · Die überarbeitete Anleitung ist zur Prüfung angefordert. Das Testergebnis fehlt noch.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Release R4 benennt im Hinweis I1 die Option Sofortversand in Direktversand um. Anleitung I2 verwendet in Schritt 3 Sofortversand. Ticket I3 verweist auf Schritt 3.

Die Redaktion aktualisiert Schritt 3 und prüft den Verweis im Supportfall. Sie lässt eine neue Person die Option finden.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Produktverantwortliche

**Fallkennung** · Version und Einstellung

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Veraltete Schritte nach dem Update

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

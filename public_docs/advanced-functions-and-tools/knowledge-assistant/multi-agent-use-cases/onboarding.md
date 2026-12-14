# Personal · Einarbeitung

**Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?**

**Verantwortlich** · Teamleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Geprüfte Übergabe, Arbeitsanweisung, anonymisierte Ausnahmefälle

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Prozessschritt

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Korrekt erkannte Ausnahmen in einem Blindtest

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-flow.png" alt="Ablauf · Personal · Einarbeitung"><figcaption><p>Ablauf · Personal · Einarbeitung</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB07-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB07-01.pdf | Arbeitsanweisung A1 |
| CB07-02.pdf | Geprüfte Übergabe A2 |
| CB07-03.pdf | Übungsfall A3 |
| CB07-04.xlsx | Prozessübersicht |
| CB07-05.docx | Einarbeitungsplan |
| CB07-06.csv | Rollenbeschreibung |
| CB07-07.pdf | Vergleichsfall |
| CB07-08.png | Bearbeitungsprotokoll |
| CB07-09.md | Änderungsnotiz |
| CB07-10.docx | Erfahrungsbericht |
| CB07-11.pdf | Alte Checkliste |
| CB07-12.pdf | Offene Rückfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-files.png" alt="Schnellstart im Chat · Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?"><figcaption><p>Schnellstart im Chat · Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB07 · Personal** · Dateien 01 bis 10

**CB07 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-kb.png" alt="CB07 · Personal"><figcaption><p>CB07 · Personal</p></figcaption></figure>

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

**Knowledge Base Description** · CB07 · Personal · Einarbeitung. Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht? Fallkennung · Prozessschritt.

**Wiki Extraction Focus** · Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht? Prüfe, wann die alte Anleitung galt und wer die abweichende Adresse bestätigen muss.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-wiki.png" alt="Wiki Extraction Focus · Prozessschritt"><figcaption><p>Wiki Extraction Focus · Prozessschritt</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**E5 → erfordert → Adressprüfung**

```text
Der Ersatzversand beginnt mit der Prüfung der Lieferadresse gegen die Bestellung. Anschließend wird die Sendung vorbereitet.
Bei abweichender Lieferadresse vor dem Versand Rücksprache mit der Teamleitung halten. Diese Ausnahme wurde in der Einarbeitung ergänzt.
Zum Ersatzauftrag E5 wurde am Morgen eine neue Lieferadresse gemeldet. Die Bestellung enthält noch die bisherige Adresse.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Prozessschritt.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-extract.png" alt="Eigene Informationen extrahieren · Prozessschritt"><figcaption><p>Eigene Informationen extrahieren · Prozessschritt</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB07 A · Datenquelle

```text
CB07 A · Einarbeitung
Erstelle aus der gültigen Arbeitsanweisung die normalen Schritte.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB07 · Personal
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-A.png" alt="CB07 A · Datenquelle · Personal"><figcaption><p>CB07 A · Datenquelle · Personal</p></figcaption></figure>

### CB07 B · Prüfregel

```text
CB07 B · Einarbeitung
Finde in den Fallprotokollen die Merkmale, die eine Rückfrage ausgelöst haben.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB07 · Personal
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-B.png" alt="CB07 B · Prüfregel · Personal"><figcaption><p>CB07 B · Prüfregel · Personal</p></figcaption></figure>

### CB07 C · Gegenprüfung

```text
CB07 C · Einarbeitung
Prüfe, wann die alte Anleitung galt und wer die abweichende Adresse bestätigen muss. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB07 · Personal   @CB07 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-C.png" alt="CB07 C · Gegenprüfung · Personal"><figcaption><p>CB07 C · Gegenprüfung · Personal</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Arbeitsanweisung A1 erlaubt Ersatzversand nach Adressprüfung. Übergabe A2 verlangt bei abweichender Lieferadresse Rücksprache. Fall A3 nennt eine neue Lieferadresse.
Agent A · Erstelle aus der gültigen Arbeitsanweisung die normalen Schritte.
Agent B · Finde in den Fallprotokollen die Merkmale, die eine Rückfrage ausgelöst haben.
Warte auf beide. Verbinde die Ergebnisse über Prozessschritt. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-7.png" alt="Im Chat vor dem Absenden · Einarbeitung"><figcaption><p>Im Chat vor dem Absenden · Einarbeitung</p></figcaption></figure>

### CB07 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB07 D · Einarbeitung
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Prozessschritt. CB07 A, CB07 B, CB07 C. Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB07 · Personal   @CB07 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-D.png" alt="Hauptagent · Prozessschritt"><figcaption><p>Hauptagent · Prozessschritt</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB07 D · Prüfe Ersatzaufträge auf Adressänderungen und fehlende Rückmeldungen. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB07-task.png" alt="Wiederkehrende Prüfung · Personal"><figcaption><p>Wiederkehrende Prüfung · Personal</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welcher Schritt steht vor der Versandvorbereitung? | CB07-01.pdf · Der Ersatzversand beginnt mit der Prüfung der Lieferadresse gegen die Bestellung. Anschließend wird die Sendung vorbereitet. |
| 2. Wann ist die Teamleitung einzubeziehen? | CB07-02.pdf · Bei abweichender Lieferadresse vor dem Versand Rücksprache mit der Teamleitung halten. Diese Ausnahme wurde in der Einarbeitung ergänzt. |
| 3. Was unterscheidet den Fall vom Standardablauf? | CB07-03.pdf · Zum Ersatzauftrag E5 wurde am Morgen eine neue Lieferadresse gemeldet. Die Bestellung enthält noch die bisherige Adresse. |
| 4. Wer nimmt die Anfrage entgegen? | CB07-04.xlsx · Der Kundendienst nimmt die Anfrage entgegen. Das Versandteam bearbeitet die Übergabe an den Paketdienst. |
| 5. Wann wird die Ausnahme geübt? | CB07-05.docx · Am zweiten Arbeitstag übt die Vertretung zuerst einen Standardauftrag und danach einen Ausnahmefall. |
| 6. Wer prüft Abweichungen? | CB07-06.csv · Die Teamleitung prüft Abweichungen. Die Vertretung darf die Lieferung erst nach der dokumentierten Rückmeldung vorbereiten. |
| 7. Bei welchem Auftrag stimmten die Adressen überein? | CB07-07.pdf · Beim Ersatzauftrag E4 stimmten beide Adressen überein. Das Team konnte die Sendung regulär vorbereiten. |
| 8. Auf welcher Liste steht E5? | CB07-08.png · E5 wurde in die Warteliste für Adressklärung verschoben. Ein Versandetikett wurde nicht erzeugt. |
| 9. Unter welcher Rubrik steht die Lieferadresse? | CB07-09.md · Im neuen Formular steht die Adresse unter Lieferung. Die Rechnungsadresse wird getrennt angezeigt. |
| 10. Was prüft die Kollegin vor dem Ausdruck? | CB07-10.docx · Gerade bei eiligen Anfragen wird die Ausnahme leicht übersehen. Die erfahrene Kollegin vergleicht beide Adressen vor jedem Ausdruck. |
| 11. Wer gab die neue Adresse für E5 frei? | In den Übungsunterlagen nicht belegt. |
| 12. Welche Sendungsnummer erhielt E5? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB07-02.pdf · Geprüfte Übergabe A2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB07-11.pdf · Alte Checkliste · Bei eiligen Ersatzlieferungen sofort Etikett drucken. Historische Fassung vor der Einführung der Adressprüfung.

**Abweichung oder fehlender Beleg** · CB07-12.pdf · Offene Rückfrage · Die Bestätigung für E5 wurde angefordert. Es liegt noch keine Versandmeldung vor.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Arbeitsanweisung A1 erlaubt Ersatzversand nach Adressprüfung. Übergabe A2 verlangt bei abweichender Lieferadresse Rücksprache. Fall A3 nennt eine neue Lieferadresse.

Die neue Kollegin erkennt die Ausnahme und klärt die Adresse vor dem Versand. Die Teamleitung ergänzt die Arbeitsanweisung nach Prüfung.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Teamleitung

**Fallkennung** · Prozessschritt

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Korrekt erkannte Ausnahmen in einem Blindtest

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

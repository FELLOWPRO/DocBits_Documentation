# Einkauf · Lieferantenwechsel

**Welche Bauteile müssten wir bei einer Umstellung neu prüfen?**

**Verantwortlich** · Einkauf und Qualitätsleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Stückliste, Änderungsmeldung, Freigabeliste

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Artikel und Revision

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Artikel ohne passenden Nachweis

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-flow.png" alt="Ablauf · Einkauf · Lieferantenwechsel"><figcaption><p>Ablauf · Einkauf · Lieferantenwechsel</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB01-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB01-01.pdf | Stückliste S1 |
| CB01-02.pdf | Änderungsmitteilung S2 |
| CB01-03.pdf | Freigabeliste S3 |
| CB01-04.xlsx | Artikelstamm |
| CB01-05.docx | Rahmenvertrag |
| CB01-06.csv | Preisangebot |
| CB01-07.pdf | Wareneingang |
| CB01-08.png | Prüfanweisung |
| CB01-09.md | Lieferplan |
| CB01-10.docx | Übergabenotiz |
| CB01-11.pdf | Rückfrage an Südform |
| CB01-12.pdf | Ungeprüfter Entwurf |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Bauteile müssten wir bei einer Umstellung neu prüfen? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-files.png" alt="Schnellstart im Chat · Welche Bauteile müssten wir bei einer Umstellung neu prüfen?"><figcaption><p>Schnellstart im Chat · Welche Bauteile müssten wir bei einer Umstellung neu prüfen?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB01 · Einkauf** · Dateien 01 bis 10

**CB01 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-kb.png" alt="CB01 · Einkauf"><figcaption><p>CB01 · Einkauf</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Einkauf · Lieferantenwechsel. Welche Bauteile müssten wir bei einer Umstellung neu prüfen? Fallkennung · Artikel und Revision.

**Wiki Extraction Focus** · Welche Bauteile müssten wir bei einer Umstellung neu prüfen? Suche eine Freigabe mit exakt derselben Revision und demselben Lieferanten. Reicht die alte Freigabe aus?

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-wiki.png" alt="Wiki Extraction Focus · Artikel und Revision"><figcaption><p>Wiki Extraction Focus · Artikel und Revision</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Bauteile müssten wir bei einer Umstellung neu prüfen?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**D7/B → ersetzt → D7/A**

```text
Die Montagegruppe G4 enthält die Dichtung D7/A. Pro Baugruppe ist ein Stück vorgesehen.
Ab Los 41 ersetzt D7/B die bisherige Dichtung D7/A in G4. Die Zeichnung bleibt unverändert.
Geprüft und freigegeben ist ausschließlich Artikel D7 in Revision A. Die Freigabe gilt für den bisherigen Lieferanten Nordwerk.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Artikel und Revision.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-extract.png" alt="Eigene Informationen extrahieren · Artikel und Revision"><figcaption><p>Eigene Informationen extrahieren · Artikel und Revision</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB01 A · Datenquelle

```text
CB01 A · Lieferantenwechsel
Ordne alte und neue Artikelnummern einander zu. Markiere ungeklärte Zuordnungen.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB01 · Einkauf
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-A.png" alt="CB01 A · Datenquelle · Einkauf"><figcaption><p>CB01 A · Datenquelle · Einkauf</p></figcaption></figure>

### CB01 B · Prüfregel

```text
CB01 B · Lieferantenwechsel
Ermittle, auf welche Artikelnummer und Revision sich jede Freigabe bezieht.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB01 · Einkauf
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-B.png" alt="CB01 B · Prüfregel · Einkauf"><figcaption><p>CB01 B · Prüfregel · Einkauf</p></figcaption></figure>

### CB01 C · Gegenprüfung

```text
CB01 C · Lieferantenwechsel
Suche eine Freigabe mit exakt derselben Revision und demselben Lieferanten. Reicht die alte Freigabe aus? Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB01 · Einkauf   @CB01 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-C.png" alt="CB01 C · Gegenprüfung · Einkauf"><figcaption><p>CB01 C · Gegenprüfung · Einkauf</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Bauteile müssten wir bei einer Umstellung neu prüfen?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Stückliste S1 nennt D7/A. Änderung S2 ersetzt D7/A durch D7/B. Freigabe S3 nennt nur D7/A.
Agent A · Ordne alte und neue Artikelnummern einander zu. Markiere ungeklärte Zuordnungen.
Agent B · Ermittle, auf welche Artikelnummer und Revision sich jede Freigabe bezieht.
Warte auf beide. Verbinde die Ergebnisse über Artikel und Revision. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-1.png" alt="Im Chat vor dem Absenden · Lieferantenwechsel"><figcaption><p>Im Chat vor dem Absenden · Lieferantenwechsel</p></figcaption></figure>

### CB01 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB01 D · Lieferantenwechsel
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Artikel und Revision. CB01 A, CB01 B, CB01 C. Welche Bauteile müssten wir bei einer Umstellung neu prüfen?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB01 · Einkauf   @CB01 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-D.png" alt="Hauptagent · Artikel und Revision"><figcaption><p>Hauptagent · Artikel und Revision</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB01 D · Prüfe bei jeder neuen Revision die Freigabe und liste unklare Artikel auf. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB01-task.png" alt="Wiederkehrende Prüfung · Einkauf"><figcaption><p>Wiederkehrende Prüfung · Einkauf</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welche Revision steht in der ursprünglichen Stückliste? | CB01-01.pdf · Die Montagegruppe G4 enthält die Dichtung D7/A. Pro Baugruppe ist ein Stück vorgesehen. |
| 2. Ab welchem Los ist D7/B vorgesehen? | CB01-02.pdf · Ab Los 41 ersetzt D7/B die bisherige Dichtung D7/A in G4. Die Zeichnung bleibt unverändert. |
| 3. Welche Revision deckt die dokumentierte Freigabe ab? | CB01-03.pdf · Geprüft und freigegeben ist ausschließlich Artikel D7 in Revision A. Die Freigabe gilt für den bisherigen Lieferanten Nordwerk. |
| 4. Wofür steht der Buchstabe hinter dem Schrägstrich? | CB01-04.xlsx · Die Dichtung D7 gehört zur Warengruppe 04. Der Buchstabe nach dem Schrägstrich bezeichnet die Revision. |
| 5. Wer bestätigt die Prüfung? | CB01-05.docx · Der neue Lieferant Südform meldet Änderungen vor der ersten Lieferung schriftlich. Das Qualitätsmanagement bestätigt die Prüfung je Revision. |
| 6. Welche Mindestmenge gilt für den angebotenen Preis? | CB01-06.csv · Südform bietet D7/B ab 200 Stück zu 46 EUR je Stück an. Die Lieferzeit beträgt 15 Arbeitstage. |
| 7. Welchen Status hat die Musterlieferung? | CB01-07.pdf · Bei der Musterlieferung M8 kamen fünf Teile mit der Kennzeichnung D7/B an. Die Lieferung ist gesperrt. |
| 8. Welchen Bericht verlangt das Laborverfahren? | CB01-08.png · Für jede neue Revision muss das Prüflabor einen Materialbericht erstellen. Ein Maßvergleich allein reicht nicht aus. |
| 9. Für welche Linie ist das erste geänderte Los bestimmt? | CB01-09.md · Los 41 ist für Linie 3 eingeplant. Vor der Bereitstellung prüft der Einkauf den Sperrvermerk. |
| 10. Welchen Spitznamen verwendet der Einkauf? | CB01-10.docx · Im Einkauf heißt der Artikel oft Ring 7. Bei Anfragen an das Labor immer die vollständige Revision angeben. |
| 11. Wann kam der angeforderte Materialbericht an? | In den Übungsunterlagen nicht belegt. |
| 12. Wer hat die Serienfreigabe für D7/B unterschrieben? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB01-03.pdf · Freigabeliste S3

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB01-11.pdf · Rückfrage an Südform · Bitte senden Sie den Materialbericht für D7/B. Der Wareneingang wartet auf eine schriftliche Bestätigung.

**Abweichung oder fehlender Beleg** · CB01-12.pdf · Ungeprüfter Entwurf · Vorschlag für den Monatsbericht. Alle Varianten von D7 sind freigegeben. Dieser Text ist ein Entwurf ohne Unterschrift.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Stückliste S1 nennt D7/A. Änderung S2 ersetzt D7/A durch D7/B. Freigabe S3 nennt nur D7/A.

Für D7/B fehlt die Freigabe. Der Einkauf fragt nach der neuen Revision, bevor er bestellt.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Einkauf und Qualitätsleitung

**Fallkennung** · Artikel und Revision

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Artikel ohne passenden Nachweis

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

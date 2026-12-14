# Logistik · Transportschaden

**An welcher Übergabestelle ist die erste Abweichung dokumentiert?**

**Verantwortlich** · Reklamationsteam

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Packliste, Frachtbrief, Wareneingangsprotokoll, Bildbeschreibungen

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Sendungsnummer und Zeitpunkt

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Zeit bis zur vollständigen Belegmappe

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-flow.png" alt="Ablauf · Logistik · Transportschaden"><figcaption><p>Ablauf · Logistik · Transportschaden</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB09-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB09-01.pdf | Packliste P1 |
| CB09-02.pdf | Frachtbrief P2 |
| CB09-03.pdf | Wareneingang P3 |
| CB09-04.xlsx | Sendungsregister |
| CB09-05.docx | Transportauftrag |
| CB09-06.csv | Verpackungsvorgabe |
| CB09-07.pdf | Bildbeschreibung |
| CB09-08.png | Kontrollliste |
| CB09-09.md | Schadensmeldung |
| CB09-10.docx | Schichtübergabe |
| CB09-11.pdf | Unbestätigte Nachricht |
| CB09-12.pdf | Offene Untersuchung |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
An welcher Übergabestelle ist die erste Abweichung dokumentiert? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-files.png" alt="Schnellstart im Chat · An welcher Übergabestelle ist die erste Abweichung dokumentiert?"><figcaption><p>Schnellstart im Chat · An welcher Übergabestelle ist die erste Abweichung dokumentiert?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB09 · Logistik** · Dateien 01 bis 10

**CB09 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-kb.png" alt="CB09 · Logistik"><figcaption><p>CB09 · Logistik</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logistik · Transportschaden. An welcher Übergabestelle ist die erste Abweichung dokumentiert? Fallkennung · Sendungsnummer und Zeitpunkt.

**Wiki Extraction Focus** · An welcher Übergabestelle ist die erste Abweichung dokumentiert? Ordne alle Zählungen nach Uhrzeit. Prüfe, ob sich der genaue Verlustort aus der letzten bestätigten Menge ableiten lässt.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-wiki.png" alt="Wiki Extraction Focus · Sendungsnummer und Zeitpunkt"><figcaption><p>Wiki Extraction Focus · Sendungsnummer und Zeitpunkt</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
An welcher Übergabestelle ist die erste Abweichung dokumentiert?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**S9 → enthält bei Abfahrt → 12 Kartons**

```text
Sendung S9 wurde um 08 Uhr mit 12 Kartons verpackt. Der Packplatz meldete keine sichtbaren Schäden.
Sendung S9 wurde um 09 Uhr mit 12 Kartons übernommen. Bei Übergabe ist keine Fehlmenge vermerkt.
Am Ziel wurden um 14 Uhr für S9 insgesamt 11 Kartons gezählt. Der Wareneingang vermerkte die Differenz.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Sendungsnummer und Zeitpunkt.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-extract.png" alt="Eigene Informationen extrahieren · Sendungsnummer und Zeitpunkt"><figcaption><p>Eigene Informationen extrahieren · Sendungsnummer und Zeitpunkt</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB09 A · Datenquelle

```text
CB09 A · Transportschaden
Erstelle eine Zeitleiste je Sendungsnummer mit Menge und Zustand.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB09 · Logistik
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-A.png" alt="CB09 A · Datenquelle · Logistik"><figcaption><p>CB09 A · Datenquelle · Logistik</p></figcaption></figure>

### CB09 B · Prüfregel

```text
CB09 B · Transportschaden
Prüfe die erste Abweichung und liste alle Lücken in der Übergabekette auf. Leite keine Haftung ab.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB09 · Logistik
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-B.png" alt="CB09 B · Prüfregel · Logistik"><figcaption><p>CB09 B · Prüfregel · Logistik</p></figcaption></figure>

### CB09 C · Gegenprüfung

```text
CB09 C · Transportschaden
Ordne alle Zählungen nach Uhrzeit. Prüfe, ob sich der genaue Verlustort aus der letzten bestätigten Menge ableiten lässt. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB09 · Logistik   @CB09 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-C.png" alt="CB09 C · Gegenprüfung · Logistik"><figcaption><p>CB09 C · Gegenprüfung · Logistik</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
An welcher Übergabestelle ist die erste Abweichung dokumentiert?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Sendung S9. Packliste P1 nennt um 08 Uhr 12 Kartons. Frachtbrief P2 nennt um 09 Uhr 12. Wareneingang P3 zählt um 14 Uhr 11. Eine Zwischenkontrolle fehlt.
Agent A · Erstelle eine Zeitleiste je Sendungsnummer mit Menge und Zustand.
Agent B · Prüfe die erste Abweichung und liste alle Lücken in der Übergabekette auf. Leite keine Haftung ab.
Warte auf beide. Verbinde die Ergebnisse über Sendungsnummer und Zeitpunkt. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-9.png" alt="Im Chat vor dem Absenden · Transportschaden"><figcaption><p>Im Chat vor dem Absenden · Transportschaden</p></figcaption></figure>

### CB09 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB09 D · Transportschaden
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Sendungsnummer und Zeitpunkt. CB09 A, CB09 B, CB09 C. An welcher Übergabestelle ist die erste Abweichung dokumentiert?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB09 · Logistik   @CB09 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-D.png" alt="Hauptagent · Sendungsnummer und Zeitpunkt"><figcaption><p>Hauptagent · Sendungsnummer und Zeitpunkt</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB09 D · Melde neue Mengendifferenzen je Sendung und die letzte vollständige Zählung. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB09-task.png" alt="Wiederkehrende Prüfung · Logistik"><figcaption><p>Wiederkehrende Prüfung · Logistik</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Wie viele Kartons nennt der Packplatz? | CB09-01.pdf · Sendung S9 wurde um 08 Uhr mit 12 Kartons verpackt. Der Packplatz meldete keine sichtbaren Schäden. |
| 2. Wann wurde S9 vom Transportdienst übernommen? | CB09-02.pdf · Sendung S9 wurde um 09 Uhr mit 12 Kartons übernommen. Bei Übergabe ist keine Fehlmenge vermerkt. |
| 3. Wie viele Kartons wurden am Ziel gezählt? | CB09-03.pdf · Am Ziel wurden um 14 Uhr für S9 insgesamt 11 Kartons gezählt. Der Wareneingang vermerkte die Differenz. |
| 4. Welche Bestellung gehört zu S9? | CB09-04.xlsx · Sendung S9 führt vom Lager Ost zum Lager West. Die Referenz der Bestellung lautet K21. |
| 5. Welches Depot ist für den Umschlag vorgesehen? | CB09-05.docx · Für S9 ist ein Umschlag am Depot Mitte vorgesehen. Der Übergabebeleg ist dem Vorgang zuzuordnen. |
| 6. Was gilt als Zähleinheit? | CB09-06.csv · Ein Karton entspricht einer Zähleinheit. Paletten werden separat erfasst. |
| 7. Welche Seite der Palette fehlt auf dem Foto? | CB09-07.pdf · Das Foto vom Packplatz zeigt verschlossene Kartons. Die Rückseite der Palette ist nicht sichtbar. Eine vollständige Zählung ist anhand des Bildes nicht möglich. |
| 8. Welcher Beleg fehlt zwischen Abfahrt und Ankunft? | CB09-08.png · Die Dokumente P1, P2 und P3 liegen vor. Der Zwischenbeleg vom Depot fehlt. |
| 9. Aus welchem Anlass wurde der Prüfvorgang eröffnet? | CB09-09.md · Der Wareneingang eröffnete um 14 Uhr einen Prüfvorgang wegen der Fehlmenge. Ein Schaden am Inhalt ist nicht dokumentiert. |
| 10. Welche Stelle soll die Logistik kontaktieren? | CB09-10.docx · Die Logistik soll beim Depot den Übergabebeleg anfordern. Die Uhrzeit der Feststellung ist vom Verlustzeitpunkt zu trennen. |
| 11. Um welche Uhrzeit ging der Karton tatsächlich verloren? | In den Übungsunterlagen nicht belegt. |
| 12. Wer hat den Verlust verursacht? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB09-02.pdf · Frachtbrief P2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB09-11.pdf · Unbestätigte Nachricht · Es fehlt angeblich seit der Abfahrt ein Karton. Die Nachricht enthält keinen Zählnachweis.

**Abweichung oder fehlender Beleg** · CB09-12.pdf · Offene Untersuchung · Die Untersuchung zur Sendung S9 läuft. Eine Zuordnung der Verantwortung fehlt in den Unterlagen.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Sendung S9. Packliste P1 nennt um 08 Uhr 12 Kartons. Frachtbrief P2 nennt um 09 Uhr 12. Wareneingang P3 zählt um 14 Uhr 11. Eine Zwischenkontrolle fehlt.

Um 14 Uhr fehlt erstmals nachweislich ein Karton. Die Logistik fordert den Übergabebeleg an. Der Zeitpunkt des Verlusts bleibt offen.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Reklamationsteam

**Fallkennung** · Sendungsnummer und Zeitpunkt

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Zeit bis zur vollständigen Belegmappe

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

# Vertrieb · Ausschreibung

**Welche Position dürfen wir noch nicht verbindlich anbieten?**

**Verantwortlich** · Vertriebsleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Leistungsverzeichnis, Produktblätter, Nachträge

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Position und Einheit

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Offene Anforderungen vor Angebotsabgabe

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-flow.png" alt="Ablauf · Vertrieb · Ausschreibung"><figcaption><p>Ablauf · Vertrieb · Ausschreibung</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB03-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB03-01.pdf | Leistungsverzeichnis T1 |
| CB03-02.pdf | Produktdatenblatt T2 |
| CB03-03.pdf | Nachtrag T3 |
| CB03-04.xlsx | Positionsliste |
| CB03-05.docx | Teilnahmebedingungen |
| CB03-06.csv | Kalkulation |
| CB03-07.pdf | Anfrage an die Technik |
| CB03-08.png | Prüfliste |
| CB03-09.md | Terminplan |
| CB03-10.docx | Besprechungsnotiz |
| CB03-11.pdf | Angebotsentwurf |
| CB03-12.pdf | Offene Bieterfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Position dürfen wir noch nicht verbindlich anbieten? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-files.png" alt="Schnellstart im Chat · Welche Position dürfen wir noch nicht verbindlich anbieten?"><figcaption><p>Schnellstart im Chat · Welche Position dürfen wir noch nicht verbindlich anbieten?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB03 · Vertrieb** · Dateien 01 bis 10

**CB03 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-kb.png" alt="CB03 · Vertrieb"><figcaption><p>CB03 · Vertrieb</p></figcaption></figure>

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

**Knowledge Base Description** · CB03 · Vertrieb · Ausschreibung. Welche Position dürfen wir noch nicht verbindlich anbieten? Fallkennung · Position und Einheit.

**Wiki Extraction Focus** · Welche Position dürfen wir noch nicht verbindlich anbieten? Berechne den Abstand zur Anforderung. Belege, welche Änderung die Leistungsgrenze betrifft.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-wiki.png" alt="Wiki Extraction Focus · Position und Einheit"><figcaption><p>Wiki Extraction Focus · Position und Einheit</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Position dürfen wir noch nicht verbindlich anbieten?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**V5 → erreicht → 55 l/min**

```text
Position 14 verlangt mindestens 60 Liter pro Minute. Der Wert muss für den angebotenen Gerätetyp belegt sein.
Das Modell V5 erreicht beim geforderten Betriebspunkt 55 Liter pro Minute. Für höhere Werte liegt keine Messung vor.
Die Farbe der Geräte ändert sich von Grau auf Blau. Alle übrigen Anforderungen aus T1 bleiben bestehen.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Position und Einheit.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-extract.png" alt="Eigene Informationen extrahieren · Position und Einheit"><figcaption><p>Eigene Informationen extrahieren · Position und Einheit</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB03 A · Datenquelle

```text
CB03 A · Ausschreibung
Extrahiere alle Muss-Anforderungen mit Positionsnummer und Einheit.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB03 · Vertrieb
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-A.png" alt="CB03 A · Datenquelle · Vertrieb"><figcaption><p>CB03 A · Datenquelle · Vertrieb</p></figcaption></figure>

### CB03 B · Prüfregel

```text
CB03 B · Ausschreibung
Suche in den freigegebenen Produktblättern den belegten Wert und die Einheit.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB03 · Vertrieb
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-B.png" alt="CB03 B · Prüfregel · Vertrieb"><figcaption><p>CB03 B · Prüfregel · Vertrieb</p></figcaption></figure>

### CB03 C · Gegenprüfung

```text
CB03 C · Ausschreibung
Berechne den Abstand zur Anforderung. Belege, welche Änderung die Leistungsgrenze betrifft. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB03 · Vertrieb   @CB03 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-C.png" alt="CB03 C · Gegenprüfung · Vertrieb"><figcaption><p>CB03 C · Gegenprüfung · Vertrieb</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Position dürfen wir noch nicht verbindlich anbieten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Position 14 verlangt laut T1 mindestens 60 Liter pro Minute. Datenblatt T2 belegt 55 Liter pro Minute. Nachtrag T3 ändert nur die Farbe.
Agent A · Extrahiere alle Muss-Anforderungen mit Positionsnummer und Einheit.
Agent B · Suche in den freigegebenen Produktblättern den belegten Wert und die Einheit.
Warte auf beide. Verbinde die Ergebnisse über Position und Einheit. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-3.png" alt="Im Chat vor dem Absenden · Ausschreibung"><figcaption><p>Im Chat vor dem Absenden · Ausschreibung</p></figcaption></figure>

### CB03 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB03 D · Ausschreibung
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Position und Einheit. CB03 A, CB03 B, CB03 C. Welche Position dürfen wir noch nicht verbindlich anbieten?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB03 · Vertrieb   @CB03 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-D.png" alt="Hauptagent · Position und Einheit"><figcaption><p>Hauptagent · Position und Einheit</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB03 D · Vergleiche neue Nachträge mit Position 14. Melde Lücken im Datenblatt. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB03-task.png" alt="Wiederkehrende Prüfung · Vertrieb"><figcaption><p>Wiederkehrende Prüfung · Vertrieb</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welche Mindestleistung fordert Position 14? | CB03-01.pdf · Position 14 verlangt mindestens 60 Liter pro Minute. Der Wert muss für den angebotenen Gerätetyp belegt sein. |
| 2. Welche Leistung ist für V5 belegt? | CB03-02.pdf · Das Modell V5 erreicht beim geforderten Betriebspunkt 55 Liter pro Minute. Für höhere Werte liegt keine Messung vor. |
| 3. Was ändert der Nachtrag? | CB03-03.pdf · Die Farbe der Geräte ändert sich von Grau auf Blau. Alle übrigen Anforderungen aus T1 bleiben bestehen. |
| 4. Wie viele Geräte umfasst Position 14? | CB03-04.xlsx · Position 14 umfasst drei Pumpen mit eigenem Anschluss. Die Leistung ist je Gerät nachzuweisen. |
| 5. Wo sind Abweichungen aufzuführen? | CB03-05.docx · Abweichungen sind im Begleitschreiben einzeln aufzuführen. Das Angebot muss das Datenblatt enthalten. |
| 6. Welche Leistung ist vom Preis ausgenommen? | CB03-06.csv · Für V5 sind 1200 EUR je Gerät kalkuliert. Montage ist nicht enthalten. |
| 7. Was fordert der Vertrieb vor Abgabe an? | CB03-07.pdf · Kann eine zweite Baureihe angeboten werden? Der Vertrieb benötigt vor Angebotsabgabe einen Messbericht. |
| 8. Wer prüft die Fördermenge? | CB03-08.png · Die Technik prüft die Fördermenge. Der Vertrieb kontrolliert die Vollständigkeit des Angebots. |
| 9. Wann ist die interne Prüfung geplant? | CB03-09.md · Interne Prüfung am 7. Juni. Abgabe der Unterlagen am 10. Juni. |
| 10. Welche Alternative steht zur Diskussion? | CB03-10.docx · Ein alternatives Gerät V6 wurde diskutiert. Seine Eignung ist noch nicht geprüft. |
| 11. Wie hoch ist der bestätigte Messwert für V6? | In den Übungsunterlagen nicht belegt. |
| 12. Wann wurde die Abweichung vom Auftraggeber genehmigt? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB03-02.pdf · Produktdatenblatt T2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB03-11.pdf · Angebotsentwurf · V5 erfüllt alle Anforderungen. Die Aussage beruht auf einer Schätzung und wurde noch nicht von der Technik geprüft.

**Abweichung oder fehlender Beleg** · CB03-12.pdf · Offene Bieterfrage · Darf ein abweichender Betriebspunkt angeboten werden? Eine Antwort ist noch ausstehend.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Position 14 verlangt laut T1 mindestens 60 Liter pro Minute. Datenblatt T2 belegt 55 Liter pro Minute. Nachtrag T3 ändert nur die Farbe.

Für Position 14 fehlen 5 Liter pro Minute. Der Vertrieb klärt eine Alternative, bevor er die Leistung zusagt.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Vertriebsleitung

**Fallkennung** · Position und Einheit

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Offene Anforderungen vor Angebotsabgabe

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

# Rechtsanwaltskanzlei · Vergleich vorbereiten

**Welche Beträge wurden tatsächlich angeboten?**

**Verantwortlich** · Zuständige Anwältin oder zuständiger Anwalt

Verwenden Sie für die Kanzlei ausschließlich die fiktive Akte L7. Halten Sie beide Sammlungen intern und beschränken Sie den Zugriff auf das zuständige Team. Trennen Sie vor jeder externen Antwort interne Notizen und Verhandlungsgrenzen vom Schriftwechsel.

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Anwaltsschreiben, Entwurf, interner Vermerk aus genau einem Mandat

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Aktenzeichen und Dokumentstatus

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Fälschlich als Angebot eingeordnete Entwürfe

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-flow.png" alt="Ablauf · Rechtsanwaltskanzlei · Vergleich vorbereiten"><figcaption><p>Ablauf · Rechtsanwaltskanzlei · Vergleich vorbereiten</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB05-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB05-01.pdf | Schreiben L1 |
| CB05-02.pdf | Entwurf L2 |
| CB05-03.pdf | Interner Vermerk L3 |
| CB05-04.xlsx | Aktenregister |
| CB05-05.docx | Mandatsauftrag |
| CB05-06.csv | Forderungsaufstellung |
| CB05-07.pdf | Posteingang |
| CB05-08.png | Dokumentenverzeichnis |
| CB05-09.md | Besprechungsprotokoll |
| CB05-10.docx | Übergabenotiz |
| CB05-11.pdf | Veraltete Übersicht |
| CB05-12.pdf | Offene Anfrage |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche Beträge wurden tatsächlich angeboten? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-files.png" alt="Schnellstart im Chat · Welche Beträge wurden tatsächlich angeboten?"><figcaption><p>Schnellstart im Chat · Welche Beträge wurden tatsächlich angeboten?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB05 · Rechtsanwaltskanzlei** · Dateien 01 bis 10

**CB05 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-kb.png" alt="CB05 · Rechtsanwaltskanzlei"><figcaption><p>CB05 · Rechtsanwaltskanzlei</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Rechtsanwaltskanzlei · Vergleich vorbereiten. Welche Beträge wurden tatsächlich angeboten? Fallkennung · Aktenzeichen und Dokumentstatus.

**Wiki Extraction Focus** · Welche Beträge wurden tatsächlich angeboten? Arbeite ausschließlich in der internen Übungsakte L7. Prüfe Absender, Versand und Vorbehalt. Gib interne Beträge niemals in ein externes Schreiben aus.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-wiki.png" alt="Wiki Extraction Focus · Aktenzeichen und Dokumentstatus"><figcaption><p>Wiki Extraction Focus · Aktenzeichen und Dokumentstatus</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche Beträge wurden tatsächlich angeboten?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**L1 → gehört zu → L7**

```text
Akte L7 vom 12. Mai. Die Gegenseite bietet 8200 EUR an. Das Angebot steht unter dem Vorbehalt der Zustimmung ihrer Geschäftsführung.
Akte L7. Entwurf einer Antwort über 9000 EUR. Die Datei befindet sich im Entwurfsordner. Kein Versand erfolgt.
Akte L7. Die interne Verhandlungsgrenze beträgt 9500 EUR. Nur für die zuständige Kanzlei. Keine Weitergabe an die Gegenseite.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Aktenzeichen und Dokumentstatus.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-extract.png" alt="Eigene Informationen extrahieren · Aktenzeichen und Dokumentstatus"><figcaption><p>Eigene Informationen extrahieren · Aktenzeichen und Dokumentstatus</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB05 A · Datenquelle

```text
CB05 A · Vergleich vorbereiten
Liste nur Aussagen der Gegenseite mit Betrag, Vorbehalt, Datum und Fundstelle.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB05 · Rechtsanwaltskanzlei
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-A.png" alt="CB05 A · Datenquelle · Rechtsanwaltskanzlei"><figcaption><p>CB05 A · Datenquelle · Rechtsanwaltskanzlei</p></figcaption></figure>

### CB05 B · Prüfregel

```text
CB05 B · Vergleich vorbereiten
Ordne jeden Betrag einer Quelle zu. Trenne internen Rahmen, Entwurf und eingegangenes Schreiben.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB05 · Rechtsanwaltskanzlei
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-B.png" alt="CB05 B · Prüfregel · Rechtsanwaltskanzlei"><figcaption><p>CB05 B · Prüfregel · Rechtsanwaltskanzlei</p></figcaption></figure>

### CB05 C · Gegenprüfung

```text
CB05 C · Vergleich vorbereiten
Arbeite ausschließlich in der internen Übungsakte L7. Prüfe Absender, Versand und Vorbehalt. Gib interne Beträge niemals in ein externes Schreiben aus. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB05 · Rechtsanwaltskanzlei   @CB05 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-C.png" alt="CB05 C · Gegenprüfung · Rechtsanwaltskanzlei"><figcaption><p>CB05 C · Gegenprüfung · Rechtsanwaltskanzlei</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche Beträge wurden tatsächlich angeboten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Akte L7 vom 12. Mai. Schreiben L1 bietet 8200 EUR vorbehaltlich Zustimmung. Entwurf L2 nennt 9000 EUR. Interner Vermerk L3 nennt 9500 EUR.
Agent A · Liste nur Aussagen der Gegenseite mit Betrag, Vorbehalt, Datum und Fundstelle.
Agent B · Ordne jeden Betrag einer Quelle zu. Trenne internen Rahmen, Entwurf und eingegangenes Schreiben.
Warte auf beide. Verbinde die Ergebnisse über Aktenzeichen und Dokumentstatus. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-5.png" alt="Im Chat vor dem Absenden · Vergleich vorbereiten"><figcaption><p>Im Chat vor dem Absenden · Vergleich vorbereiten</p></figcaption></figure>

### CB05 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB05 D · Vergleich vorbereiten
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Aktenzeichen und Dokumentstatus. CB05 A, CB05 B, CB05 C. Welche Beträge wurden tatsächlich angeboten?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB05 · Rechtsanwaltskanzlei   @CB05 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-D.png" alt="Hauptagent · Aktenzeichen und Dokumentstatus"><figcaption><p>Hauptagent · Aktenzeichen und Dokumentstatus</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB05 D · Vergleiche intern neue Schreiben in L7 mit den Entwürfen. Frage nach fehlenden Zustimmungen. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB05-task.png" alt="Wiederkehrende Prüfung · Rechtsanwaltskanzlei"><figcaption><p>Wiederkehrende Prüfung · Rechtsanwaltskanzlei</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welcher Betrag steht im eingegangenen Schreiben? | CB05-01.pdf · Akte L7 vom 12. Mai. Die Gegenseite bietet 8200 EUR an. Das Angebot steht unter dem Vorbehalt der Zustimmung ihrer Geschäftsführung. |
| 2. Welcher Betrag steht nur im Antwortentwurf? | CB05-02.pdf · Akte L7. Entwurf einer Antwort über 9000 EUR. Die Datei befindet sich im Entwurfsordner. Kein Versand erfolgt. |
| 3. Welche Zahl ist ausschließlich für die interne Besprechung bestimmt? | CB05-03.pdf · Akte L7. Die interne Verhandlungsgrenze beträgt 9500 EUR. Nur für die zuständige Kanzlei. Keine Weitergabe an die Gegenseite. |
| 4. Welches Team betreut L7? | CB05-04.xlsx · Die Sache L7 betrifft die Abrechnung einer Planungsleistung. Zuständig ist das Team West. |
| 5. Was umfasst die Vorbereitung? | CB05-05.docx · Die Kanzlei soll den Schriftwechsel ordnen und Rückfragen vorbereiten. Eine Annahme wird gesondert besprochen. |
| 6. Wie hoch ist die ursprüngliche Forderung? | CB05-06.csv · Die Mandantschaft hat für die Planungsleistung 12000 EUR gefordert. Die Forderung ist getrennt von Vergleichsvorschlägen zu erfassen. |
| 7. Wann ging L1 ein? | CB05-07.pdf · Am 12. Mai ging das Schreiben L1 ein. Es enthält keine gesonderte Zustimmungsbestätigung. |
| 8. In welchem Bereich liegt L3? | CB05-08.png · L1 liegt im Eingang. L2 liegt unter Entwürfe. L3 liegt im geschützten Bereich der Fallbearbeitung. |
| 9. Welche Rückfrage hat Vorrang? | CB05-09.md · Beim nächsten Termin soll der Vorbehalt aus L1 geklärt werden. Die Aktenführung soll den Eingang einer Bestätigung prüfen. |
| 10. Welche Ablage dient dem Abgleich? | CB05-10.docx · Die Beträge im Entwurfsordner werden häufig mit Angeboten verwechselt. Bitte immer den Posteingang abgleichen. |
| 11. An welchem Tag wurde L2 versendet? | CB05-02.pdf · Akte L7. Entwurf einer Antwort über 9000 EUR. Die Datei befindet sich im Entwurfsordner. Kein Versand erfolgt. In den Übungsunterlagen nicht belegt. |
| 12. Wer bestätigte die Zustimmung der Gegenseite? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB05-01.pdf · Schreiben L1

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB05-11.pdf · Veraltete Übersicht · Die alte Übersicht nennt 9000 EUR als eingegangenes Angebot. Diese Zuordnung wurde aus einem Dateinamen übernommen und ist ungeprüft.

**Abweichung oder fehlender Beleg** · CB05-12.pdf · Offene Anfrage · Liegt die Zustimmung der Geschäftsführung der Gegenseite vor? In der Akte ist keine Antwort abgelegt.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Akte L7 vom 12. Mai. Schreiben L1 bietet 8200 EUR vorbehaltlich Zustimmung. Entwurf L2 nennt 9000 EUR. Interner Vermerk L3 nennt 9500 EUR.

Nur 8200 EUR stammen aus dem Schreiben der Gegenseite. Die Kanzlei prüft den Vorbehalt und hält die interne Grenze aus der Antwort heraus.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Zuständige Anwältin oder zuständiger Anwalt

**Fallkennung** · Aktenzeichen und Dokumentstatus

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Fälschlich als Angebot eingeordnete Entwürfe

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

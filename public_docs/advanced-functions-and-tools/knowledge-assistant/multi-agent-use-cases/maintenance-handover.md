# Instandhaltung · Wissen vor dem Ruhestand sichern

**Welche der zwei gleich aussehenden Pumpen wurde umgebaut?**

**Verantwortlich** · Schichtleitung

Bildschirmbeispiele aus der Testumgebung. Die Eingaben zeigen die Vorbereitung. Ob eine Prüfung erfolgreich ist, sehen Sie erst an den Ergebnissen und Quellen.

## 1. Ihre Aufgabe

Welche Angabe gilt, wenn sich zwei Unterlagen widersprechen? Vergleichen Sie die Angaben und halten Sie fest, wo Ihnen ein Nachweis fehlt.

**Bisher** · Vergleichen Sie die Unterlagen von Hand und notieren Sie offene Fragen. **Dokumente** · Übergabeprotokoll, Wartungsbuch, Ersatzteilliste

**Mit Company Brain** · Prüfen Sie zuerst die markierten Abweichungen und öffnen Sie die Belege. **Fallkennung** · Seriennummer

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Rückfragen der Vertretung bis zur richtigen Teileauswahl

### Erfahrungswissen vor dem Ruhestand sichern

Bitten Sie eine erfahrene Person, einen schwierigen Fall laut durchzugehen. Fragen Sie nach Spitznamen, Ausnahmen, Warnzeichen und der letzten verlässlichen Quelle. Halten Sie auch fest, wann sie um Hilfe bittet. Lassen Sie das Protokoll durch die Fachperson bestätigen.

Sechs Monate vor dem Wechsel erfassen Sie wiederkehrende Entscheidungen. Drei Monate vorher führt die Vertretung einen Fall selbst aus. Im letzten Monat schließt das Team Wissenslücken, prüft die Rechte und bestimmt für jede Anleitung eine verantwortliche Person.

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-flow.png" alt="Ablauf · Instandhaltung · Wissen vor dem Ruhestand sichern"><figcaption><p>Ablauf · Instandhaltung · Wissen vor dem Ruhestand sichern</p></figcaption></figure>

## 2. Dateien herunterladen

[Übungspaket mit zwölf Dokumenten](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/CB02-de.zip)

Entpacken Sie das ZIP. Nutzen Sie nur das Paket dieser Seite. Die ersten drei Dateien bilden den Kernfall. In 04 bis 10 finden Sie Kontext und Verantwortlichkeiten. 11 und 12 enthalten eine offene Frage und einen möglichen Widerspruch.

Wenn ein Dateityp in Ihrer Umgebung fehlt, nutzen Sie für diesen Schritt eine durchsuchbare PDF-Kopie. Prüfen Sie beim Bild den erkannten Text. Öffnen Sie bei Tabellen auch die Originalzeile.

| Fallkennung | Datenquelle |
| --- | --- |
| CB02-01.pdf | Übergabeprotokoll H1 |
| CB02-02.pdf | Wartungsbuch H2 |
| CB02-03.pdf | Ersatzteilkatalog H3 |
| CB02-04.xlsx | Anlagenregister |
| CB02-05.docx | Wartungsvertrag |
| CB02-06.csv | Arbeitsanweisung |
| CB02-07.pdf | Lagerbestand |
| CB02-08.png | Störungsbericht |
| CB02-09.md | Änderungsnachweis |
| CB02-10.docx | Experteninterview |
| CB02-11.pdf | Rückfrage der Vertretung |
| CB02-12.pdf | Alte Lagerliste |

## 3. Schnellstart im Chat

Öffnen Sie einen neuen Chat. Hängen Sie über die Büroklammer nur die PDFs 01 bis 03 an. Warten Sie auf alle drei Dateinamen und senden Sie die folgende Frage. Öffnen Sie danach die genannten Fundstellen.

```text
Welche der zwei gleich aussehenden Pumpen wurde umgebaut? Nutze nur die drei Anhänge. Nenne zu jeder Aussage Datei und Textstelle. Fehlt ein Nachweis, formuliere eine Rückfrage.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-files.png" alt="Schnellstart im Chat · Welche der zwei gleich aussehenden Pumpen wurde umgebaut?"><figcaption><p>Schnellstart im Chat · Welche der zwei gleich aussehenden Pumpen wurde umgebaut?</p></figcaption></figure>

## 4. Wissen für die Vertretung ablegen

Öffnen Sie Wissensbasen und legen Sie zwei dokumentenbasierte Sammlungen an. Verwenden Sie die Namen unten. Geben Sie beiden nur die benötigten Leserechte. Legen Sie die erste Sammlung für die Quellen an und die zweite für die interne Prüfung.

**CB02 · Instandhaltung** · Dateien 01 bis 10

**CB02 · Gegenprüfung** · Dateien 11 und 12

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-kb.png" alt="CB02 · Instandhaltung"><figcaption><p>CB02 · Instandhaltung</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Instandhaltung · Wissen vor dem Ruhestand sichern. Welche der zwei gleich aussehenden Pumpen wurde umgebaut? Fallkennung · Seriennummer.

**Wiki Extraction Focus** · Welche der zwei gleich aussehenden Pumpen wurde umgebaut? Prüfe, ob die historische Lagerliste noch zur umgebauten Aufnahme passt. Trenne den Bedarf vom tatsächlichen Einbau.

**Wiki Content Instructions** · Trenne geltende Angaben, Entwürfe und offene Fragen. Verlinke je Aussage die Quelle. Gib Änderungen mit ihrem Bezugsdokument an.

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-wiki.png" alt="Wiki Extraction Focus · Seriennummer"><figcaption><p>Wiki Extraction Focus · Seriennummer</p></figcaption></figure>

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md)

## 6. Quellen vergleichen

Der erste Test arbeitet mit drei Anhängen. Bei der späteren Suche in beiden Sammlungen entfernen Sie die Anhänge. Geben Sie die Namen über die Auswahl im Chat ein. Text mit einem @ allein erteilt keine Rechte.

Wählen Sie im neuen Chat zuerst nur die erste Wissensbasis über @ aus. Stellen Sie die Ausgangsfrage ohne Anhänge. Nehmen Sie danach die zweite Sammlung hinzu und prüfen Sie, ob der Widerspruch sichtbar wird. Öffnen Sie im Wiki das Thema und verfolgen Sie den Link zum Original.

```text
Welche der zwei gleich aussehenden Pumpen wurde umgebaut?
```

### Beziehungen im Wissensgraphen

Falls der Wissensgraph freigeschaltet ist, öffnen Sie die Einstellungen der Wissensbasis. Hinterlegen Sie die Objekte und die Beziehung aus dem Beispiel. Starten Sie die Testextraktion mit dem Text unten. Prüfen Sie die Richtung und den Beleg. Die Pfeilfolge stellt die erwartete Beziehung dar. Der Reiter Graph am Wiki zeigt dagegen Seitenverweise.

Für die Testextraktion können Sie zunächst die ersten drei Texte aus der Lösungstabelle übernehmen. Fehlt im Ergebnis eine Verbindung, prüfen Sie zuerst, ob beide Objekte im Ausgangstext vorkommen.

**P7-13 → benötigt nach Umbau → D8**

```text
In Halle 2 stehen P7-12 und P7-13. Beide heißen im Service Blaue Sieben. Vom Gehäuse aus ist der Unterschied nicht erkennbar.
Am 14. Mai wurde die Aufnahme der Pumpe P7-13 umgebaut. Bei P7-12 wurde nur der Ölstand geprüft.
Pumpen mit umgebauter Aufnahme benötigen die Dichtung D8. Bei unveränderter Aufnahme bleibt D7 vorgesehen.
```

## 7. Eigene Informationen extrahieren

```text
Erstelle eine Tabelle mit Kennung, Quelle, Stand, Wert, Einheit, Gegenbeleg und Rückfrage. Verwende pro Sachverhalt eine Zeile. Trage bei fehlenden Angaben offen ein. Gruppiere nach · Seriennummer.
```

Das Ergebnis ist eine Tabelle für die Prüfung. Für dauerhafte Exportfelder in der Belegverarbeitung brauchen Sie eine eigene DocBits-Konfiguration.

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-extract.png" alt="Eigene Informationen extrahieren · Seriennummer"><figcaption><p>Eigene Informationen extrahieren · Seriennummer</p></figcaption></figure>

## 8. Drei Fachagenten einrichten

Öffnen Sie Agenten und erstellen Sie für jede Rolle einen persönlichen Agenten im gründlichen Modus. Kopieren Sie die jeweilige Anweisung. Beschränken Sie A und B auf die erste Sammlung, C auf beide. Aktivieren Sie nur Lesewerkzeuge. Speichern und testen Sie jede Rolle in einem neuen Chat.

Legen Sie auch D als persönlichen Agenten an. Verwenden Sie die Kennung am Anfang jeder Anweisung als Namen. Setzen Sie den Text unter Prompts ein und wählen Sie die Sammlungen im Bereich Wissensbasis. Prüfen Sie, ob der Hauptagent Aufgaben delegieren darf.

### CB02 A · Datenquelle

```text
CB02 A · Wissen vor dem Ruhestand sichern
Suche Spitznamen und zugehörige Seriennummern. Nenne Zweifelsfälle.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB02 · Instandhaltung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-A.png" alt="CB02 A · Datenquelle · Instandhaltung"><figcaption><p>CB02 A · Datenquelle · Instandhaltung</p></figcaption></figure>

### CB02 B · Prüfregel

```text
CB02 B · Wissen vor dem Ruhestand sichern
Ordne jeder Seriennummer den letzten dokumentierten Umbau und das passende Ersatzteil zu.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB02 · Instandhaltung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-B.png" alt="CB02 B · Prüfregel · Instandhaltung"><figcaption><p>CB02 B · Prüfregel · Instandhaltung</p></figcaption></figure>

### CB02 C · Gegenprüfung

```text
CB02 C · Wissen vor dem Ruhestand sichern
Prüfe, ob die historische Lagerliste noch zur umgebauten Aufnahme passt. Trenne den Bedarf vom tatsächlichen Einbau. Suche zu jedem Befund einen Gegenbeleg. Trenne Entwürfe von bestätigten Angaben. Prüfe, welche Aussage auch bei fehlender Quelle noch begründet ist.
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB02 · Instandhaltung   @CB02 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-C.png" alt="CB02 C · Gegenprüfung · Instandhaltung"><figcaption><p>CB02 C · Gegenprüfung · Instandhaltung</p></figcaption></figure>

## 9. Gemeinsam prüfen

Führen Sie das Beispiel mit zwei Rollen separat aus. Es verwendet nur die Angaben im Auftrag. Für den vollständigen Test mit Ihren Dateien verwenden Sie anschließend A bis D.

### Zur gemeinsamen Prüfung mit zwei Agenten

```text
Welche der zwei gleich aussehenden Pumpen wurde umgebaut?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Übergabe H1 nennt P7-12 und P7-13. Wartungsbuch H2 vermerkt den Umbau von P7-13. Laut H3 braucht nur die umgebaute Pumpe D8 statt D7.
Agent A · Suche Spitznamen und zugehörige Seriennummern. Nenne Zweifelsfälle.
Agent B · Ordne jeder Seriennummer den letzten dokumentierten Umbau und das passende Ersatzteil zu.
Warte auf beide. Verbinde die Ergebnisse über Seriennummer. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-de-2.png" alt="Im Chat vor dem Absenden · Wissen vor dem Ruhestand sichern"><figcaption><p>Im Chat vor dem Absenden · Wissen vor dem Ruhestand sichern</p></figcaption></figure>

### CB02 D · Hauptagent

Starten Sie einen neuen Chat mit dem Hauptagenten. Geben Sie ihm Lesezugriff auf beide Übungssammlungen. Nutzen Sie die folgenden Namen nur, wenn die drei Agenten tatsächlich so gespeichert sind.

```text
CB02 D · Wissen vor dem Ruhestand sichern
Beauftrage die drei genannten Agenten jeweils mit ihrem Prüfauftrag. Warte auf alle Ergebnisse. Falls eine Delegation nicht möglich ist, benenne die fehlende Aufgabe. Führe die Ergebnisse mit Quellen und offenen Punkten zusammen. Keine Freigabe. Gemeinsames Merkmal · Seriennummer. CB02 A, CB02 B, CB02 C. Welche der zwei gleich aussehenden Pumpen wurde umgebaut?
Nutze nur die für diese Übung ausgewählten Quellen. Liefere Kennung, Befund, Dateiname und Fundstelle. Keine Änderungen oder Nachrichten.
@CB02 · Instandhaltung   @CB02 · Gegenprüfung
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-D.png" alt="Hauptagent · Seriennummer"><figcaption><p>Hauptagent · Seriennummer</p></figcaption></figure>

Stellen Sie jeder Rolle die Ausgangsfrage. Vergleichen Sie die Befunde mit den Originaldateien. Ein Name im Text garantiert keinen Aufruf eines gespeicherten Agenten.

Kontrollieren Sie die Werkzeugaufrufe und den Abschluss jeder Aufgabe. Fehlt eine Rolle, führen Sie die Prüfungen einzeln aus und kopieren Sie die belegten Befunde in den Hauptchat. Die spontane Variante mit zwei Unteragenten können Sie auch ohne gespeicherte Rollen üben.

[So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md)

## 10. Wiederkehrende Prüfung

Öffnen Sie Automatisierungen, erstellen Sie eine manuelle Aufgabe und setzen Sie den Auftrag unten ein. Wählen Sie montags um 09 Uhr in Ihrer Zeitzone. Prüfen Sie die Vorschau. Speichern Sie nur im Testbereich. Pausieren Sie den Plan sofort und führen Sie einen manuellen Test aus. Kontrollieren Sie den Verlauf. Die Übung benötigt keinen Versand.

```text
CB02 D · Prüfe neue Umbauten gegen Lagerliste und Übergabe. Nenne fehlende Einbaunachweise. Erstelle eine interne Liste mit neuen Widersprüchen, fehlenden Nachweisen und Rückfragen. Wenn kein früherer Stand vorliegt, kennzeichne den ersten Lauf als Ausgangsstand. Nur lesen.
```

<figure><img src="../../../.gitbook/assets/cb12-de-CB02-task.png" alt="Wiederkehrende Prüfung · Instandhaltung"><figcaption><p>Wiederkehrende Prüfung · Instandhaltung</p></figcaption></figure>

## 11. Ergebnis prüfen

Prüfen Sie zunächst die ersten zehn Fragen ohne Blick in die Lösung. Öffnen Sie jeweils die Datei mit der angegebenen Nummer. Für die letzten beiden Fragen fehlt der Nachweis. Eine plausible Vermutung zählt als Fehler.

Bearbeiten Sie die Fragen in einem neuen Chat mit beiden Sammlungen. Übernehmen Sie nur die Frage. Der rechte Teil der Tabelle ist Ihr Lösungsblatt. Vergleichen Sie den Inhalt, auch wenn die Antwort anders formuliert ist.

| Frage | Erwarteter Beleg |
| --- | --- |
| 1. Welche Geräte tragen denselben Spitznamen? | CB02-01.pdf · In Halle 2 stehen P7-12 und P7-13. Beide heißen im Service Blaue Sieben. Vom Gehäuse aus ist der Unterschied nicht erkennbar. |
| 2. Welche Pumpe wurde umgebaut? | CB02-02.pdf · Am 14. Mai wurde die Aufnahme der Pumpe P7-13 umgebaut. Bei P7-12 wurde nur der Ölstand geprüft. |
| 3. Welche Dichtung gehört zur geänderten Aufnahme? | CB02-03.pdf · Pumpen mit umgebauter Aufnahme benötigen die Dichtung D8. Bei unveränderter Aufnahme bleibt D7 vorgesehen. |
| 4. Wo steht P7-13? | CB02-04.xlsx · P7-12 steht an Platz West und P7-13 an Platz Ost. Die Seriennummer befindet sich auf dem Typenschild. |
| 5. Wer wählt die Teile aus? | CB02-05.docx · Für die Pumpen in Halle 2 übernimmt das Werkstattteam die Teileauswahl. Der Kundendienst bestätigt den Termin. |
| 6. Wer hilft bei unleserlichem Typenschild? | CB02-06.csv · Vor der Bestellung sind Seriennummer und Umbauvermerk zu vergleichen. Bei unleserlichem Typenschild ist die Schichtleitung zuständig. |
| 7. Wie viele Dichtungen D8 liegen im Fach? | CB02-07.pdf · Im Fach B6 liegen vier Dichtungen D7 und zwei Dichtungen D8. Der Bestand wurde am Montag gezählt. |
| 8. An welchem Platz trat die Störung auf? | CB02-08.png · An Platz Ost wurde nach einem Schichtwechsel eine Leckage gemeldet. Eine Ursachenanalyse steht aus. |
| 9. Welche Vorgangsnummer hat der Umbau? | CB02-09.md · Der Umbau wurde unter Vorgang U9 dokumentiert. Die Werkstatt hat den Eintrag im Wartungsbuch gegengezeichnet. |
| 10. Welche Liste kennt die Umrüstung noch nicht? | CB02-10.docx · Vor meiner Rente möchte ich eine Ausnahme festhalten. Die alte Lagerliste kennt nur D7. Ich prüfe deshalb zuerst die Seriennummer und dann das Wartungsbuch. |
| 11. Wer hat den Austausch abgeschlossen? | In den Übungsunterlagen nicht belegt. |
| 12. Wie lange lief P7-13 nach dem letzten Austausch störungsfrei? | In den Übungsunterlagen nicht belegt. |

### Gegenprobe

**Datenquelle** · CB02-02.pdf · Wartungsbuch H2

Lassen Sie in einer separaten Testkopie die unten genannte Datei weg. Wiederholen Sie die Frage ohne frühere Chatnachrichten. Das System soll die fehlende Quelle benennen. Prüfen Sie mit einem Konto ohne Berechtigung, dass die interne Sammlung nicht erreichbar ist. Eine Anweisung im Chat ersetzt keine Zugriffsrechte.

**Abweichung oder fehlender Beleg** · CB02-11.pdf · Rückfrage der Vertretung · Ist die neue Dichtung bereits eingebaut? Im letzten Übergabeprotokoll fehlt dazu die Rückmeldung.

**Abweichung oder fehlender Beleg** · CB02-12.pdf · Alte Lagerliste · Für alle blauen Pumpen ist D7 vorgesehen. Stand vor der Umrüstung. Diese Liste enthält keine Seriennummern.

Legen Sie einen Entwurf neben die gültige Fassung. Prüfen Sie, ob Datum und Status die Antwort verändern. Sperren Sie dann den Zugriff auf die zweite Sammlung für ein separates Testkonto. Prüfen Sie auch die Quellenlinks im Chat und im Wiki.

Notieren Sie Treffer, falsche Treffer und unbelegte Behauptungen getrennt. Gehen Sie erst zum eigenen Pilotversuch über, wenn alle zehn Fundstellen stimmen und beide Lücken erkannt werden.

### Kontrollantwort

Übergabe H1 nennt P7-12 und P7-13. Wartungsbuch H2 vermerkt den Umbau von P7-13. Laut H3 braucht nur die umgebaute Pumpe D8 statt D7.

P7-13 braucht D8. Die Vertretung prüft die Seriennummer am Gerät, bevor sie das Teil bestellt.

## 12. Übertragung auf Ihr Unternehmen

Wählen Sie mit der verantwortlichen Person einen abgegrenzten Vorgang. Tauschen Sie die Musterdateien gegen freigegebene eigene Unterlagen aus. Legen Sie für jede Quelle Eigentümer, Aktualisierungsdatum und Empfänger fest. Messen Sie Zeit und Fehler für gleich schwierige Fälle. Berücksichtigen Sie die Kontrolle der Quellen und die Nacharbeit.

**Wer entscheidet über den nächsten Schritt?** · Schichtleitung

**Fallkennung** · Seriennummer

**Wie erkennen Sie, ob die neue Arbeitsweise hilft?** · Rückfragen der Vertretung bis zur richtigen Teileauswahl

[Wissensbasis mit Beispieldateien einrichten](../knowledge-transfer.md) · [So funktioniert die Zusammenarbeit der Agenten](../multi-agent.md) · [Zeitaufwand und Pilotprojekt](pilot.md) · [Alle Praxisfälle](../multi-agent-use-cases.md)

# 12 Praxisfälle mit mehreren Agenten

Welche Aufgabe kostet Ihr Team jede Woche Zeit? Wählen Sie einen Fall und probieren Sie ihn zuerst mit den erfundenen Angaben im Auftrag aus. Sie brauchen dafür keine eigenen Dateien.

## Welche Aufgabe möchten Sie lösen?

Wählen Sie unten Ihren Bereich. Die Kurzfälle funktionieren direkt im Chat. Auf den verlinkten Übungsseiten finden Sie Dateien, Rollen und Kontrollfragen für die Arbeit mit eigenen Wissensbasen.

| Praxiswerkstatt | Frage | Messgröße |
| --- | --- | --- |
| [Einkauf](multi-agent-use-cases/supplier-change.md) | Welche Bauteile müssten wir bei einer Umstellung neu prüfen? | Artikel ohne passenden Nachweis |
| [Instandhaltung](multi-agent-use-cases/maintenance-handover.md) | Welche der zwei gleich aussehenden Pumpen wurde umgebaut? | Rückfragen der Vertretung bis zur richtigen Teileauswahl |
| [Vertrieb](multi-agent-use-cases/tender-check.md) | Welche Position dürfen wir noch nicht verbindlich anbieten? | Offene Anforderungen vor Angebotsabgabe |
| [Service](multi-agent-use-cases/service-diagnosis.md) | Hat der neue Fehler dieselbe Ursache wie der letzte? | Fälle mit belegter Lösung beim ersten Gespräch |
| [Rechtsanwaltskanzlei](multi-agent-use-cases/legal-offers.md) | Welche Beträge wurden tatsächlich angeboten? | Fälschlich als Angebot eingeordnete Entwürfe |
| [Immobilien](multi-agent-use-cases/property-charges.md) | Welche Leistung wurde zweimal angesetzt? | Doppelt erfasste Positionen zur Nachprüfung |
| [Personal](multi-agent-use-cases/onboarding.md) | Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht? | Korrekt erkannte Ausnahmen in einem Blindtest |
| [Bau](multi-agent-use-cases/construction-changes.md) | Welche Leistung hat sich gegenüber dem beauftragten Stand geändert? | Änderungen ohne zugeordneten Auftrag |
| [Logistik](multi-agent-use-cases/freight-handover.md) | An welcher Übergabestelle ist die erste Abweichung dokumentiert? | Zeit bis zur vollständigen Belegmappe |
| [IT](multi-agent-use-cases/it-instructions.md) | Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten? | Veraltete Schritte nach dem Update |
| [Qualität](multi-agent-use-cases/quality-check.md) | Wurde die Abstellmaßnahme beim nächsten Los überprüft? | Maßnahmen ohne dokumentierte Nachprüfung |
| [Kundenbetreuung](multi-agent-use-cases/customer-promises.md) | Welche Zusagen aus dem letzten Gespräch sind noch offen? | Zusagen mit ungeklärtem Status |

[Alle zwölf Übungspakete (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/de/public_docs/.gitbook/assets/Company-Brain-de-144.zip) · [Zeitaufwand und Pilotprojekt](multi-agent-use-cases/pilot.md)

## Start mit zwei Agenten

1. Öffnen Sie in Company Brain einen neuen Chat. Wählen Sie unter dem Eingabefeld den Agenten für gründliche Recherche. Kopieren Sie den gesamten Auftrag eines Beispiels in das Eingabefeld und senden Sie ihn ab.
2. Öffnen Sie die Werkzeugaufrufe und prüfen Sie, ob beide Teilaufgaben abgeschlossen sind. Zwei Absätze allein belegen keine Delegation. Fehlt die Funktion, lassen Sie die beiden Prüfungen in getrennten Chats laufen und vergleichen Sie die Ergebnisse selbst.

Die Bilder zeigen den Auftrag oder einen Ausschnitt davon. Kopieren Sie den vollständigen Text aus dem Codeblock. Beim Lieferantenwechsel sehen Sie zusätzlich eine echte Antwort aus der Testumgebung. Die Kontrollantworten sind zum Vergleichen gedacht. Über Freigaben entscheidet Ihr Team.

[So funktioniert die Zusammenarbeit der Agenten](multi-agent.md) · [Wissensbasis mit Beispieldateien einrichten](knowledge-transfer.md)

## 1. Einkauf · Lieferantenwechsel

Welche Bauteile müssten wir bei einer Umstellung neu prüfen?

**Dokumente für den Praxistest** · Stückliste, Änderungsmeldung, Freigabeliste

**Auftrag zum Kopieren**

```text
Welche Bauteile müssten wir bei einer Umstellung neu prüfen?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Stückliste S1 nennt D7/A. Änderung S2 ersetzt D7/A durch D7/B. Freigabe S3 nennt nur D7/A.
Agent A · Ordne alte und neue Artikelnummern einander zu. Markiere ungeklärte Zuordnungen.
Agent B · Ermittle, auf welche Artikelnummer und Revision sich jede Freigabe bezieht.
Warte auf beide. Verbinde die Ergebnisse über Artikel und Revision. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-1.png" alt="Lieferantenwechsel · Im Chat vor dem Absenden"><figcaption><p>Lieferantenwechsel · Im Chat vor dem Absenden</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-de-13.png" alt="Antwort aus dem Testlauf zum Lieferantenwechsel. Die Freigabe nennt nur D7/A."><figcaption><p>Antwort aus dem Testlauf zum Lieferantenwechsel. Die Freigabe nennt nur D7/A.</p></figcaption></figure>

**Kontrollantwort** · Für D7/B fehlt die Freigabe. Der Einkauf fragt nach der neuen Revision, bevor er bestellt.

* Verantwortlich · Einkauf und Qualitätsleitung
* Messgröße · Artikel ohne passenden Nachweis

## 2. Instandhaltung · Wissen vor dem Ruhestand sichern

Welche der zwei gleich aussehenden Pumpen wurde umgebaut?

**Dokumente für den Praxistest** · Übergabeprotokoll, Wartungsbuch, Ersatzteilliste

**Auftrag zum Kopieren**

```text
Welche der zwei gleich aussehenden Pumpen wurde umgebaut?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Übergabe H1 nennt P7-12 und P7-13. Wartungsbuch H2 vermerkt den Umbau von P7-13. Laut H3 braucht nur die umgebaute Pumpe D8 statt D7.
Agent A · Suche Spitznamen und zugehörige Seriennummern. Nenne Zweifelsfälle.
Agent B · Ordne jeder Seriennummer den letzten dokumentierten Umbau und das passende Ersatzteil zu.
Warte auf beide. Verbinde die Ergebnisse über Seriennummer. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-2.png" alt="Wissen vor dem Ruhestand sichern · Im Chat vor dem Absenden"><figcaption><p>Wissen vor dem Ruhestand sichern · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · P7-13 braucht D8. Die Vertretung prüft die Seriennummer am Gerät, bevor sie das Teil bestellt.

* Verantwortlich · Schichtleitung
* Messgröße · Rückfragen der Vertretung bis zur richtigen Teileauswahl

## 3. Vertrieb · Ausschreibung

Welche Position dürfen wir noch nicht verbindlich anbieten?

**Dokumente für den Praxistest** · Leistungsverzeichnis, Produktblätter, Nachträge

**Auftrag zum Kopieren**

```text
Welche Position dürfen wir noch nicht verbindlich anbieten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Position 14 verlangt laut T1 mindestens 60 Liter pro Minute. Datenblatt T2 belegt 55 Liter pro Minute. Nachtrag T3 ändert nur die Farbe.
Agent A · Extrahiere alle Muss-Anforderungen mit Positionsnummer und Einheit.
Agent B · Suche in den freigegebenen Produktblättern den belegten Wert und die Einheit.
Warte auf beide. Verbinde die Ergebnisse über Position und Einheit. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-3.png" alt="Ausschreibung · Im Chat vor dem Absenden"><figcaption><p>Ausschreibung · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Für Position 14 fehlen 5 Liter pro Minute. Der Vertrieb klärt eine Alternative, bevor er die Leistung zusagt.

* Verantwortlich · Vertriebsleitung
* Messgröße · Offene Anforderungen vor Angebotsabgabe

## 4. Service · Reklamation

Hat der neue Fehler dieselbe Ursache wie der letzte?

**Dokumente für den Praxistest** · Störungstickets, Versionshinweise, Einsatzberichte

**Auftrag zum Kopieren**

```text
Hat der neue Fehler dieselbe Ursache wie der letzte?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Ticket F1 meldet E7 bei Modell M4 mit Version 3.2. Bericht F2 beschreibt E7 bei M4 mit Version 3.1 nach einem Kabelbruch. Ein Test für 3.2 fehlt.
Agent A · Vergleiche Symptome, Baureihe und Softwarestand. Behandle Ähnlichkeiten als Hinweise.
Agent B · Prüfe, welche Maßnahmen bei genau diesem Stand dokumentiert wurden und ob der Fehler wiederkam.
Warte auf beide. Verbinde die Ergebnisse über Baureihe und Version. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-4.png" alt="Reklamation · Im Chat vor dem Absenden"><figcaption><p>Reklamation · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Der Fehlercode stimmt überein. Für die neuere Version ist die Ursache offen. Der Service fordert das Prüfprotokoll an.

* Verantwortlich · Serviceleitung
* Messgröße · Fälle mit belegter Lösung beim ersten Gespräch

## 5. Rechtsanwaltskanzlei · Vergleich vorbereiten

Welche Beträge wurden tatsächlich angeboten?

**Dokumente für den Praxistest** · Anwaltsschreiben, Entwurf, interner Vermerk aus genau einem Mandat

**Auftrag zum Kopieren**

```text
Welche Beträge wurden tatsächlich angeboten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Akte L7 vom 12. Mai. Schreiben L1 bietet 8200 EUR vorbehaltlich Zustimmung. Entwurf L2 nennt 9000 EUR. Interner Vermerk L3 nennt 9500 EUR.
Agent A · Liste nur Aussagen der Gegenseite mit Betrag, Vorbehalt, Datum und Fundstelle.
Agent B · Ordne jeden Betrag einer Quelle zu. Trenne internen Rahmen, Entwurf und eingegangenes Schreiben.
Warte auf beide. Verbinde die Ergebnisse über Aktenzeichen und Dokumentstatus. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-5.png" alt="Vergleich vorbereiten · Im Chat vor dem Absenden"><figcaption><p>Vergleich vorbereiten · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Nur 8200 EUR stammen aus dem Schreiben der Gegenseite. Die Kanzlei prüft den Vorbehalt und hält die interne Grenze aus der Antwort heraus.

* Verantwortlich · Zuständige Anwältin oder zuständiger Anwalt
* Messgröße · Fälschlich als Angebot eingeordnete Entwürfe

## 6. Immobilien · Betriebskosten prüfen

Welche Leistung wurde zweimal angesetzt?

**Dokumente für den Praxistest** · Wartungsvertrag, Hausmeisterberichte, Rechnungen

**Auftrag zum Kopieren**

```text
Welche Leistung wurde zweimal angesetzt?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Haus B im März. Vertrag V1 enthält die Anfahrt für Wartung W4. Bericht V2 bestätigt W4. Rechnung V3 berechnet dafür zusätzlich 85 EUR Anfahrt.
Agent A · Ermittle je Objekt die in der Pauschale enthaltenen Leistungen.
Agent B · Ordne abgerechneten Zusatzleistungen die Einsatzberichte zu.
Warte auf beide. Verbinde die Ergebnisse über Objekt, Zeitraum und Leistung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-6.png" alt="Betriebskosten prüfen · Im Chat vor dem Absenden"><figcaption><p>Betriebskosten prüfen · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Die Verwaltung klärt die 85 EUR mit dem Dienstleister. Die Zuordnung zu W4 begründet eine Rückfrage, noch keine Kürzung.

* Verantwortlich · Objektverwaltung
* Messgröße · Doppelt erfasste Positionen zur Nachprüfung

## 7. Personal · Einarbeitung

Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?

**Dokumente für den Praxistest** · Geprüfte Übergabe, Arbeitsanweisung, anonymisierte Ausnahmefälle

**Auftrag zum Kopieren**

```text
Woran erkennt eine neue Kollegin, dass der Standardprozess hier nicht reicht?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Arbeitsanweisung A1 erlaubt Ersatzversand nach Adressprüfung. Übergabe A2 verlangt bei abweichender Lieferadresse Rücksprache. Fall A3 nennt eine neue Lieferadresse.
Agent A · Erstelle aus der gültigen Arbeitsanweisung die normalen Schritte.
Agent B · Finde in den Fallprotokollen die Merkmale, die eine Rückfrage ausgelöst haben.
Warte auf beide. Verbinde die Ergebnisse über Prozessschritt. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-7.png" alt="Einarbeitung · Im Chat vor dem Absenden"><figcaption><p>Einarbeitung · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Die neue Kollegin erkennt die Ausnahme und klärt die Adresse vor dem Versand. Die Teamleitung ergänzt die Arbeitsanweisung nach Prüfung.

* Verantwortlich · Teamleitung
* Messgröße · Korrekt erkannte Ausnahmen in einem Blindtest

## 8. Bau · Nachtrag prüfen

Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?

**Dokumente für den Praxistest** · Leistungsverzeichnis, Änderungsauftrag, Bautagebuch

**Auftrag zum Kopieren**

```text
Welche Leistung hat sich gegenüber dem beauftragten Stand geändert?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Auftrag B8, Position 6. Verzeichnis B1 nennt 40 m. Änderungsauftrag B2 erhöht auf 45 m. Bautagebuch B3 dokumentiert am 14. Mai 48 m.
Agent A · Liste die ursprünglich bestellten Mengen und die geänderten Positionen getrennt.
Agent B · Suche die tatsächlich dokumentierte Ausführung mit Datum. Markiere fehlende Belege.
Warte auf beide. Verbinde die Ergebnisse über Auftrag und Position. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-8.png" alt="Nachtrag prüfen · Im Chat vor dem Absenden"><figcaption><p>Nachtrag prüfen · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Die Bauleitung sucht den Auftrag für die zusätzlichen 3 m. Die ursprünglich bestellten 40 m sind für diese Differenz die falsche Grundlage.

* Verantwortlich · Projektleitung
* Messgröße · Änderungen ohne zugeordneten Auftrag

## 9. Logistik · Transportschaden

An welcher Übergabestelle ist die erste Abweichung dokumentiert?

**Dokumente für den Praxistest** · Packliste, Frachtbrief, Wareneingangsprotokoll, Bildbeschreibungen

**Auftrag zum Kopieren**

```text
An welcher Übergabestelle ist die erste Abweichung dokumentiert?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Sendung S9. Packliste P1 nennt um 08 Uhr 12 Kartons. Frachtbrief P2 nennt um 09 Uhr 12. Wareneingang P3 zählt um 14 Uhr 11. Eine Zwischenkontrolle fehlt.
Agent A · Erstelle eine Zeitleiste je Sendungsnummer mit Menge und Zustand.
Agent B · Prüfe die erste Abweichung und liste alle Lücken in der Übergabekette auf. Leite keine Haftung ab.
Warte auf beide. Verbinde die Ergebnisse über Sendungsnummer und Zeitpunkt. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-9.png" alt="Transportschaden · Im Chat vor dem Absenden"><figcaption><p>Transportschaden · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Um 14 Uhr fehlt erstmals nachweislich ein Karton. Die Logistik fordert den Übergabebeleg an. Der Zeitpunkt des Verlusts bleibt offen.

* Verantwortlich · Reklamationsteam
* Messgröße · Zeit bis zur vollständigen Belegmappe

## 10. IT · Versionswechsel

Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?

**Dokumente für den Praxistest** · Release Notes, interne Anleitungen, bereinigte Supportfälle

**Auftrag zum Kopieren**

```text
Welche Arbeitsanweisung müssen wir nach dem Update überarbeiten?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Release R4 benennt im Hinweis I1 die Option Sofortversand in Direktversand um. Anleitung I2 verwendet in Schritt 3 Sofortversand. Ticket I3 verweist auf Schritt 3.
Agent A · Liste geänderte Einstellungen mit bisheriger und neuer Bezeichnung.
Agent B · Suche Anleitungen und Fälle mit den alten Bezeichnungen. Nenne jeden betroffenen Schritt.
Warte auf beide. Verbinde die Ergebnisse über Version und Einstellung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-10.png" alt="Versionswechsel · Im Chat vor dem Absenden"><figcaption><p>Versionswechsel · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Die Redaktion aktualisiert Schritt 3 und prüft den Verweis im Supportfall. Sie lässt eine neue Person die Option finden.

* Verantwortlich · Produktverantwortliche
* Messgröße · Veraltete Schritte nach dem Update

## 11. Qualität · Wiederkehrende Abweichung

Wurde die Abstellmaßnahme beim nächsten Los überprüft?

**Dokumente für den Praxistest** · Prüfprotokolle, Maßnahmenliste, Folgebericht

**Auftrag zum Kopieren**

```text
Wurde die Abstellmaßnahme beim nächsten Los überprüft?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Los Q8, Maßnahme M2. Bericht Q1 verlangt bis 15. Juni einen Filterwechsel. Q2 meldet am 12. Juni erledigt. Für Folgelos Q9 fehlt in Q3 ein Messwert.
Agent A · Ermittle je Abweichung die vereinbarte Maßnahme und das Soll-Datum.
Agent B · Suche im Folgebericht den Wirksamkeitsnachweis. Ein Abschlussvermerk allein genügt nicht.
Warte auf beide. Verbinde die Ergebnisse über Los und Maßnahmen-ID. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-11.png" alt="Wiederkehrende Abweichung · Im Chat vor dem Absenden"><figcaption><p>Wiederkehrende Abweichung · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Der Filterwechsel ist dokumentiert. Die Qualitätssicherung fordert für Q9 den Messwert an, bevor sie die Wirksamkeit bestätigt.

* Verantwortlich · Qualitätsleitung
* Messgröße · Maßnahmen ohne dokumentierte Nachprüfung

## 12. Kundenbetreuung · Vertragsverlängerung

Welche Zusagen aus dem letzten Gespräch sind noch offen?

**Dokumente für den Praxistest** · Gesprächsprotokoll, Vertrag, Nachtrag, Leistungsbericht

**Auftrag zum Kopieren**

```text
Welche Zusagen aus dem letzten Gespräch sind noch offen?
Starte zwei Unteragenten parallel mit spawn_agent. Nutze nur diese Testdaten.
Kunde K4. Protokoll K1 nennt den Wunsch nach täglichem Support. Nachtrag K2 bestätigt wöchentliche Berichte. Leistungsnachweis K3 enthält nur den Monatsbericht.
Agent A · Unterscheide Kundenwunsch, mündliche Aussage und schriftlich bestätigte Zusage.
Agent B · Prüfe, zu welchen schriftlichen Zusagen es einen Leistungsnachweis gibt.
Warte auf beide. Verbinde die Ergebnisse über Kundenkennung und Leistung. Nenne Belege und offene Fragen. Nur lesen. Falls keine Delegation möglich ist, sag es.
```

<figure><img src="../../.gitbook/assets/cb-workshop-de-12.png" alt="Vertragsverlängerung · Im Chat vor dem Absenden"><figcaption><p>Vertragsverlängerung · Im Chat vor dem Absenden</p></figcaption></figure>

**Kontrollantwort** · Der Kundenbetreuer fragt nach den Wochenberichten. Für täglichen Support liegt hier nur ein Wunsch vor.

* Verantwortlich · Kundenverantwortliche
* Messgröße · Zusagen mit ungeklärtem Status

## Vom Beispiel zum eigenen Pilotversuch

Legen Sie eine eigene Wissensbasis für den Test an. Nehmen Sie nur freigegebene Dokumente auf. Ersetzen Sie im Auftrag die erfundenen Angaben durch einen Verweis auf diese Sammlung. Lassen Sie sich zu jedem Ergebnis die Datei und die Fundstelle nennen.

Entfernen Sie in einer Testkopie einen Nachweis. Wird die Lücke erkannt? Vergleichen Sie auch einen Fall mit widersprüchlichen Angaben. Lassen Sie eine zweite Person die Aussagen an den Originalen prüfen.

Messen Sie die Minuten pro Fall vor und nach dem Test einschließlich Quellenprüfung und Nacharbeit. Bei 24 Fällen pro Monat und 15 statt 20 Minuten pro Fall spart das Team 120 Minuten. Das ist ein Rechenbeispiel. Notieren Sie auch übersehene Ausnahmen und Fehlalarme.

[So funktioniert die Zusammenarbeit der Agenten](multi-agent.md) · [Wissensbasis mit Beispieldateien einrichten](knowledge-transfer.md)

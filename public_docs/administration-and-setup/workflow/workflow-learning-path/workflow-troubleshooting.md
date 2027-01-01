---
description: >-
  Diagnostizieren Sie Workflow-Probleme anhand von Ausführungsereignissen,
  Eingabedaten, gewählten Pfaden und tatsächlichen Ergebnissen.
---

# Workflow-Fehler systematisch diagnostizieren

Beginnen Sie mit einer betroffenen Ausführung. Notieren Sie Organisation und Umgebung, Workflow-Name und gespeicherte Revision, Dokumentreferenz, Zeitstempel und Zeitzone sowie die genaue Knotenmeldung. In Testantworten verwenden Sie zusätzlich `execution_id`. Halten Sie Zugriffsschlüssel und ungeschützte Kundendaten aus gemeinsamen Nachweisen heraus.

## Vom Symptom zur Prüfung

| Symptom                                          | Nachweis finden                                                 | Korrigieren und erneut testen                                                                                                                                          |
| ------------------------------------------------ | --------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Keine Ausführung                                 | Lizenz, Modul, Aktivstatus, Zeitfilter und passendes Ereignis   | Eintritt und Filter korrigieren; das tatsächliche Ereignis wiederholen. Ein manueller Start belegt dieses Ereignis nicht.                                               |
| Aktion bleibt grau                               | Ergebnis des Vorgängers und verbundener Anschluss               | Folgen Sie dem tatsächlich genommenen Pfad. Ein übersprungener Knoten ist nicht selbst fehlgeschlagen.                                                                 |
| Orange Bedingung                                 | Tatsächlich gelesener Feldschlüssel, Typ, Wert und Operator     | Unterscheiden Sie ein negatives Ergebnis von einem Auswertungsfehler. Testen Sie unter, an und über der Grenze erneut.                                                |
| Rote Bedingung oder Aktion                       | Erste Fehlermeldung und erforderliche Eingabe                  | Daten oder Konfiguration korrigieren; Fehler- und Erfolgsfall wiederholen.                                                                                            |
| Nichts folgt auf Wait ALL                        | Jede Quelle und ihr verbundener Ergebnisanschluss              | Fordern Sie sich gegenseitig ausschließende Routen nicht gemeinsam an. Zeigen Sie einen erfüllbaren Pfad für jede erforderliche Quelle.                              |
| Doppelte Aufgaben oder Exporte                   | Wiederholte Läufe, Ereignisse, Statuswechsel und Run Workflow-Aufrufe | Auslösebedingungen und Statusübergänge einschränken; denselben Fall zweimal testen. Geeigneten Schutz gegen gleichzeitige Verarbeitung im Zielprozess erwägen.   |
| Variable wirkt auf andere Workflows              | Gemeinsame Organisationsvariable                                | Abhängigkeiten prüfen. Änderungen bleiben unabhängig von der Arbeitsfläche bestehen; betroffene Workflows erneut testen.                                               |
| Test besteht, aber Wirkung fehlt                 | Was wurde verglichen oder simuliert?                            | Zuweisung am Dokument, die Aufgabe in Tasks und den Eingang am Ziel prüfen. Der Status allein genügt nicht.                                                            |
| Export startet, aber der Empfänger hat nichts   | Exporthistorie, Antwort und Daten des Empfängers                | Vor einer Wiederholung diagnostizieren; prüfen, ob der Empfänger die erste Anfrage bereits verarbeitet hat.                                                          |

## Meldungen einordnen

Im [Advanced-Beispiel](advanced-workflow-case-study.md) führt ein fehlender Betrag über Rot zur Datenkorrektur. Der Handler und die OR-Zusammenführung können danach erfolgreich sein, während die Gesamtausführung fehlerhaft bleibt. Ein normalerweise falscher Betragsvergleich nimmt dagegen Orange und kann auf der Standardroute erfolgreich enden.

Zwei Verbindungen aus einer Quelle sind nicht zwei unabhängige Freigaben. Eine Zusammenführung wertet die verbundenen Ergebnisse ihrer Quellen aus. Prüfen Sie den vollständigen Ablauf: Ein Teil-Test ab einem mittleren Knoten kann erforderliche Vorgänger auslassen.

## Die Korrektur belegen

1. Bewahren Sie den ursprünglichen Nachweis und die fachliche Erwartung auf.
2. Ändern Sie Daten oder Konfiguration gezielt. Ändern Sie Erwartungen nur, wenn sich die Anforderung ändert.
3. Wiederholen Sie den fehlgeschlagenen Fall, den Positivfall und betroffene Grenzen mit dem [Übungspaket](workflow-training-kit.md).
4. Speichern Sie die korrigierte Regel und prüfen Sie ihren Aktivstatus getrennt.
5. Vergleichen Sie eine neue echte Ausführung mit der alten. Alte Logs beschreiben weiterhin ihre ursprüngliche Revision.

Notieren Sie Ursache, Korrektur, belegtes Ergebnis und verbleibende Einschränkungen. Trennen Sie Wartezeit in der Warteschlange von Ausführungszeit; eine lange Gesamtdauer allein identifiziert keinen langsamen Knoten.

## WF-04: Übung und Abnahme

Beginnen Sie mit invalid-number. Speichern Sie den ersten Betragsfehler und das Gesamtergebnis Fehler. Wiederholen Sie mit above und vergleichen Sie die neuen Nachweise. Bewahren Sie den alten Fehlersatz auf; eine erfolgreiche Fehlerbehandlung allein genügt nicht.

[Lernweg](./)

## Isolierte Kartentests mit ausdrücklichem Bereich wiederholen

Im geprüften Dev-Designer wechselt ein wiederholter Test nach einem Test ab einem ausgewählten Knoten zum gesamten Graphen. Öffnen Sie den Kontextmenü-Test der vorgesehenen Karte erneut und prüfen Sie die tatsächlich besuchten Knoten. Ein Ergebnis mit sechs Knoten belegt keinen isolierten Test der Leerheitskarte. Ein Zähler für fehlgeschlagene Aktionen kann auch eine nicht erfüllte Bedingung enthalten: Lesen Sie auch die ausgewählte Ausgabe, die Logmeldung und das Gesamtergebnis.

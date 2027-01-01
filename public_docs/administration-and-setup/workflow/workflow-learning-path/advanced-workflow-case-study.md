---
description: 'Advanced-Geschäftsfall: Rechnungsrouting · v2'
---

# Advanced-Geschäftsfall: Rechnungsrouting

Eine Trainingsrechnung über EUR 1000 benötigt eine Prüfung. Bis einschließlich EUR 1000 nimmt sie die Standardroute. Ein fehlender oder ungültiger numerischer Betrag folgt der Route zur Datenkorrektur. Alle drei Routen führen zu einer gemeinsamen Abschlussaktion.

## Voraussetzungen und Aufbau

Verwenden Sie eine Testorganisation mit aktivem Advanced-Anspruch und das [Übungspaket](workflow-training-kit.md). Importieren Sie `advanced-workflow.json` über **Import Workflow**, lassen Sie es deaktiviert und öffnen Sie den Graphen. Sein When-Eintritt prüft Invoice; die erste And-Karte begrenzt die Übung auf `invoice_id = WF-TRAINING-001`. Es hat keine Empfänger und keinen Export.

```mermaid
flowchart LR
  S["When: INVOICE"] --> G{"invoice_id = WF-TRAINING-001"}
  G -->|Success| A{"total_amount > 1000"}
  A -->|Success| R["Route REVIEW"]
  A -->|Failed Condition| N["Route STANDARD"]
  A -->|Error| E["Route DATA_ERROR"]
  R --> RS["Pending Approval"]
  N --> NS["Ready for Validation"]
  E --> ES["Error"]
  RS --> C["wf_training_complete = YES"]
  NS --> C
  ES --> C
```

Die Bereichsprüfung verwendet `invoice_id`, `eq` und `WF-TRAINING-001`; eine andere Nummer überspringt jede nachfolgende Aktion. Die Betragsprüfung verwendet **Docfield is**, Version 2, mit `total_amount`, `gt` und `1000`. Textaktionen schreiben `wf_training_route`. Statuskarten verwenden Version 3 und **Trigger Workflows = false**.

**v2:** Die Statuskarte der ausgewählten Route verbindet direkt mit der gemeinsamen Then-Karte `complete`, die `wf_training_complete = YES` schreibt. Hier gibt es keinen wartenden OR-Knoten. V1 belegte nur das Testverhalten: Bei nicht erreichten Vorgängern kann der normale Scheduler eine Zusammenführung überspringen, die der Testmodus noch auswertet. Die [P0-Knotenanleitung](control-nodes.md) erklärt den Unterschied. Eine gemeinsame direkte Then-Karte ist keine Barriere für mehrere gleichzeitig zwingende Aktionen.

## Aufbauen und prüfen

1. Validieren Sie den vollständigen Graphen.
2. Bereiten Sie die Dateien für Ihre Organisation nach den Anweisungen im Übungspaket vor.
3. Öffnen Sie **Test → Custom Data** und verwenden Sie für jeden Fall die vollständige Datei. Ein Objekt, das nur `total_amount` enthält, genügt nicht.
4. Starten Sie ab dem vollständigen Eintritt. Prüfen Sie das Ergebnis von `amount`, die erreichte Route, die Statusmeldung und `complete`.
5. Vergleichen Sie mit den unabhängigen Erwartungen. Die gespeicherten Testantworten zeigen die tatsächlich beobachteten Knotenergebnisse.

| Fall           | Betrag  | Ergebnis von amount | Route / Status                        | Gesamtergebnis  |
| -------------- | ------- | ------------------- | ------------------------------------- | --------------- |
| above          | 1785.00 | Success             | REVIEW / validated\_pending\_approval | success         |
| below          | 999.00  | Failed Condition    | STANDARD / ready\_for\_validation     | success         |
| boundary       | 1000.00 | Failed Condition    | STANDARD / ready\_for\_validation     | success         |
| just-above     | 1000.01 | Success             | REVIEW / validated\_pending\_approval | success         |
| missing        | absent  | Error               | DATA\_ERROR / error                   | error           |
| invalid-number | invalid | Error               | DATA\_ERROR / error                   | error           |
| other-invoice  | 1785.00 | nicht ausgeführt    | andere Rechnungsnummer; keine Aktion  | failed\_condition |

In einem Fehlerfall können `data_error` und `complete` erfolgreich sein, während das Gesamtergebnis **error** bleibt. Die Behandlung des Fehlers löscht die ursprüngliche fehlgeschlagene Auswertung nicht.

## Geschäftsprozess erweitern

Tests liefen am 21. Oktober 2026 gegen das ausgelieferte Dev DocFlow **2.10.38**. Das Paket enthält echte Testantworten; Dokumentfeld- und Statusänderungen wurden simuliert. Es enthält keine gespeicherten Dokument-Workflow-Logs und belegt weder persönliche Freigabe noch tatsächliche Exportzustellung.

Ersetzen Sie Routing-Markierungen durch konfigurierte Zuweisungs- und Freigabeaktionen für Ihren Prozess. Hängen Sie einen Export nur an eine ausdrücklich geprüfte Freigabebedingung. Bestätigen Sie einen echten Lauf am Dokument und die Zustellung beim Empfänger mit Ihrem eigenen Trainingsdokument und einem bestimmten Testziel. Die [Fehlerdiagnose](workflow-troubleshooting.md) erklärt die erforderlichen Nachweise.

## WF-02: Übung und Abnahme

Führen Sie alle sieben Fälle aus. Halten Sie Betragsausgabe, gewählte Route, Statusmeldung, complete und Gesamtergebnis fest. Nehmen Sie Tests und tatsächliche Dokumentausführung getrennt ab; markieren Sie einen behandelten Fehler nicht als fehlerfreien Lauf, nur weil der Abschluss gelingt.

[Lernweg](./)

**Was passiert bei genau EUR 1.000?** · [Freigabe und Workflow](../../../practice/50-cases.md#set-5)

---
description: 'P0: Wait ALL, Wait ANY und OR richtig verbinden'
---

# P0: Wait ALL, Wait ANY und OR richtig verbinden

ALL erfordert eine passende verbundene Ausgabe von **jeder einzelnen Quelle**. ANY und OR erfordern mindestens eine passende Quelle. Verbinden Sie aus einer Quelle sowohl grün als auch orange, zählt das weiterhin als eine Quelle. OR erzeugt keinen exklusiven Zweig und bricht andere Aktionen nicht ab. ANY verspricht nicht, dass der schnellste Zweig gewinnt.

Der geprüfte Scheduler wartet zuerst auf alle eingehenden Vorgänger. Lässt ein nicht ausgewählter Zweig einen Vorgänger unerreichbar, überspringt die normale Ausführung die blockierte Zusammenführung. Der Testmodus kann sie mit den verfügbaren Ergebnissen dennoch auswerten. **Ein grüner Teil-Test beweist daher nicht, dass ein Dokumentlauf über denselben Graphen weiterläuft.**

Für zwei zwingende Prüfungen führen Sie beide tatsächlich aus und verbinden deren erforderliche Ausgaben mit ALL. Für alternative Routen verwenden Sie in dieser Version die direkte gemeinsame Then-Abschlusskarte im v2-Geschäftsfall. Diese Zusammenführung gilt für sich gegenseitig ausschließende Routen; sie ist keine Barriere für mehrere gemeinsam ausgeführte Aktionen.

Prüfen Sie Quelle, verbundene Ausgabe, ausgewählte Ausgabe und tatsächliche Erreichbarkeit getrennt. Ein Fehler der Quelle bleibt ein Gesamtfehler, auch wenn ANY/OR danach erfolgreich ist. Im geprüften Code trägt ein nicht erfülltes ALL ebenfalls ein Fehlerdetail; seine orange Farbe allein ist kein ausreichender Nachweis.

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

`node_type`: `all`, `any`, `or`

```mermaid
flowchart LR
  W[When] --> A[And A]
  W --> B[And B]
  A -->|success| J[ALL / ANY / OR]
  B -->|success| J
  J --> C[Then]
```

## Geschäftstestfälle

| Fall     | Eingabe / Aufbau                                       | Erwartetes Ergebnis                                                                           |
| -------- | ------------------------------------------------------ | --------------------------------------------------------------------------------------------- |
| MERGE-01 | A=success; B=success                                   | ALL/ANY/OR: join=success                                                                      |
| MERGE-02 | A=success; B=failed\_condition; B→failed\_condition: — | ALL: join=failed\_condition, workflow=error; ANY/OR: join=success, workflow=failed\_condition |
| MERGE-03 | A=success; B=error                                     | ANY/OR: join=success; workflow=error                                                          |
| MERGE-04 | A=success; B=nicht erreichbar                          | Test: auswerten; Scheduler: überspringen                                                      |
| MERGE-05 | A→success + A→failed\_condition; B→success             | sources=2                                                                                     |

## Nachweise und Grenzen

Ausgewählte Karten- und Knotenergebnisse wurden mit synthetischen Daten im Advanced Test geprüft. Die Antworten liegen im Übungspaket. Dokumentaktionen werden simuliert; diese Tests belegen keinen gespeicherten Dokumentlauf und keine externe Zustellung.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)

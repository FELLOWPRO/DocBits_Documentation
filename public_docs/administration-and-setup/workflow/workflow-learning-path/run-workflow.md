---
description: 'P0: Run Workflow, Zielbedingungen und Fehler verstehen'
---

# P0: Run Workflow, Zielbedingungen und Fehler verstehen

**Run Workflow** ruft einen Workflow per ID auf und wartet auf dessen Ausführung. Ein Name genügt nicht. Der Designer verwaltet die verborgene Workflow-ID des Aufrufers; ändern Sie sie nicht als Geschäftsparameter. Das aktuelle Dokument wird an das Ziel übergeben, dessen Eintritt und Bedingungen erneut geprüft werden.

Der geprüfte ausdrückliche Aufruf erreicht auch ein **inaktives** Ziel. Inaktiv bedeutet hier also nicht, dass das Ziel über Run Workflow unerreichbar ist. Dev-Tests deckten ein inaktives Trainingsziel, einen Selbstaufruf und eine unbekannte Ziel-ID ab. Selbstaufrufe und unbekannte IDs endeten mit Error. Eingebaute Rekursions- und Kettenlimits ersetzen keine Geschäftsregeln, die wiederholte Aufrufe begrenzen.

Unterscheiden Sie Organisationsvariablen und Dokumentfelder von lauflokalen Rückgaben. Der Aufruf gibt nicht automatisch alle Daten der übergeordneten Entscheidungstabelle oder HTTP-Antwort weiter. Legen Sie die benötigten Dokumentfelder fest und prüfen Sie deren tatsächliche Werte in der nächsten Karte.

Ein grüner Aufruf bestätigt nicht jede Geschäftsbedingung des Ziels: Ein Ergebnis eines Advanced-Ziels ohne technischen Fehler gilt als erfolgreicher Aufruf, was `failed_condition` einschließen kann. Prüfen Sie den ausgewählten Pfad des Ziels und die tatsächliche Wirkung. Behandeln Sie Fehler ausdrücklich im Aufrufer; vermeiden Sie A→B→A und wiederholte Aufrufe desselben Ziels.

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

### `run_workflow` · v2

Identität: `bb773bc7-b258-49b9-b0e9-b1c28ac227cb`

| Parameter            | Typ / Auswahl        | Beispiel                    |
| -------------------- | -------------------- | --------------------------- |
| `hidden_workflow_id` | `hidden_workflow_id` | `"MANAGED_BY_DESIGNER"`     |
| `workflow`           | `workflow:str`       | `"YOUR_TARGET_WORKFLOW_ID"` |

## Geschäftstestfälle

| Fall     | Eingabe / Aufbau                   | Erwartetes Ergebnis                           |
| -------- | ---------------------------------- | --------------------------------------------- |
| CHILD-01 | enabled=false; workflow=VALID\_ID  | call=success                                  |
| CHILD-02 | caller\_id=target\_id              | error                                         |
| CHILD-03 | workflow=UNKNOWN\_ID               | error                                         |
| CHILD-04 | Advanced target=failed\_condition  | Der Aufruf kann erfolgreich sein; Ziel prüfen |

## Nachweise und Grenzen

Ausgewählte Karten- und Knotenergebnisse wurden mit synthetischen Daten im Advanced Test geprüft. Die Antworten liegen im Übungspaket. Dokumentaktionen werden simuliert; diese Tests belegen keinen gespeicherten Dokumentlauf und keine externe Zustellung.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)

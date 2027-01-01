---
description: 'P1: Exportvarianten, offene Aufgaben und Abschlussstatus'
---

# P1: Exportvarianten, offene Aufgaben und Abschlussstatus

**Start Export** verwendet die konfigurierte Exportroute. **Export with Export Configuration** führt eine ausgewählte Konfiguration aus. Deren verzögerte Variante stellt diese Konfiguration für den Abschlussexport am Ende des aktuellen Laufs in die Warteschlange. Einreihen bedeutet nicht automatische Zustellung nach allen späteren menschlichen Freigaben.

Die geprüften neueren Versionen bieten `status=finished` oder `status=exported`: finished schließt das Dokument; exported erlaubt weitere Bearbeitung. Start Export bietet diese Wahl ab v4; konfigurierter und verzögerter Export ab v3. Ältere Versionen verwenden finished. Eine fehlende Wahl in neueren Versionen setzt im Code ebenfalls finished als Standard; eine ungültige Wahl ist ein Konfigurationsfehler.

Mit `ignore_pending_tasks=false` werden offene Aufgaben geprüft. Der Dokumentdienst kann deshalb den sofortigen konfigurierten Export verweigern. Diese Karte belegt keine automatische Fortsetzung nach dem späteren Abschluss von Aufgaben. Legen Sie ein neues Ausführungsereignis fest und prüfen Sie einen vorhandenen Zielsatz, bevor Sie erneut senden. Aufgaben zu ignorieren ist kein Ersatz für eine Freigabe.

Verbinden Sie den Export nur nach einer ausdrücklich geprüften Freigabebedingung. Die Abnahme deckt eine offene Aufgabe, eine abgeschlossene Aufgabe, fehlende Freigabe, einen erfolgreichen Eingang im Testziel und einen wiederholten Lauf ab. Unterscheiden Sie angefragten Export, Empfang beim Empfänger und ERP-Verarbeitung. Das Übungspaket enthält keine echten Exportziele; seine Testergebnisse belegen keine Zustellung.

## Karten und Beispielparameter

Diese Werte beschreiben einzelne Kartenparameter, nicht einen importierbaren vollständigen Workflow. Ersetzen Sie YOUR\_\* durch Ihre eigenen Testauswahlen. Die verborgene ID des Aufrufers verwaltet der Designer. Katalog: Dev, DocFlow 2.10.38, 21. Oktober 2026; prüfen Sie verfügbare Versionen und Berechtigungen in Ihrer eigenen Organisation.

### `export` · v4

Identität: `757f30ca-ed60-4e04-8131-2779df17f019`

| Parameter | Typ / Auswahl         | Beispiel     |
| --------- | --------------------- | ------------ |
| `boolean` | `boolean:bool`        | `true`       |
| `status`  | `finished / exported` | `"finished"` |

### `action_export_with` · v3

Identität: `ebcd854d-68b3-4b5f-8d45-1bcf8c675b21`

| Parameter              | Typ / Auswahl               | Beispiel                              |
| ---------------------- | --------------------------- | ------------------------------------- |
| `export_configuration` | `export_configuration:int`  | `"YOUR_TEST_EXPORT_CONFIGURATION_ID"` |
| `ignore_pending_tasks` | `ignore_pending_tasks:bool` | `false`                               |
| `status`               | `finished / exported`       | `"exported"`                          |

### `action_export_with_config_deferred` · v3

Identität: `060ef4c8-625f-447c-83c9-2ca3f680d88d`

| Parameter              | Typ / Auswahl               | Beispiel                              |
| ---------------------- | --------------------------- | ------------------------------------- |
| `export_configuration` | `export_configuration:int`  | `"YOUR_TEST_EXPORT_CONFIGURATION_ID"` |
| `ignore_pending_tasks` | `ignore_pending_tasks:bool` | `false`                               |
| `status`               | `finished / exported`       | `"finished"`                          |

## Geschäftstestfälle

| Fall      | Eingabe / Aufbau                               | Erwartetes Ergebnis                                    |
| --------- | ---------------------------------------------- | ---------------------------------------------------- |
| EXPORT-01 | status=finished                                | geschlossen                                          |
| EXPORT-02 | status=exported                                | bearbeitbar                                          |
| EXPORT-03 | ignore\_pending\_tasks=false; pending\_tasks>0 | kann verweigern; keine automatische Fortsetzung belegt |
| EXPORT-04 | action\_export\_with\_config\_deferred         | Warteschlange ≠ Eingang                              |
| EXPORT-05 | RUN-1 → RUN-2                                  | destination\_records=1                               |

## Nachweise und Grenzen

Parameter und Verhalten wurden gegen den Dev-Katalog und die geprüfte Quellrevision kontrolliert. Die Geschäftstestfälle sind ein Abnahmeverfahren. Persönliche Genehmigungen, echte Datenänderungen und Zustellung wurden für dieses Kapitel nicht durchgeführt.

[Weiterlernen](./) · [Übungspaket](workflow-training-kit.md)

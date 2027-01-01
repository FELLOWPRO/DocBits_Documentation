---
description: >-
  Laden Sie eine synthetische Rechnung, Workflow-JSON, Testeingaben, Erwartungen
  und echte Testantworten herunter.
---

# Workflow-Übungspaket

Verwenden Sie dieses Paket mit dem [Advanced-Geschäftsfall](advanced-workflow-case-study.md). Es enthält eine synthetische Rechnung, einen importierbaren Workflow, sieben vollständige Dokumenteingaben, unabhängige Erwartungen und tatsächlich gespeicherte Testantworten. Technische Schlüssel und Routennamen bleiben in jeder Sprache gleich.

{% file src="../../../.gitbook/assets/workflow-training-kit-v2.zip" %}
Workflow-Übungspaket mit Beispielen und Ergebnissen
{% endfile %}

## Inhalt und Formate

| Datei                    | Verwendung                                                                                                                        |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------- |
| `training-invoice.pdf`   | Synthetische Rechnung: EUR 1500 netto, EUR 285 Steuer, EUR 1785 gesamt. Nicht zahlbar.                                             |
| `advanced-workflow.json` | Über **Import Workflow** importieren; keine globale Variable, begrenzt auf Invoice und die exakte Trainingsnummer. Deaktiviert importieren. |
| `*-input.json`           | Vollständige Dokumentdaten für **Advanced Test → Custom Data**.                                                                    |
| `expectations.json`      | Erwartete Pfade, Statusmeldungen und Gesamtergebnisse. Eine fachliche Abnahmespezifikation, kein Upload für den Test Manager.       |
| `*-result.json`          | Echte Dev-Testantworten mit Knotenergebnissen und Meldungen; private Organisationsreferenzen sind ersetzt.                         |
| `prepare_inputs.py`      | Ersetzt die synthetische Organisationsreferenz an beiden erforderlichen Stellen.                                                    |
| `verify_results.py`      | Prüft gespeicherte Antworten gegen unabhängige Erwartungen. Benötigt Python 3, keinen Zugriffsschlüssel.                            |

## Das Paket verwenden

1. Entpacken Sie die ZIP und lesen Sie die enthaltenen Anweisungen.
2. Importieren Sie den Workflow in Ihre Testorganisation und prüfen Sie, dass er deaktiviert ist.
3. Ermitteln Sie die ID Ihrer eigenen Testorganisation und führen Sie lokal aus:

```bash
python3 prepare_inputs.py --org-id YOUR_TEST_ORGANIZATION_UUID --out prepared
python3 verify_results.py
```

4. Verwenden Sie Dateien aus `prepared/` im Testdialog des Advanced Tests. Ersetzen Sie eine synthetische Dokument-ID nicht durch eine echte Kundenrechnung.
5. Prüfen Sie alle sieben Fälle gegen die [Ergebnistabelle](advanced-workflow-case-study.md). Betragsvarianten sind bewusste Testeingaben; sie ändern die beigefügte Rechnung nicht.

Die Daten enthalten `id`, `org_id`, `doc_type`, `status` und `extracted_data` mit `layout.groups`, `fields` und `tables`. Die Organisationsreferenzen auf oberster Ebene und innerhalb von `extracted_data` müssen zum angemeldeten Konto passen. Werte ohne entsprechende Layoutdefinitionen werden möglicherweise nicht als vorhandene Dokumentfelder gelesen.

## Umfang der Übung

Die Erwartungsdatei prüft mehr als einen Dokumentstatus: ausgewählte Pfade, Routentext, Statusmeldungen und Abschlussknoten. Sie ist nicht mit dem Statusvergleich eines gespeicherten Test Manager-Szenarios gleichzusetzen.

Ein erfolgreicher Advanced-Test bestätigt die Verarbeitung der gelieferten Testdaten. Simulierte Aktionen sind keine echte Zuweisung, keine E-Mail und keine Zustellung. Für die Aktivierung sind ein geeigneter Ereigniseintritt und ein getrennt geprüfter echter Lauf erforderlich. Siehe [Wann läuft mein Workflow?](workflow-execution-model.md).

## WF-03: Übung und Abnahme

Entpacken Sie v2, passen Sie die Organisation mit prepare\_inputs.py an und führen Sie verify\_results.py aus. Verwenden Sie decision-table-setup.json als Aufbauhilfe und acceptance-record-template.json als Vorlage für eine Aufzeichnung; beides ist kein Workflow-Import. Bestätigen Sie den deaktivierten Zustand vor dem Import.

[Lernweg](./)

**Wie teste ich einen fehlenden Gesamtbetrag?** · [Freigabe und Workflow](../../../practice/50-cases.md#set-5)

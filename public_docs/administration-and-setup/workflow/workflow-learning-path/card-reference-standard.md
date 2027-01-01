---
description: >-
  Konfigurieren Sie Karten zuverlässig anhand von Name, Version, Eingaben,
  Datenbereich, Ergebnissen und Nebenwirkungen.
---

# Karten verstehen und zuverlässig konfigurieren

Wählen Sie eine Karte nach ihrer Operation und ihrem Datenbereich. **Field is** prüft Vorhandensein oder leeren Zustand; **Docfield is** vergleicht einen Wert. Dokumentzuweisung, eine Aufgabe und eine Benachrichtigung haben unterschiedliche Wirkungen. Ein Kategoriename ersetzt nicht die Referenz für eine bestimmte Kartenversion.

## Was eine vollständige Referenz erklärt

| Komponente | Erforderliche Frage |
| --- | --- |
| Identität | Welchen sichtbaren Namen, technischen Typ, welche Version und Rolle When/And/Then hat die Karte? |
| Voraussetzungen | Welche Lizenz, Berechtigungen und Dokumentdaten sind erforderlich? |
| Eingaben | Welchen Typ, Wert, Standard und welche erlaubten Auswahlmöglichkeiten akzeptiert jeder Parameter? |
| Bereich | Liest sie ein Feld, eine Zeile, jeden Eintrag oder eine organisationsweite Variable? |
| Ergebnisse | Was bedeuten Erfolg, falsch oder Fehler? Was kann die nächste Karte nutzen? |
| Nebenwirkungen | Werden Dokumente, Aufgaben oder externe Systeme geändert? Was simuliert der Test? |
| Beispiele | Welche vollständige Konfiguration und Eingabe liefert welches Ergebnis? |
| Grenzen und Versionen | Was passiert bei fehlenden Daten, exakten Grenzen und älteren Versionen? |

## Ausgefülltes Beispiel: Docfield is

**Technischer Typ:** `condition_docfield_operator_value` · **Version:** 2 · **Rolle:** And. Erfordert ein Dokument mit definiertem Layout und das zu prüfende Feld.

| Eingabe | Beispielkonfiguration |
| --- | --- |
| Field Name | `total_amount`, der technische Schlüssel und nicht seine übersetzte Bezeichnung |
| Operator | `gt` / Größer als |
| Field Value | `1000`, ohne Währungssymbol |

Die Karte liest das Feld des aktuellen Dokuments und vergleicht es mit dem konfigurierten Wert. Sie ändert keinen Status, legt keine Aufgabe an und exportiert nicht. In Advanced folgt wahr dem Pfad Success, normalerweise falsch dem Pfad Failed Condition und ein Auswertungsfehler dem Pfad Error. In Standard stoppt eine nicht erfüllte Bedingung die lineare Folge.

Tatsächlich geprüfte Fälle: **1785** → Success; **999** und **1000** → Failed Condition; **1000.01** → Success; fehlende oder ungültige numerische Daten → Error. JSON verwendet Dezimalpunkte. Diese Ergebnisse beschreiben diese numerische Konfiguration, nicht jeden Typ und Operator.

Unterscheiden Sie diese Karte von expliziten Toleranzkarten. Leiten Sie Gleichheit oder inklusive Operatoren nicht allein aus `gt` ab; testen Sie die benötigte Kombination mit ihren eigenen Grenzen.

## Geeignete nächste Schritte

Verbinden Sie Erfolg mit Prüfung, falsch mit Standardverarbeitung und Fehler mit Datenkorrektur. Der [vollständige Geschäftsfall](advanced-workflow-case-study.md) enthält Konfiguration, nachfolgende Karten und echte Testergebnisse. Das [Ausführungsmodell](workflow-execution-model.md) erklärt Speichern und Aktivieren; die [Fehlerdiagnose](workflow-troubleshooting.md) hilft, abweichende Ergebnisse zu untersuchen.

## WF-05: Übung und Abnahme

Dokumentieren Sie Run Workflow und eine PO-Vergleichskarte mit derselben Struktur. Nennen Sie Parameter, geprüfte Code-Standardwerte, Pfade, Wirkungen und Versionsgrenzen. Prüfen Sie ausdrücklich inaktive Ziele, fehlende Daten und die Prozentreferenz.

[Lernweg](./)

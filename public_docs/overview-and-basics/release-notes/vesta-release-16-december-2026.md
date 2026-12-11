# VESTA Dezember-Release V2612 (Geplant)

> **Seit dem 8. Dezember 2026 in der Sandbox. Der Produktionswechsel ist für Mittwoch, den 16. Dezember 2026, geplant.**

Diese Vorschau basiert auf dem Sandbox-Stand vom 11. Dezember. Die Verfügbarkeit hängt vom endgültigen Release, den aktivierten Modulen und den Benutzerrechten ab.

## Neue Funktionen

### Company Brain

Stellen Sie Fragen zu den Dokumenten Ihrer Organisation und prüfen Sie die Antworten direkt an den Fundstellen. Vergleichen Sie beispielsweise ein Produktdatenblatt mit Lieferantenzertifikaten, um zu erkennen, welches Zertifikat als Nächstes abläuft und bei welchem das Ablaufdatum fehlt.

Administratoren können Company Brain unter **Einstellungen → Module → Dokumentenintegration** aktivieren. Teams können Dokumente in Wissensbasen organisieren, Quellen teilen und Agenten für wiederkehrende Fragen einsetzen.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Sehen Sie, warum ein Dokument manuell bearbeitet werden musste. Filtern Sie nach Lieferant, Zeitraum oder Dokumenttyp und öffnen Sie die betroffenen Belege in einem Seitenbereich.
* **Workflows.** Suchen Sie Protokolle über die Dokument-ID, öffnen Sie sie in einem eigenen Fenster und hinterlegen Sie Notizen an Workflow-Karten.
* **Bestellungen und E-Rechnungen.** Vergleichen Sie das PDF direkt neben den Bestelldaten. Regeln und Skripte können auch den Originalinhalt der elektronischen Rechnung prüfen.

## Verbesserungen

Im Layout-Editor lassen sich Änderungen rückgängig machen, wiederholen und in der Vorschau prüfen. Dashboard-Exporte enthalten Beträge als Zahlen und Datumsangaben als Excel-Datumswerte. So können Sie direkt rechnen und sortieren.

## Performance

Die App ruft Abonnementdaten einmal pro Sitzung ab und lädt Guthaben erst bei Bedarf. Beim Speichern eines Dokuments leert DocBits gezielt die betroffenen Cache-Einträge und vermeidet eine doppelte Aufbereitung der extrahierten Werte.

In einem Sandbox-Test mit einem synthetischen Dokument von 10,02 MB benötigte die Datenaufbereitung **54,8 % weniger Zeit**. Die Ersparnis für das gesamte Dokument hängt von Größe, Regeln und Systemlast ab.

## Fehlerbehebungen

* Bei CII-Rechnungen fließen Preiszuschläge in die Positionszuschläge und die Zuschlagssumme im Belegkopf ein.
* Die Einstellung zum Aufteilen per Barcode oder QR-Code bleibt nach dem Neuladen erhalten. Beim Scrollen im Filter „Zugewiesen an“ springt die Liste nicht mehr an den Anfang.
* Beim erneuten Import umfangreicher Bestellungen bleiben die Positionen erhalten. Erreicht ein Workflow die maximale Verschachtelungstiefe, zeigt DocBits den Grund für den Abbruch an.

## Das Release in Zahlen

Vom 17. November bis 11. Dezember umfassten die Versionshistorien 1.804 Pull Requests, davon 53 aus dem Company-Brain-Paket. Die 16 Service-Repositories enthalten netto 12.864 zusätzliche Testdefinitionen. Die Qualitätssicherung erfasste 1.855 neue Testfall-IDs und mindestens 486.712 automatisierte Testausführungen auf der Sandbox, einschließlich Wiederholungen mit verschiedenen Builds.

[Versionshinweise](README.md) · [VESTA November-Release V2611](vesta-hotfix-18-november-2026.md)

# VESTA Dezember-Release V2612 (Geplant)

> **Seit dem 8. Dezember 2026 in der Sandbox. Der Produktionswechsel ist für Mittwoch, den 16. Dezember 2026, geplant.**

Diese Vorschau basiert auf dem Sandbox-Stand vom 11. Dezember. Die Verfügbarkeit hängt vom endgültigen Release, den aktivierten Modulen und den Benutzerrechten ab.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/de.mp4" %}

## Neue Funktionen

Mit V2612 führt DocBits die beiden OCR-Versionen **Nexus** und **Nexus Classic** ein.

### Company Brain

Stellen Sie Fragen zu den Dokumenten Ihrer Organisation und prüfen Sie die Antworten direkt an den Fundstellen. Vergleichen Sie beispielsweise ein Produktdatenblatt mit Lieferantenzertifikaten, um zu erkennen, welches Zertifikat als Nächstes abläuft und bei welchem das Ablaufdatum fehlt.

Administratoren können Company Brain unter **Einstellungen → Module → Dokumentenintegration** aktivieren. Teams können Dokumente in Wissensbasen organisieren, Quellen teilen und Agenten für wiederkehrende Fragen einsetzen.

Ist der Wissensgraph aktiviert, zeigt er beispielsweise, welcher Lieferant zu einem Artikel gehört und welche Zertifikate dafür vorliegen. Das Team kann diese Unterlagen in einer Wissensbasis bündeln und einem Agenten für wiederkehrende Prüfungen zuweisen. Administratoren legen die verfügbaren Modelle und Funktionen fest. Web App 11.55.6 enthält die Company-Brain-Oberfläche 0.10.23. Die Serviceübersicht weist keine eigene Serverversion für Company Brain aus.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Eine Wissensdatenbank einrichten](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat mit Quellen](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Auftragseingang

Mit dem Auftragseingang (Order Intake) bereitet DocBits Kundenaufträge aus E-Mails oder eingefügtem Text als Verkaufsaufträge zur Prüfung vor. DocBits gleicht jede Position mit dem Artikelstamm ab. Bestellt ein Kunde „zwei Filter“ ohne Artikelnummer, können Sie die Vorschläge vergleichen und vor der Freigabe den richtigen Filter auswählen. Bei E-Mail-Aufträgen können Sie direkt beim Kunden nachfragen.

Die Organisation benötigt **AI Workforce**. Administratoren vergeben die Zugriffsrechte und richten einen aktiven Export für **Sales Order (Order Intake)** ein. PDF-Aufträge werden derzeit nicht unterstützt.

Auf der Sandbox wurde ein erfolgreicher Export nach **Infor M3** bestätigt. Die Verarbeitung eingefügter Auftragstexte kann noch hängen bleiben. Die Korrektur muss auf der Sandbox geprüft werden. Weitere ERP-Ziele sind noch offen.

[Auftragseingang](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Aktivieren](../../end-user-and-partner-section/end-user-section/order-intake.md#aktivieren) · [Einen neuen Auftrag prüfen](../../end-user-and-partner-section/end-user-section/order-intake.md#einen-neuen-auftrag-prufen) · [ERP-Export einrichten (Administratoren)](../../end-user-and-partner-section/end-user-section/order-intake.md#erp-export-einrichten-administratoren)

### Vertreterregel für Genehmigungen

**Vorschau · Freigabe für V2612 noch offen**

Bei Urlaub bestimmen Sie, wer Ihre persönlichen Freigaben für einen Zeitraum übernehmen darf. Bei einem ungeplanten Ausfall kann die Teamleitung die Vertretung sofort einrichten. [Vertreterregel für Genehmigungen](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Vom Touchless-Bericht zu den betroffenen Belegen

Wählen Sie einen Grund für manuelle Eingriffe, grenzen Sie Zeitraum und Dokumenttyp ein und öffnen Sie **Dokumente**. Im Seitenbereich bleiben Grund, betroffener Bereich, Anzahl und Filter sichtbar. Über die Lieferantensuche erkennen Sie, ob dasselbe Problem bei mehreren Belegen auftritt. Gibt es einen Änderungsvorschlag, zeigt die Detailansicht das Problem und eine Vorschau. Die Übernahme bearbeiteter Vorschläge ist noch in Prüfung.

[Dashboard bedienen](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Änderungsvorschläge und Berichte](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Workflows, Rückfragen und Exporte

* **Einen Workflow nachvollziehen.** Suchen Sie über die Dokument-ID im Protokoll und öffnen Sie es in einem eigenen Fenster. So bleibt das Dashboard sichtbar. An einer Workflow-Karte können Sie Hinweise für Kollegen hinterlegen. Das Speichern und erneute Öffnen der Notiz ist noch zu prüfen. [Workflow-Protokolle](../../administration-and-setup/workflow/workflow-logs.md)
* **Laufende Workflows neu starten.** Wählen Sie im Dashboard einen oder mehrere Belege und anschließend die neu zu startenden Workflows aus. Die Qualitätssicherung hat den Auswahldialog geprüft. Ausführung, Berechtigungen und Protokollierung sind noch offen.
* **Fehlende Angaben anfordern.** Mit *Pending Input* kann eine Person auf eine Rückfrage antworten, während der Beleg schreibgeschützt bleibt. Anschließend kehrt er zum Team zurück. Dieser Ablauf wurde auf der Sandbox geprüft. E-Mail-Zustellung, Erinnerung und Fristablauf sind noch offen. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Fehlgeschlagenes Exportziel erneut beliefern.** Hat das Archiv den Beleg angenommen und das ERP ihn abgelehnt, soll die Wiederholung nur das ERP ansprechen. Die Änderung ist in den vorgesehenen Builds enthalten. Der durchgängige Test mit einem Teilfehler steht aus.

### Bestellungen und E-Rechnungen

* **Bestellpositionen prüfen.** PDF und Bestelldaten lassen sich nebeneinander unabhängig scrollen. Auf schmalen Bildschirmen steht das PDF über den Daten. Pro Dokumenttyp lässt sich die Auswahl auf abgleichbare Positionen beschränken und über „Alle anzeigen“ erweitern. Der Standardpfad ist geprüft. Für den aktivierten Filter fehlt der vollständige Durchlauf. [Dashboard für Bestellungen](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Herkunft eines Werts nachvollziehen.** Die Historie eines Kopffelds kann zeigen, wann Extraktion, Regel, Skript oder Stammdaten den Wert geliefert haben. Einzelne Abfolgen sind noch in Prüfung. Skripte können auf den Originalinhalt einer E-Rechnung zugreifen, auch auf Angaben, die in der Ansicht fehlen. Die Auswahl dieses Felds in den Regeleditoren ist noch in Prüfung.

## Partner und Consulting

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v1/de.mp4" %}

**Wie viel Zeit bleibt für die Beratung?** Eine Frage in Alltagssprache führt mit Company Brain zur passenden Stelle im hinterlegten Kundenleitfaden. Der DocBits-Chat hilft bei der Prüfung der Konfiguration. Über MCP lassen sich Feldziele vergleichen und offene Fragen für die Übergabe zusammenstellen. Der Kunde prüft den Empfang im ERP und gibt die Änderungen frei.

> Planbeispiel für eine wiederkehrende Einrichtung mit bestehender Infor-Verbindung, geprüftem Feldprofil und vorbereiteter Vorlage. Die Werte sind Schätzungen. Eine Zeitstudie steht noch aus.

| Manuell | Mit Chat | Mit MCP |
| ---: | ---: | ---: |
| 240 Min. | 175 Min. | 159 Min. |

Im Beispiel sinkt die geschätzte Zeit für den Feldabgleich von 60 auf 32 Minuten. Dieser Teil ist in der Gesamtrechnung bereits enthalten.

Bei zehn vollständigen Einrichtungen wären mit MCP rechnerisch 13,5 Stunden pro Monat frei. Vorbereitung und Nacharbeit sind noch abzuziehen.

[**Testing-Modul**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Ein gespeicherter Test lässt sich in DocBits oder über einen angebundenen MCP-Agenten wiederholt starten und auswerten. So entfällt das erneute Zusammenstellen der Prüfschritte. Dieser mögliche Zeitgewinn kommt in der Rechnung nicht vor. Juniors können in Alltagssprache fragen, statt Menüpfade und Feldnamen auswendig zu lernen.

Für das Infor-Beispiel müssen die Funktionen freigeschaltet und die nötigen Rechte vorhanden sein. Für den Teststart über MCP aktiviert ein Organisationsadmin unter **Einstellungen → Testing → Eingaben** die Option **Start von außen erlauben** und lässt den Tab offen.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Einstellungs-Assistent](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Verbesserungen

Im Layout-Editor lassen sich Änderungen rückgängig machen, wiederholen und in der Vorschau prüfen. Dashboard-Exporte enthalten Beträge als Zahlen und Datumsangaben als Excel-Datumswerte. So können Sie direkt rechnen und sortieren.

* **Layouts und Einstellungen.** Die Layoutübersicht öffnet ein bestehendes Layout, ohne ein neues anzulegen. Der Einstellungsassistent zeigt bei deaktivierten Einstellungen Zeitpunkt und Benutzer an, sofern diese Angaben in der Historie stehen.
* **eDocs und E-Mail-Konten.** Elektronische Dokumentformate sind nach Ländern gruppiert. Für XML, JSON und PDF gibt es eine Vorschau. Bei OAuth-E-Mail-Konten lässt sich das Client Secret in der Bearbeitungsansicht ersetzen. Die Oberfläche wurde geprüft. Ein Import nach dem Austausch steht noch aus.
* **Live Testing.** JSON-Testvorlagen lassen sich im angemeldeten Browser importieren. Ein Lauf kann auch über MCP starten. Nach Löschen, Rückgängig oder Umsortieren aufgezeichneter Schritte entsprechen die angezeigten Nummern dem Laufprotokoll. [Templates](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Performance

Die App ruft Abonnementdaten einmal pro Sitzung ab und lädt Guthaben erst bei Bedarf. Beim Speichern eines Dokuments leert DocBits gezielt die betroffenen Cache-Einträge und vermeidet eine doppelte Aufbereitung der extrahierten Werte.

In einem Sandbox-Test mit einem synthetischen Dokument von 10,02 MB benötigte die Datenaufbereitung **54,8 % weniger Zeit**. Die Ersparnis für das gesamte Dokument hängt von Größe, Regeln und Systemlast ab.

* **App-Start.** Zwei neue Sandbox-Sitzungen lösten jeweils einen Abruf der Abonnementdaten aus. Acht gemessene Abrufe dauerten 50–118 ms, im Mittel 77,9 ms. Erst die Verbrauchsansicht lädt das Guthaben.
* **Speichern großer Belege.** Im obigen Test sank die Aufbereitungszeit von 84,6–93,7 ms auf 36,9–41,0 ms. Bei 762 beobachteten Speichervorgängen auf der Sandbox trat kein Fehler bei der Datenbereinigung auf. Auf vier API-Instanzen wurde die gezielte Cache-Leerung bestätigt.
* **Parallele Verarbeitung.** Die API bündelt Abfragen zu Stammdaten-Aliasen und Validierungsregeln. Die automatische Skalierung berücksichtigt den Rückstau regulärer Aufgaben. Die Reparatur der Suchindizes läuft nach dem ersten Block weiter und überspringt Organisationen mit deaktivierter Vektorsuche. Die Auswirkungen auf Production lassen sich nach dem Wechsel messen.

## Fehlerbehebungen

* Bei CII-Rechnungen fließen Preiszuschläge in die Positionszuschläge und die Zuschlagssumme im Belegkopf ein.
* Die Einstellung zum Aufteilen per Barcode oder QR-Code bleibt nach dem Neuladen erhalten. Beim Scrollen im Filter „Zugewiesen an“ springt die Liste nicht mehr an den Anfang.
* Beim erneuten Import umfangreicher Bestellungen bleiben die Positionen erhalten. Erreicht ein Workflow die maximale Verschachtelungstiefe, zeigt DocBits den Grund für den Abbruch an.

* **Extraktion und Bestellabgleich.** Bei einem vorübergehenden Datenbank-Zeitlimit lädt die Extraktion die Feldstruktur erneut. Eine als Text gelieferte Mengentoleranz blockiert den Export nicht mehr. Auf Stage ließ sich dieselbe Bestellung mit 7.000 Positionen zweimal einlesen, ohne Positionen zu verlieren.
* **Dashboard und Lieferanten.** Ein Direktlink öffnet das Workflow-Protokoll auch dann, wenn der Beleg im Dashboard gerade nicht sichtbar ist. Der Dialog zum Anlegen eines Lieferanten öffnet sich auch nach dem Entfernen eines früher konfigurierten Zusatzfelds. Aufgabenansichten zeigen Tag und Monat in der lokalen Reihenfolge.
* **Berichte und Export.** Die Diagnosequote im Touchless-Bericht verwendet die vollständigen Zählerstände des Servers. Bei gesperrtem Doppelexport erklärt eine Meldung den geprüften Fehlerfall. Der Sammellauf für Dashboard-Exporte gibt seine Sperre vor dem Zeitlimit frei. Auf einem früheren Sandbox-Build liefen 472 Durchläufe in acht Stunden ohne Zeitüberschreitung.

## Das Release in Zahlen

* **1.804 releasebezogene Pull Requests** vom 17. November bis 11. Dezember, 18:05 Uhr MEZ. Davon entfallen 1.751 auf die 16 Servicehistorien und 53 auf das neue Company-Brain-Paket. Insgesamt wurden in den 17 Repositories 4.679 PRs gemergt, einschließlich Änderungen außerhalb dieser Builds.
* **15.392 Testdefinitionen kamen hinzu, 2.528 entfielen.** Damit enthalten die 16 Service-Repositories netto 12.864 zusätzliche Definitionen. In 594 unterschiedlichen QA-Protokollen finden sich 1.855 erstmals dokumentierte Testfall-IDs und 9.097 Prüfschritte mit Ergebnis.
* **Mindestens 486.712 automatisierte Testausführungen** auf den Sandbox-Umgebungen in der EU und den USA lieferten ein Ergebnis. 480.502 bestanden und 6.210 schlugen fehl. Weitere 7.701 wurden übersprungen. Wiederholungen über mehrere Builds sind enthalten. Bei 49.561 Ausführungen mit Ergebnis stimmte der getestete Commit oder Dateibaum mit einem der aufgeführten Versionsstände überein.

Für die endgültige Freigabe stehen unter anderem die Berechtigungen der zweiten Freigabestufe, die Wiederholung eines teilweise erfolgreichen Exports, die OCR-Verarbeitung sowie Aktivierung und organisationsgetrennter Quellenzugriff bei Company Brain zur Prüfung an.

## Versionsvergleich vom 11. Dezember

Beide Umgebungen melden 15/15 geladene Dienste. Ideas zeigt zusätzlich eine Version ohne Zustandsanzeige. Bei Auth Bridge unterscheiden sich die verglichenen Dateibäume nur in den Versions- und Deploymentmarkierungen. Die 53 PRs von Company Brain sind zusätzlich zu den Tabellenzeilen gezählt.

| Komponente | Production | Sandbox-Kandidat | Releasebezogene PRs |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Versionshinweise](README.md) · [VESTA November-Release V2611](vesta-hotfix-18-november-2026.md)

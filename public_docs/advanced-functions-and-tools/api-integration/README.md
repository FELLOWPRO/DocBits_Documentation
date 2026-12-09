# Ihre DocBits-API-Integration planen

Dieser Leitfaden unterstützt Systemintegratoren bei der Anbindung eines Kundensystems an DocBits. Er behandelt den Import von Lieferanten- und Bestelldaten sowie die Ausgabe verarbeiteter Dokumente und Daten. Die [ausführliche API-Anleitung](import-and-export.md) enthält Operationen, Beispiele und Vorsichtsmaßnahmen.

![Ablauf der DocBits-Integration von der Einrichtung bis zur Überwachung](../../.gitbook/assets/api-integration-overview-de.png)

| Schritt | Verantwortlich | Ergebnis |
| --- | --- | --- |
| 1. Umfang vereinbaren | Kunde, DocBits-Administrator und Integrator | Abgestimmte Umgebungen, Organisation, Datensätze, Dokumenttypen, Zuordnung und Verantwortlichkeiten. |
| 2. Verbinden | Administrator und Integrator | Funktionierende Testzugangsdaten und erfolgreicher lesender Verbindungstest. |
| 3. Lieferanten laden | Integrator und Verantwortlicher des Quellsystems | Zugeordnete Lieferantendatei, erfolgreicher Import und geprüfte Datensätze. |
| 4. Bestellungen laden | Integrator und Verantwortlicher des Quellsystems | Zugeordnete Köpfe und Positionen, verknüpfte Lieferanten und geprüfte Datensätze. |
| 5. Dokumente bei Bedarf hochladen | Integrator | Testdokument-IDs und geprüfter Verarbeitungsstatus. |
| 6. Fertige Dokumentdaten und Dateien übertragen | Administrator und Integrator | Vereinbarte Benachrichtigung, Abruf und Zielübertragung mit protokolliertem Ergebnis. |
| 7. Testen und betreiben | Kunde und Integrator | Abgenommene Testnachweise sowie Verantwortliche für Zeitplan, Überwachung und Wiederherstellung. |

## 1. Umfang und Übergabe vereinbaren

Der Kunde ist für Quell- und Zielsysteme und deren Zuordnungen verantwortlich. Der Integrator implementiert Anfragen, Transformationen, Wiederholungen und Überwachung. Vereinbaren Sie vor Beginn Umfang und Zuständigkeiten der Unterstützung durch DocBits.

Der DocBits-Administrator stellt bereit:

- API-Basis- und Swagger-URLs für Test und Produktion sowie die Organisations-ID und gegebenenfalls Suborganisations-ID.
- Einen separaten API-Schlüssel mit benötigten Rechten über einen freigegebenen sicheren Kanal und einen Verantwortlichen für Rotation und Widerruf.
- Dokumenttypen, Lieferanten- und Bestelldatensätze, Felddefinitionen und die Beziehung der Lieferantenkennungen in beiden Datensätzen.
- Den vereinbarten Benachrichtigungsauslöser, Payload, Empfängerauthentifizierung und Antwortvertrag sowie für den Dateizugriff das akzeptierte Token und die Dateiauswahl.
- Supportkontakt, Umgebungsbeschränkungen und erwartete Fehlerbehandlung.

Der Integrator dokumentiert die Zuordnung und prüft Annahmen mit repräsentativen Testdaten. Beachten Sie die [Einrichtungscheckliste](import-and-export.md#api-integration-mit-docbits-planen).

## 2. Verbinden und Swagger prüfen

Öffnen Sie Swagger für die gewählte Umgebung, autorisieren Sie sich mit `X-API-KEY` und rufen Sie lesend die Dokumenttypen ab. Prüfen Sie Organisation und Rechte vor jeder schreibenden Anfrage. Siehe [Verbindung und Beispiele](import-and-export.md#vorbereitung).

## 3. Lieferanten zuordnen und laden

Vereinbaren Sie stabile Lieferanten- und Kundenkennungen und ordnen Sie Quellfelder den DocBits-CSV-Spalten zu. Importieren Sie eine kleine Menge, prüfen Sie die Antwort und lesen Sie die Datensätze zurück. Klären Sie Aktualisierungen und den Umgang mit entfernten Lieferanten. Siehe [Lieferantenimport](import-and-export.md#import-lieferanten-und-bestellungen-senden).

## 4. Bestellungen zuordnen und laden

Ordnen Sie nach Prüfung der Lieferanten jeden Bestellkopf und jede Position zu, einschließlich stabiler Bestell- und Positionskennungen, Lieferantenreferenz, Menge, Einheit und Preis. Wiederholen Sie die Kopfdaten auf jeder Zeile. Prüfen Sie eine Bestellung mit zwei Positionen und die Lieferantenbeziehung. Vereinbaren Sie Erstladung, Delta-Updates und den Umgang mit entfernten oder geschlossenen Positionen. Siehe [Zuordnung und Abgleich](import-and-export.md#lieferanten-und-bestellungen-zuordnen).

## 5. Dokumente bei Bedarf hochladen

Wenn die Integration Dokumente an DocBits übergibt, laden Sie eine Testdatei hoch und speichern Sie ihre Dokument-ID. Prüfen Sie Verarbeitungsstatus und Fehler getrennt. Siehe [Upload und Status](import-and-export.md#dokumente-optional-hochladen-und-status-prüfen).

## 6. Dokumentdaten und Dateien abrufen und übertragen

Vereinbaren Sie, ob die Integration einen konfigurierten Export-Webhook mit Dokumentdaten oder eine separat konfigurierte Finished-Benachrichtigung mit ID empfängt. Vertrag und Zeitpunkt unterscheiden sich. Erstellen Sie einen Empfänger, rufen Sie bei Bedarf Daten und Datei ab, ordnen Sie sie dem Ziel zu und protokollieren Sie jedes Ergebnis anhand der Dokument-ID. Siehe [Webhook und Abruf](import-and-export.md#export-benachrichtigung-empfangen-und-dokument-abrufen).

## 7. Testen, planen und überwachen

Testen Sie normale und doppelte Benachrichtigungen, fehlenden Zugriff, ungültige CSV-Dateien, Aktualisierungen und Zielfehler. Vergleichen Sie Quell-, DocBits- und Zieldaten und protokollieren Sie IDs, Fehler und Wiederherstellung ohne Geheimnisse. Vereinbaren Sie vor Produktion Importzeitpläne, Verantwortliche für Alarme, Abgleich, sichere Wiederholungen und die Wiederaufnahme ausgebliebener Vorgänge. Siehe [Abgleich](import-and-export.md#zurücklesen-und-abgleichen) und [Fehlerbehebung](import-and-export.md#fehlerbehebung).

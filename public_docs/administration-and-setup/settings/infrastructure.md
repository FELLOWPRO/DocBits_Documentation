# Infrastruktur

Die Seite **Infrastructure** gibt Administratoren eine schreibgeschützte Übersicht darüber, wo jeder Teil der Plattform läuft (EU oder US), wie ein Dokument durch DocBits fließt und ob die Verarbeitung fehlerfrei läuft. Hier wird nichts konfiguriert; die einzigen Aktionen sind Links zu den Seiten, auf denen Sie etwas ändern (**Activate**, **Edit**), sowie die Schaltflächen **Refresh** oder **Retry**.

> **Zugriff:** Infrastructure ist eine reine Administratorenseite. Öffnen Sie **Einstellungen → Organisation & Zugriff → Infrastructure**.

Die Seite hat sechs Tabs. **Document flow** öffnet standardmäßig. Jeder Tab lässt sich direkt über einen Link öffnen, sodass andere Einstellungsseiten Sie an die richtige Stelle schicken können.

| Tab | Beantwortet |
|-----|---------|
| **Document flow** | Wie läuft ein Dokument durch DocBits, und welche optionalen Schritte sind für Ihre Organisation aktiv? |
| **Import channels** | Welche FTP-Ordner und E-Mail-Postfächer liefern Dokumente an Ihre Organisation? |
| **Search index** | Ist der Suchindex aktiv, und wie viele Ihrer Dokumente sind indexiert? |
| **Architecture** | Wo läuft jede Komponente, und sind die kritischen gesund? (Früher **Topology** genannt.) |
| **Processing** | Laufen die Schritte der Dokumentenverarbeitung, und staut sich die Arbeit? |
| **Scheduled Tasks** | Werden die wiederkehrenden Hintergrundaufgaben planmäßig ausgelöst? |

## Document flow

Der Tab **Document flow** zeigt ein statisches Diagramm des Wegs, den ein Dokument nimmt. Es ist nicht animiert.

* **Eingang:** **Email inbox**, **FTP folder** und **Web upload**. E-Mail und FTP zeigen einen Zähler wie „2 of 3 active“ oder „not set up“ sowie eine Regionsmarkierung; ein Klick darauf öffnet **Import channels**. Web upload ist immer eingeschaltet.
* **Stufen:** API, OCR, Extraction, PO Matching, Auto Accounting und Export.
* **Datenspeicher:** Eine Leiste darunter zeigt **Database** und **File storage**.

PO Matching und Auto Accounting sind optional. Beide tragen eine Markierung **Active** oder **Inactive**. Eine inaktive Stufe ist ausgegraut und bietet einen Link **Activate**: Für PO Matching führt er zu **Document Types**, für Auto Accounting zu den Moduleinstellungen **Order & Finance**.

## Import channels

Der Tab **Import channels** listet die Quellen auf, die Ihre Organisation speisen. Mit dem Umschalter oben zeigen Sie **FTP folder** oder **Email inbox** an. Die Schaltfläche **Edit** öffnet die Importeinstellungen, in denen Sie sie ändern.

* **FTP folder:** Ein Regionsbanner zeigt, ob das FTP-Ziel in der Region Ihrer Organisation läuft, und nennt den Zielhost. Darunter zeigt jede Quelle ihren Typ und die Server-URL, eine Markierung **Active** oder **Inactive**, das Importverzeichnis, das Archivverzeichnis, ob Unterordner einbezogen werden, und eine Regionsübersteuerung, falls eine gesetzt ist. Zugangsdaten werden nie angezeigt.
* **Email inbox:** Jedes Postfach zeigt seine Adresse, das Protokoll, den Ordner, ob es ein gemeinsames Postfach ist, und eine Markierung **Active** oder **Inactive**.

Ist nichts konfiguriert, sagt der Tab das. Schlägt das Laden fehl, verwenden Sie **Retry**.

## Search index

Der Tab **Search index** zeigt, wie weit Ihre Dokumente für die Suche indexiert sind.

* Ist das Modul für die Volltextsuche ausgeschaltet, weist ein Banner darauf hin, dass es nicht aktiv ist, und bietet **Activate**, was zu den Moduleinstellungen **Dashboards & Analytics** führt.
* Andernfalls zeigt der Tab den Weg von der Datenbank zum Suchindex mit Regionsmarkierungen und drei Abdeckungsbalken: **slim**, **text** und **vector**. Jeder Balken vergleicht die indexierten Dokumente mit den Dokumenten in der Datenbank und zeigt einen Prozentwert. Der Vektorbalken zeigt **off**, wenn die Vektorsuche für Ihre Organisation nicht aktiviert ist.
* Ein Hinweis erscheint, wenn Datenbank und Suchindex in unterschiedlichen Regionen laufen. Verwenden Sie **Retry**, wenn das Laden fehlschlägt.

## Architecture

Der Tab **Architecture** zeichnet die Plattform als Spuren von Komponentenkarten: Edge / Web, Core API, Import, Background Services, Modules, Data und Authentication. Pfeile zeigen die Verbindungen zwischen den Karten. Es gibt weder einen Ansichtsumschalter noch eine Live- oder Wiedergabesteuerung; das Diagramm ist eine Momentaufnahme beim Öffnen des Tabs.

Ein Banner oberhalb des Diagramms fasst die Regionsprüfung zusammen:

* **Green**: Alle Komponenten laufen in der Region Ihrer Organisation, und das Banner nennt diese Region (zum Beispiel **EU**). Es wird nicht angezeigt, solange ein Hinweis vorliegt.
* **Red**: Eine kritische Komponente läuft außerhalb der Region Ihrer Organisation („A component is in the WRONG region“).
* **Amber**: **Cross-region (non-blocking)** nennt unkritische Komponenten, die in einer anderen Region liegen. Das ist eine Regionsabweichung, kein Fehler.

Jede Karte zeigt den Komponentennamen und eine Regionsmarkierung, der Host steht in einem Tooltip. Kritische Komponenten (Database, Cache/Queue und Search Store) zeigen außerdem einen Statuspunkt: grün mit der Latenz in Millisekunden, wenn die Komponente antwortet, rot, wenn nicht.

| Markierung | Bedeutung |
|-------|---------|
| **EU ✓** / **US ✓** | Die Komponente läuft in der Region Ihrer Organisation. |
| **SHARED** | Eine globale Komponente wie das CDN, die keiner einzelnen Region zugeordnet ist. Das ist erwartet. |
| **EU ⓘ** / **US ⓘ** | Die Komponente läuft in einer anderen Region und wird als Hinweis gemeldet. |
| **EU ⚠** / **US ⚠** | Die Komponente läuft in einer anderen Region und wird als Fehler gemeldet. Melden Sie dies dem Support. |
| **N/A** | Die Region dieser Komponente ist nicht bekannt. |

### Optionale Module

Die Karten von Full-Text Search, DocFlow, Auto-Accounting und DocNet tragen eine Markierung **Active** oder **Inactive**. Ein inaktives Modul bietet **Activate**, was zu den Moduleinstellungen führt: **Dashboards & Analytics** für Full-Text Search, **Document Integration** für DocFlow und DocNet und **Order & Finance** für Auto-Accounting. PO Matching erscheint nur im Tab **Document flow**.

## Processing

Der Tab **Processing** zeigt, wann jeder Schritt der Dokumentenverarbeitung für Ihre Organisation zuletzt gelaufen ist. **Refresh** lädt die Zahlen neu.

| Spalte | Beschreibung |
|--------|-------------|
| **Process** | Der Verarbeitungsschritt: Document Processing, OCR, TR-OCR, Barcode Split, Barcode Extraction, Extraction und PO Match. Ein Schritt wird erst aufgelistet, wenn Daten für ihn vorliegen. |
| **Last run** | Wie lange der Schritt zuletzt gelaufen ist. Fahren Sie mit der Maus darüber, um den genauen Zeitstempel zu sehen. **Never run yet** bedeutet, dass noch kein Dokument diesen Schritt erreicht hat. |
| **Status** | Eine oder mehrere Markierungen (siehe unten). |

Die Statusmarkierungen sind unabhängige Signale, und die Zahlen zählen Aufgaben:

* Rote Markierung **Errors (N)**: `N` Aufgaben sind bei diesem Schritt in den letzten 24 Stunden fehlgeschlagen.
* Gelbe Markierung **In progress (N)**: `N` Aufgaben sind offen (ausstehend oder gestartet), unabhängig vom Alter. Aufgaben, die schon lange hängen, sind eingeschlossen; eine dauerhaft hohe Zahl ist daher eine Untersuchung wert.
* Grüne Markierung **OK**: keine Fehler in den letzten 24 Stunden und keine offenen Aufgaben.

Da Fehler und offene Aufgaben getrennt gezählt werden, kann ein Schritt beide Markierungen gleichzeitig zeigen.

## Scheduled Tasks

Der Tab **Scheduled Tasks** listet die wiederkehrenden Hintergrundaufgaben auf, die DocBits am Laufen halten, zum Beispiel Cache-Aktualisierungen, Statuswarnungen, Dokument-Timeouts und ausgehende Synchronisierungen. Diese Aufgaben gehören zur gesamten DocBits-Instanz, nicht zu Ihrer Organisation; die Liste ist daher für jede Organisation auf dieser Instanz dieselbe. **Refresh** lädt die Zahlen neu.

| Spalte | Beschreibung |
|--------|-------------|
| **Task** | Der Name der geplanten Aufgabe, wobei Trennzeichen durch Leerzeichen ersetzt sind. |
| **Last run** | Wie lange die Aufgabe zuletzt gelaufen ist. Fahren Sie mit der Maus darüber, um den genauen Zeitstempel zu sehen. **Never run yet** bedeutet, dass sie noch nicht ausgelöst wurde. |
| **Status** | Zustand des Zeitplans (siehe unten). |

| Status | Bedeutung |
|--------|---------|
| **On schedule** (grün) | Die Aufgabe läuft in ihrem erwarteten Intervall. |
| **Delayed** (rot) | Die nächste Ausführung ist überfällig. Untersuchen Sie das oder melden Sie es dem Support. |
| **Unknown** (grau) | Der Zustand des Zeitplans konnte nicht ermittelt werden. |

# Systemprotokolle

Ein Dokument fehlt nach dem Import oder sein Export ist fehlgeschlagen. Unter **Systemprotokolle** sehen Sie, welcher Dienst zu welchem Zeitpunkt eine Meldung geschrieben hat. Suchen Sie nach der Dokumentnummer und vergleichen Sie benachbarte Einträge. So erkennen Sie, ob der Fehler einmalig auftrat oder mehrere Dokumente betrifft.

## Zugriff und Übersicht

Mit [Administratorrechten](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md) öffnen Sie `/system-logs` in Ihrer DocBits-Umgebung oder suchen in der [globalen Schnellsuche](global-quick-search.md) nach **Systemprotokolle**. Ohne Zugriff wenden Sie sich über ein [Support-Ticket](technical-support-in-docbits/create-a-ticket.md) an den Support. Für die aktuelle Browsersitzung steht der [Debug Collector](debug-collector.md) zur Verfügung.

Die Reiter tragen auch bei deutscher Sprache englische Namen. Starten Sie mit **Log Entries**.

| Reiter | Funktion |
| --- | --- |
| **System Overview** | Überblick mit Beispielwerten zur Systemverfügbarkeit und Dokumentverarbeitung |
| **Performance Metrics** | Geplante Auswertungen nach Organisation und Lieferant sowie zu Engpässen |
| **Error Analysis** | Geplante Gruppierung wiederkehrender Fehler nach Häufigkeit |
| **Real-time Monitoring** | Geplante Live-Ansicht neuer Einträge |
| **Service Health** | Geplante Statusanzeigen einzelner Dienste |
| **Log Entries** | Protokolle suchen, einzelne Meldungen lesen und Daten exportieren |

<figure><img src="../../.gitbook/assets/system-logs-overview-de.png" alt="Systemprotokolle mit dem Reiter System Overview und der Anzeige HEALTHY"><figcaption><p>HEALTHY ist ein fester Beispielwert. Prüfen Sie konkrete Fehler unter Log Entries.</p></figcaption></figure>

## Einen Vorgang finden

1. Stellen Sie **Start** und **Ende** über die Kalendersymbole ein. Beim Öffnen umfasst die Suche die letzten sieben Tage.
2. Wählen Sie unter **Protokollebene** etwa **ERROR**. Wählen Sie unter **Service** den betroffenen Dienst. Die erste Abfrage gilt für `doc2-api`, auch wenn das Feld leer ist.
3. Geben Sie unter **Text suchen** eine Dokumentnummer oder Stapel-ID ein. Wählen Sie **Filter anwenden**. Mit **Löschen** setzen Sie die Filter auf die letzten sieben Tage zurück. Dabei werden keine Protokolle gelöscht.

<figure><img src="../../.gitbook/assets/system-logs-filters-de.png" alt="Datumsfelder, Protokollebene, Service, Textsuche und fünf Karten über den Spalten der Tabelle"><figcaption><p>Die Zahlen sind verdeckt. Für die Fehlersuche können Sie direkt die Karte Fehler wählen.</p></figcaption></figure>

## Zahlen und einzelne Meldungen lesen

Die Karten **Gesamtanzahl der Protokolle**, **Fehler**, **Warnungen**, **Info** und **Fehlersuche** berücksichtigen Dienst und Suchtext. Sie beziehen sich weiterhin auf sieben Tage, auch wenn Sie für die Liste andere Daten wählen. Klicken Sie auf eine Karte, um nach der entsprechenden Ebene zu filtern. Die Gesamtzahl hebt den Ebenenfilter auf.

Öffnen Sie in der **Tabellenansicht** eine Zeile. Vergleichen Sie Zeitstempel, Ebene, Dienst und vollständige Nachricht. Mit den Pfeilen wechseln Sie zum vorherigen oder nächsten Eintrag, mit **×** schließen Sie die Details. Unter der Tabelle ändern Sie die Anzahl der Einträge pro Seite und blättern weiter.

## Protokolle für den Support exportieren

Wechseln Sie zur **Rohdatenansicht**. Hier erscheinen dieselben Einträge als Text. Wählen Sie **Protokolle exportieren**, um die gefilterten Daten als Textdatei anzufordern.

<figure><img src="../../.gitbook/assets/system-logs-raw-de.png" alt="Schaltflächen zum Exportieren und Wechseln zwischen Tabellenansicht und Rohdatenansicht"><figcaption><p>Der Export ist in der Rohdatenansicht verfügbar.</p></figcaption></figure>

Prüfen Sie vor dem Anhängen, ob die Datei den richtigen Zeitraum und die benötigten Meldungen enthält. Entfernen Sie vertrauliche Angaben. Falls die Liste nicht geladen werden konnte, geben Sie im Ticket den Zeitpunkt, den Dienst und die angezeigte Fehlermeldung an.

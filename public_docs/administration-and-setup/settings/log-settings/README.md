# Aktivitätsprotokollierung

<figure><img src="../../../.gitbook/assets/activity_logging-de.png" alt="Deutsche Protokollfilter für Zeitbereich, Schweregrad und Service"><figcaption><p>Deutsche Filter der Protokollansicht. Die technischen Schweregrade Debug, Info, Warning und Error bleiben unverändert.</p></figcaption></figure>

Die Aktivitätsprotokollierung bietet eine Echtzeitsicht auf Systemereignisse über alle DocBits-Dienste hinweg. Verwenden Sie sie, um die Verarbeitungsaktivität zu überwachen, Fehler zu beheben und das Systemverhalten zu prüfen. Typische Fragen, die sie beantwortet: Warum ist der Import oder Export eines Dokuments fehlgeschlagen? Welcher Dienst hat wann einen Fehler gemeldet?

Öffnen Sie sie unter **Einstellungen → System & Administration → Aktivitätsprotokollierung**. Die Seite steht Administratoren zur Verfügung.

## Verwandte Seiten

| Seite | Was sie zeigt |
|------|---------------|
| [Analytics](analytics.md) | Diagramme und Kennzahlen zum System, erreichbar über das Banner auf dieser Seite. |
| [Access Audit](access-audit.md) | Wer wann auf was zugegriffen hat. |
| [Aufgabenverwaltung](task-management.md) | Geplante Hintergrundaufgaben und ihre Laufzeiten. |
| [Datensynchronisation](data-synchronization.md) | Wann Stammdaten zuletzt synchronisiert wurden. |
| [Volltextsuche-Einstellungen](fulltext-search-settings.md) | Was DocBits für die Suche indexiert. |

## Analysebanner

Oben auf der Seite verlinkt ein Banner auf das **Analyse-Dashboard** mit Diagrammen, Kennzahlen und Echtzeit-Monitoring.

## Filter

| Filter | Beschreibung |
|--------|-------------|
| **Zeitbereich** | Wählen Sie ein Zeitfenster (z. B. Heute, Letzte 7 Tage, Letzte 30 Tage). |
| **Schweregrad** | Schalten Sie Schweregrade ein oder aus: **Fehlersuche**, **Info**, **Warnung**, **FEHLER**. Jeder Chip zeigt die aktuelle Anzahl. |
| **Service** | Filtern Sie Protokolle nach Dienst (z. B. api, auth, api-service). |
| **Protokolle durchsuchen** | Freitextsuche in den Protokollmeldungen. |

## Protokolltabelle

| Spalte | Beschreibung |
|--------|-------------|
| **Zeitstempel** | Datum und Uhrzeit des Ereignisses. Sortierbar. |
| **Schweregrad** | Farbig codiertes Badge: Info (blau), Warning (gelb), Error (rot), Debug (grau). |
| **Service** | Der Dienst, der das Protokoll erzeugt hat (z. B. api, auth, ocr, export). |
| **Nachricht** | Die vollständige Protokollmeldung mit Ereignisdetails. |

Die Ergebnisse sind seitenweise aufgeteilt — navigieren Sie mit den Steuerelementen am unteren Rand durch die Seiten.

## Protokolldetails

Wählen Sie eine Protokollzeile aus, um die Detailansicht zu öffnen. Die Zusammenfassung zeigt Schweregrad, Zeitstempel, Service und Protokoll-ID, darunter die Ereignismeldung.

Der Bereich **Protokolldetails** enthält das vollständige Ereignis als formatiertes JSON. Je nach Ereignis können Metadaten wie Quelle, Umgebung, Benutzer, Ressource, Aktion sowie Netzwerk- oder Clientinformationen enthalten sein. Felder ohne Wert können als `null` erscheinen.

Wählen Sie das Kopiersymbol unten rechts in **Protokolldetails**, um den vollständigen JSON-Datensatz in die Zwischenablage zu kopieren. Über den Zurück-Pfeil neben **Aktivitätsprotokollierung** kehren Sie zur Liste zurück.

## Aktionen in der Fußzeile

| Aktion | Beschreibung |
|--------|-------------|
| **Auto-refresh** | Schalter, um die Protokollansicht in regelmäßigen Abständen automatisch zu aktualisieren. |
| **Refresh Now** | Die Protokolldaten manuell aktualisieren. |
| **Export JSON** | Die aktuell gefilterten Protokolle als JSON-Datei exportieren. Setzen Sie zuerst die Filter, um nur zu exportieren, was Sie benötigen. |
| **Download Logs** | Die vollständigen Protokolldaten unabhängig von den Filtern herunterladen. |

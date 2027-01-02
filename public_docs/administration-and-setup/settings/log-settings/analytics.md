# Analytik

> **Die frühere Analyseseite wurde ersetzt.** Die Adresse `/settings/analytics` öffnet jetzt unter **Aktivität & Audit** den Reiter **Anmeldungen**. Wie Sie fehlgeschlagene Anmeldeversuche prüfen, erfahren Sie unter [Anmeldungen](../global-settings/groups-users-and-permissions/users/login-analytics.md).

<figure><img src="../../../.gitbook/assets/users-signins-20261207-de.png" alt="Anmeldungen pro Tag mit einer Liste der einzelnen Versuche und ihrer Ergebnisse"><figcaption><p>Wählen Sie einen Zeitraum und filtern Sie die Liste nach Ergebnis.</p></figcaption></figure>

**Frühere Ansicht**

Die folgenden Abschnitte helfen Ihnen, ältere Berichte einzuordnen. In der früheren Ansicht konnten Administratoren Protokolle, Anmeldeversuche und API-Nutzung auswerten. Über **View Event Logs** ließen sich einzelne Ereignisse prüfen.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-de-20261030-final.png" alt="Frühere Analyseseite mit vier Reitern, Protokollfiltern und vier Kennzahlen"><figcaption><p>Archivbild mit Beispieldaten aus der früheren Analyseseite.</p></figcaption></figure>

## Reiter

| Reiter | Beschreibung |
|--------|--------------|
| **Logs Analytics** | Verteilung der Protokollschweregrade, Zeitverlauf und Aufschlüsselung nach Dienst. |
| **Auth Security** | Authentifizierungsereignisse, Anmeldeversuche und Sicherheitskennzahlen. |
| **API Metrics** | API-Anfragevolumen, Antwortzeiten und Fehlerraten. |
| **Executive Dashboard** | Übergeordnete Übersicht für Organisationsadministratoren; die Verfügbarkeit hängt von Ihrer Rolle ab. |

Die Reiter besitzen eigene Zeitraumeinstellungen. Prüfen Sie den ausgewählten Zeitraum nach einem Reiterwechsel erneut.

## Protokollfilter

| Filter | Beschreibung |
|--------|--------------|
| **Time Range** | Wählen Sie **Last Hour**, **Today**, **Last 7 Days**, **Last 30 Days** oder **Custom**. Bei der benutzerdefinierten Auswahl erscheinen Felder für Start- und Enddatum mit Uhrzeit. |
| **Severity** | Klicken Sie auf **Debug** (Debug), **Info**, **Warning** oder **Error**, um die jeweilige Stufe ein- oder auszuschließen. Eine Zahl am Filter zeigt die aktuelle Anzahl. |
| **Service** | Wählen Sie einen oder mehrere Dienste, deren Ereignisse Sie untersuchen möchten. |

## Zusammenfassungskarten

Unter den Protokollfiltern erscheinen vier Zusammenfassungskarten:

| Karte | Beschreibung |
|-------|--------------|
| **Peak Activity** | Zeitpunkt mit dem höchsten Protokollvolumen und die zugehörige Anzahl. |
| **Errors** | Anzahl der Fehler im ausgewählten Zeitraum. |
| **Warnings** | Anzahl der Warnungen im ausgewählten Zeitraum. |
| **Top Source** | Dienst mit den meisten Protokollen und deren Anzahl. |

## Real User Monitoring (RUM)

Wenn Browser-Telemetrie verfügbar ist, zeigt der RUM-Bereich Leistungskennzahlen des Frontends. Die verfügbaren Daten hängen von Umgebung und Zeitraum ab. Ein leeres Diagramm, ein Hinweis auf fehlende Daten oder ein Ladeplatzhalter ist kein Messergebnis.

## Protokolldiagramme und Downloads

Wählen Sie in **Logs Analytics** eine der drei Diagrammansichten:

| Ansicht | Beschreibung |
|---------|--------------|
| **Severity** | Kreisdiagramm zur Verteilung der Protokollstufen. |
| **Timeline** | Liniendiagramm zum Protokollvolumen im Zeitverlauf. |
| **Service** | Balkendiagramm mit der Aufschlüsselung nach Dienst. |

Öffnen Sie im **Timeline**-Diagramm das Menü oben rechts und wählen Sie **Download SVG**, **Download PNG** oder **Download CSV**. Diese Optionen beziehen sich auf das angezeigte Diagramm; andere Diagramme bieten möglicherweise keine entsprechende Werkzeugleiste.

Wenn ein Diagramm keine verfügbaren Daten meldet, versuchen Sie einen größeren **Time Range** oder weniger **Severity**-Filter.

## JS-Fehler mit Stack-Traces

Wenn diese Karte verfügbar ist, kennzeichnet ihr Umgebungshinweis den Geltungsbereich der Fehler, beispielsweise **dev only**. Die Karte listet aktuelle Browser-Ausnahmen auf, begrenzt auf 24 Stunden. **Copy all JSON** kopiert die aktuell in dieser Karte geladenen Einträge, nicht das vollständige Ereignisprotokoll. Ohne Einträge ist die Schaltfläche deaktiviert.

Klicken Sie bei einem vorhandenen Eintrag auf die Meldung, um den Stacktrace aufzuklappen. Über die Zeilenaktionen kopieren Sie diesen Eintrag als JSON oder seinen Stacktrace. Ein Trace-Link erscheint nur, wenn der Eintrag eine Trace-ID besitzt.

**Passende Anleitungen** · [Aktivitätsprotokollierung](README.md)

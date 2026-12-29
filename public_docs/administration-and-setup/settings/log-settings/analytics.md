# Analytik

> **This page describes a screen that DocBits no longer shows.** DocBits hat die Seite **Analytics** durch **Activity & Audit** ersetzt, und `/settings/analytics` öffnet dort jetzt den Tab **Sign-ins**. Siehe [Anmelde-Analyse](../global-settings/groups-users-and-permissions/users/login-analytics.md). Die Abschnitte unten beschreiben den alten Bildschirm.

Öffnen Sie als Organisationsadministrator **Settings → Activity Logging → Analytics**. Die Seite bündelt Protokollaktivität, Authentifizierungsereignisse, API-Nutzung und eine Übersicht für die Leitung. Beginnen Sie mit **Logs Analytics**. Über **View Event Logs** öffnen Sie die Ereignisliste, um einen einzelnen Eintrag zu untersuchen.

<figure><img src="../../../.gitbook/assets/dbdc-13-analytics-overview-de-20261030-final.png" alt="Aktuelle deutsche Dev-Ansicht der Analytik mit vier Reitern, Zeitbereich, Schweregrad- und Service-Filtern sowie vier Zusammenfassungskarten"><figcaption><p>Aktuelle deutsche Dev-Ansicht. Die Zahlen stammen aus der Testumgebung und weichen in Ihrer Organisation ab.</p></figcaption></figure>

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

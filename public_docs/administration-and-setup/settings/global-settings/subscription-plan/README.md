# Abonnement-Plan

## Video-Tutorial: Unternehmen, Abonnement und Audit

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/de.mp4" %}
Unternehmensinformationen, Abonnement-Plan und Audit-Protokoll in DocBits
{% endembed %}

Das Video zeigt die Unternehmensinformationen und -präferenzen, den Abonnement-Plan, die Anmeldeaktivität und das Audit-Protokoll.

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Abonnement-Plan"><figcaption><p>Seite „Abonnement-Plan“</p></figcaption></figure>

Die Seite **Abonnement-Plan** bietet Administratoren einen vollständigen Überblick über das DocBits-Abonnement an einem Ort: den Plan selbst, die für Ihre Organisation aktivierten App- und Funktions-Abonnements sowie Ihren Token-Verbrauch. Sie öffnen sie über **Einstellungen → Organisation & Zugriff → Abonnement-Plan**.

> **Zugriff:** Die Seite steht nur Administratoren zur Verfügung.

Die Seite hat vier einklappbare Abschnitte. **Funktions-Abonnements** und **Nutzungsanalyse** sind beim Öffnen aufgeklappt; **Abonnement-Plan** und **Nutzung des Abonnements** sind zunächst zugeklappt. Zwei Abschnitte zeigen den Verbrauch: Die **Nutzungsanalyse** vergleicht Ihren Verbrauch mit dem enthaltenen Kontingent und warnt Sie, bevor es aufgebraucht ist, und die **Nutzung des Abonnements** listet den Verbrauch je Zeitraum im Detail auf.

## Abonnement-Plan

Dieser Abschnitt ist zunächst zugeklappt. Er zeigt eine Karte je Kernabonnement. Die Kopfzeile der Karte ist der Planname des Abonnements (zum Beispiel **DocBits**) mit der Zahl der verbleibenden Tage sowie dem Start- und Enddatum. Ohne Abonnement steht auf der Karte **Kein Abonnement**. Darunter folgen drei Karten mit aktuellen Zahlen Ihrer Organisation, jeweils mit einer Zeile **Anzahl**:

| Karte | Beschreibung |
|------|-------------|
| **Benutzer** | Anzahl der Benutzer in Ihrer Organisation. |
| **Unterorganisation** | Anzahl der Unterorganisationen. |
| **Lieferanten** | Anzahl der Lieferanten (Lieferantenorganisationen, die für Sie freigegeben sind). |

## Funktions-Abonnements

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Funktions-Abonnements"><figcaption></figcaption></figure>

Dieser Abschnitt ist standardmäßig aufgeklappt. Er listet eine feste Menge von 11 DocBits-Apps und -Funktionen auf und zeigt, ob jede für Ihre Organisation abonniert ist: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector und DocScan.

| Spalte | Beschreibung |
|--------|-------------|
| **App** | Die DocBits-App oder -Funktion. |
| **Abonnement** | Der abonnierte Plan für diese App oder **Nicht abonniert**. |
| **Status** | Siehe die Statustabelle unten. |
| **Start / Ende** | Der Abonnementzeitraum (zwei Spalten). |
| **Verbleibende Tage** | Tage bis zum Enddatum. |
| **Aktionen** | Zeilenmenü (drei Punkte). Die Einträge hängen vom Status der App ab, siehe unten. |

| Status | Bedeutung |
|--------|-----------|
| **Aktiv** | Das Abonnement läuft und verlängert sich automatisch. |
| **Wird gekündigt** | Das Abonnement ist noch aktiv, aber die automatische Verlängerung ist ausgeschaltet, sodass es am Enddatum endet. |
| **Abgelaufen** | Das Abonnement ist nicht mehr aktiv. |
| **Keines** | Die App wurde noch nie abonniert. |

### Aktionen je App

| Aktion | Wird angezeigt, wenn | Was sie bewirkt |
|---|---|---|
| **Abonnieren** | Der Status **Keines** oder **Abgelaufen** ist | Öffnet den Dialog **Wählen Sie Ihren Tarif**. |
| **Verwalten** | Der Status **Aktiv** ist | Öffnet denselben Dialog, um den Plan dieser App zu ändern. |
| **Abonnement fortsetzen** | Der Status **Wird gekündigt** ist | Reaktiviert das Abonnement sofort, sodass es weiterläuft, statt zu enden. |
| **Vertragsbeginn ändern** | Die App ein Abonnement hat, und nur für globale DocBits-Administratoren | Ändert das Datum, ab dem verbleibende Token je Vertragsjahr gezählt werden. |

Der Dialog **Wählen Sie Ihren Tarif** zeigt eine Karte je verfügbarem Plan mit Name und Laufzeit in Tagen. Ein Kennzeichen markiert den Plan, der aktuell **Aktiv** ist, und den Plan, der **Empfohlen** wird. Mit **Abbrechen** verlassen Sie den Dialog ohne Änderungen.

> **Warnung:** **Bestätigen** in diesem Dialog legt ein echtes Abonnement für Ihre Organisation an oder ändert es. Verwenden Sie es nicht, um die Seite zu erkunden.

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-de.png" alt="Funktions-Abonnements mit geöffnetem Aktionsmenü einer App und dem Eintrag „Verwalten“"><figcaption><p>Das Aktionsmenü einer App. Verwenden Sie „Bestätigen“ im Tarifdialog nicht, nur um die Seite zu erkunden.</p></figcaption></figure>

Ein Abonnement, das gekündigt wird, bleibt bis zu seinem Enddatum aktiv. Prüfen Sie das Enddatum, bevor Sie eine App kündigen, von der Ihre Prozesse abhängen.

## Nutzungsanalyse

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Nutzungsanalyse"><figcaption><p>Karte Nutzungsanalyse</p></figcaption></figure>

Dieser Abschnitt ist standardmäßig aufgeklappt. Er zeigt, wie viel des enthaltenen Token-Kontingents Ihre abonnierten Apps im aktuellen Abrechnungszeitraum verbraucht haben. Die Kopfzeile nennt diesen Zeitraum, zum Beispiel `Current billing period: Jan 1, 2026 – Dec 31, 2026`. Der Zeitraum ist Ihr Vertragsjahr: Er läuft von einem Jahrestag des Abonnementstarts bis zum nächsten und ist daher nur dann ein Kalenderjahr, wenn der Vertrag am 1. Januar beginnt. Berücksichtigt werden nur die eigenen, nicht abgelaufenen Abonnements Ihrer Organisation.

Jede App mit Token-Kontingent hat eine Zeile:

| Element | Beschreibung |
| ------- | ------------ |
| **App** und Plan | Die App und das Abonnement, zu dem das Kontingent gehört (z. B. AI Workforce, DocNet). |
| Fortschrittsbalken | Anteil der bereits verbrauchten enthaltenen Token. |
| Nutzungstext | Verbrauchte Token vom enthaltenen Umfang mit Prozentangabe, z. B. `5,040,000 of 12,000,000 tokens used (42%)`. |
| Status | **Im Rahmen**, **Nähert sich dem Limit** ab 80 % des enthaltenen Umfangs oder **Über dem Limit** ab 100 %. |

Liegt eine Zeile über dem Limit, ergänzt sie eine Zeile, die angibt, um wie viele Token der enthaltene Umfang überschritten ist. Ist die Nutzung für ein Abonnement noch nicht berechnet, weist die Zeile darauf hin, dass für dieses Abonnement noch keine Nutzung verfügbar ist, und schlägt das Laden fehl, zeigt die Karte an, dass die Nutzungsdaten nicht geladen werden konnten und Sie es später erneut versuchen sollen. Die Fußnote der Karte nennt die Schwellen: Warnung ab 80 % des enthaltenen Umfangs, über dem Limit ab 100 %.

Die Seite meldet nur den Status. Diese Dokumentation trifft keine Aussage dazu, was mit der Verarbeitung geschieht, wenn ein Limit überschritten wird; fragen Sie Ihren DocBits-Ansprechpartner, wenn der Vertrag Folgen festlegt.

### Nutzung der letzten sechs Monate

Das Diagramm unter den Zeilen zeigt den monatlichen Token-Verbrauch einer einzelnen App, für den aktuellen Monat und die fünf Monate davor. Wählen Sie die App in der Liste **App** über dem Diagramm.

Trägt kein Abonnement ein Token-Kontingent, zeigt die Karte an, dass es kein aktives Abonnement mit Token-Kontingent gibt, und das Diagramm zeigt an, dass in den letzten sechs Monaten keine Nutzung erfasst wurde.

## Nutzung des Abonnements

Der Abschnitt **Nutzung des Abonnements** (Untertitel: Überwachen Sie Ihre Token- und Workflow-Nutzung) ist zunächst zugeklappt. Öffnen Sie ihn, um zu sehen, was Ihre Organisation in einem Zeitraum verbraucht hat.

<figure><img src="../../../../.gitbook/assets/subscriptions_usage.png" alt="Nutzung des Abonnements"><figcaption></figcaption></figure>

| Spalte | Beschreibung |
| --- | --- |
| **Typ** | Die Nutzungskategorie. **Dokument** wird immer aufgeführt. **Workflow**, **Erweiterter Workflow** und **DocNet** werden nur aufgeführt, wenn die jeweilige Funktion für Ihre Organisation eingeschaltet ist. |
| **Von / Bis** | Der Zeitraum, für den die Nutzung ausgewiesen wird. |
| **Verbrauchte Tokens** | Im Zeitraum verbrauchte Tokens. |
| **Verbleibende Token** | Das verbleibende Guthaben Ihres aktiven Abonnements. Dieser Wert hängt nicht vom gewählten Zeitraum ab und kann negativ sein, wenn mehr Token verbraucht wurden als enthalten waren. |

Standardmäßig umfasst die Tabelle den aktuellen Kalendermonat. Mit **Wählen Sie** öffnen Sie einen Kalender und wählen einen anderen Bereich; bestätigen Sie mit **OK** (oder verlassen Sie ihn mit **Schließen**). Die Auswahl eines einzelnen Tages weist nur diesen Tag aus. Zum Sortieren klicken Sie auf den kleinen Pfeil nach oben oder unten neben der Beschriftung von **Typ**, **Von**, **Bis** oder **Verbleibende Token**; ein Klick auf die Beschriftung selbst sortiert nicht.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-de.png" alt="Tabelle „Nutzung des Abonnements“ mit geöffnetem Kalender zur Zeitraumauswahl"><figcaption><p>Der Kalender zur Auswahl eines anderen Zeitraums.</p></figcaption></figure>

**Passende Anleitungen** · [Globale Einstellungen](../README.md)

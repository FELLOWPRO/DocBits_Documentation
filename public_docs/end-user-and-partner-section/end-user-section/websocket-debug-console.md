# WebSocket-Verbindung prüfen

Neue Dokumente erscheinen erst nach dem Neuladen des [Dashboards](dashboard/README.md)? Wenn Zähler oder Listen stehen bleiben, können Administratoren mit der **WebSocket Debug Console** prüfen, ob Live-Aktualisierungen ankommen. Öffnen Sie die Konsole zur Fehlersuche oder auf Bitte des Supports.

## Konsole öffnen

Melden Sie sich als Administrator an. Suchen Sie in der Schnellsuche nach **WebSocket Debug Console** oder öffnen Sie `/debug-websocket` in Ihrer Umgebung, beispielsweise `https://sandbox.docbits.com/debug-websocket`. Für allgemeine Verbindungsprobleme erfasst der [Debug Collector](debug-collector.md) auch Netzwerkanfragen, Fehler und Umgebungsdaten der Sitzung.

<figure><img src="../../.gitbook/assets/diagnostic-socket-de-20261231.png" alt="WebSocket Diagnostics mit Verbindungsstatus, Authentifizierung, Datenquelle und manuellen Tests"><figcaption><p>Auch bei deutscher Sprache erscheinen die Schaltflächen auf Englisch. Verbindungsdetails und Sitzungswerte sind verdeckt.</p></figcaption></figure>

## Verbindung und Datenfluss unterscheiden

Lesen Sie unter **WebSocket Diagnostics** diese drei Angaben zusammen.

1. **Connection Status** zeigt die Adresse und den Zustand der Verbindung. Bei **Connecting...** läuft der Aufbau, bei **Connected** ist die Verbindung offen und bei **Error** liegt ein Fehler vor.
2. **Authentication** zeigt den Anmeldestatus und die Länge des Tokens. Erscheinen **Connected** und **Not authenticated** gleichzeitig, besteht eine Verbindung ohne bestätigte Sitzung. Das kann ausbleibende Updates erklären.
3. **Dashboard Data Flow** nennt Datenquelle, letzte Aktualisierung, Dokumentenzahl und das interne Datenflag. Bei **HTTPS API** ruft das Dashboard Daten über einzelne Anfragen ab. Bei **WebSocket** nutzt es die Live-Verbindung.

**Real-time Logs (Last 10)** zeigt bis zu zehn Meldungen, die neueste zuerst. Blau kennzeichnet Informationen, Grün Erfolge, Orange Warnungen und Rot Fehler. Sichern Sie relevante Meldungen, bevor Sie die Liste für einen neuen Versuch mit **Clear Logs** leeren.

## Einen Fehler eingrenzen

| Unter Manual Testing | Was Sie prüfen können |
| --- | --- |
| **Test WebSocket Connection** | Stellt die Verbindung neu her und protokolliert das Ergebnis. Prüfen Sie erneut die Authentifizierung. |
| **Request Dashboard Data** | Fordert Dashboard-Daten über die Verbindung an. Vergleichen Sie die Antwort mit den erwarteten Dokumenten. |
| **Export Diagnostics** | Lädt eine JSON-Datei mit Verbindungsstatus, letzten Meldungen und Datenfluss herunter. |

Unter **Live Testing** können Sie einzelne Schritte gezielt prüfen.

- **WebSocket Endpoint** zeigt die verwendete Adresse. **Test Endpoint Accessibility** sendet eine normale Webanfrage. Ein erreichbarer Server allein bestätigt noch keine Live-Übertragung.
- Unter **Dashboard Data Request** geben Sie bei Bedarf Filter im JSON-Format ein. Mit `{}` testen Sie ohne zusätzliche Filter. Meldet die Antwort null Dokumente, prüfen Sie zuerst den Organisationskontext, Ihre Sichtrechte und die Filter.
- Unter **Channel Subscription** melden Sie sich mit **Subscribe** am Kanal an oder mit **Unsubscribe** ab. Der Standardkanal heißt `dashboard`. Ohne aktives Abonnement erhalten Sie darüber keine Updates.
- **Last Response** zeigt die letzte Antwort im JSON-Format einschließlich Zeitangaben und etwaiger Fehler.

## Ergebnisse an den Support weitergeben

Prüfen Sie nach dem Verbindungstest und der Datenanforderung die neuesten Meldungen. Entfernen Sie vertrauliche Angaben aus dem Export und aus kopierten Antworten. Fügen Sie die benötigten Informationen beim [Erstellen eines Tickets](technical-support-in-docbits/create-a-ticket.md) zusammen mit dem Zeitpunkt und dem erwarteten Ergebnis hinzu.

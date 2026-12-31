# De WebSocket-verbinding controleren

Verschijnen nieuwe documenten pas op het [dashboard](dashboard/README.md) nadat je de pagina opnieuw hebt geladen? Als lijsten of tellers niet meer worden bijgewerkt, kunnen beheerders **WebSocket Debug Console** gebruiken voordat ze een ticket aanmaken of op verzoek van de ondersteuning.

## De console openen

Meld je aan als beheerder. Zoek via de snelzoekfunctie naar **WebSocket Debug Console** of open `/debug-websocket` in je omgeving, bijvoorbeeld `https://sandbox.docbits.com/debug-websocket`. Voor andere verbindingsproblemen legt de [debugverzamelaar](debug-collector.md) netwerkverzoeken, fouten en omgevingsgegevens van de sessie vast.

<figure><img src="../../.gitbook/assets/diagnostic-socket-nl-20261231.png" alt="WebSocket Diagnostics met verbindingsstatus, authenticatie, gegevensbron en handmatige tests"><figcaption><p>De knoppen blijven Engelstalig in het Nederlandse profiel. Bepaalde verbindings- en sessiegegevens zijn afgeschermd.</p></figcaption></figure>

## Nagaan of er gegevens binnenkomen

Vergelijk in **WebSocket Diagnostics** drie indicatoren.

1. **Connection Status** toont het adres en de status. **Connecting...** betekent dat de browser verbinding probeert te maken. **Connected** geeft een open verbinding aan en **Error** een fout.
2. **Authentication** toont of de sessie is geauthenticeerd en hoe lang het token is. Bij **Connected** en **Not authenticated** is de verbinding open maar is de sessie nog niet geauthenticeerd. Dit kan verklaren waarom updates uitblijven.
3. **Dashboard Data Flow** vermeldt de gegevensbron, de laatste update, het aantal documenten en de stand van de interne indicator. Bij **HTTPS API** haalt het dashboard gegevens met losse verzoeken op. Bij **WebSocket** gebruikt het de realtimeverbinding.

**Real-time Logs (Last 10)** toont maximaal tien berichten met het nieuwste bovenaan. Blauw staat voor informatie, groen voor succes, oranje voor een waarschuwing en rood voor een fout. Bewaar relevante berichten voordat je de lijst met **Clear Logs** wist en het probleem opnieuw oproept.

## Tests uitvoeren

| Knop onder Manual Testing | Resultaat |
| --- | --- |
| **Test WebSocket Connection** | Bouwt de verbinding opnieuw op en legt het resultaat vast. Controleer de authenticatie opnieuw. |
| **Request Dashboard Data** | Vraagt de dashboardgegevens via de realtimeverbinding op. Vergelijk het antwoord met de verwachte documenten. |
| **Export Diagnostics** | Downloadt een JSON-bestand met de verbindingsstatus, recente berichten en de gegevensstroom. |

Onder **Live Testing** kun je elke stap afzonderlijk controleren.

- **WebSocket Endpoint** toont het gebruikte adres. **Test Endpoint Accessibility** stuurt een gewoon webverzoek. Een antwoord van de server garandeert niet dat updates aankomen.
- Vul bij **Dashboard Data Request** eventuele filters in als JSON. Gebruik `{}` voor een test zonder extra filters. Controleer de organisatie, rechten en filters als het antwoord nul documenten vermeldt.
- Bij **Channel Subscription** meld je je met **Subscribe** aan voor het kanaal en met **Unsubscribe** weer af. Het standaardkanaal is `dashboard`. Zonder abonnement ontvang je de updates van het kanaal niet.
- **Last Response** toont het laatste antwoord als JSON met het tijdstip en eventuele fouten.

## Ondersteuning aanvragen

Bekijk na de verbindingstest en het gegevensverzoek de recente berichten. Verwijder vertrouwelijke gegevens uit de export en uit gekopieerde antwoorden. Vermeld bij het [aanmaken van een ticket](technical-support-in-docbits/create-a-ticket.md) het tijdstip, het verwachte resultaat en het waargenomen resultaat. Voeg de relevante gegevens bij.

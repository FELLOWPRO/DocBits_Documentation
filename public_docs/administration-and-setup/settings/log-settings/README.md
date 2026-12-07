# Activiteitenlogboek

Activity Logging biedt een realtime overzicht van systeemgebeurtenissen in alle DocBits-services. Gebruik het om verwerkingsactiviteit te bewaken, fouten op te sporen en systeemgedrag te auditen. Typische vragen die het beantwoordt: Waarom is een document niet geïmporteerd of geëxporteerd? Welke service heeft een fout gemeld en wanneer?

Open het via **Settings → System & Administration → Activity Logging**. De pagina is beschikbaar voor beheerders.

## Gerelateerde pagina's

| Pagina | Wat het toont |
|------|---------------|
| [Analytics](analytics.md) | Grafieken en metrics over het systeem, bereikbaar via de banner op deze pagina. |
| [Access Audit](access-audit.md) | Wie wanneer waartoe toegang had. |
| [Taakbeheer](task-management.md) | Geplande achtergrondtaken en hun uitvoertijden. |
| [Gegevenssynchronisatie](data-synchronization.md) | Wanneer stamgegevens voor het laatst zijn gesynchroniseerd. |
| [Instellingen voor zoeken in volledige tekst](fulltext-search-settings.md) | Wat DocBits voor zoeken indexeert. |

## Analytics-banner

Bovenaan de pagina verwijst een banner naar het **Analysedashboard** voor grafieken, metrics en realtime monitoring.

## Filters

| Filter | Beschrijving |
|--------|-------------|
| **Tijdsbereik** | Selecteer een tijdvenster (bijv. Today, Last 7 Days, Last 30 Days). |
| **Ernst** | Schakel ernstniveaus in of uit om ze op te nemen of uit te sluiten: **Foutopsporing**, **Informatie**, **Waarschuwing**, **Fout**. Elke chip toont het huidige aantal. |
| **Dienst** | Filter logboeken op service (bijv. api, auth, api-service). |
| **Search logs** | Vrije tekst zoeken in logberichten. |

## Logtabel

<figure><img src="../../../.gitbook/assets/dbdc-815-activity-logs-service-nl-20261031.png" alt="Werkelijke Nederlandstalige logweergave: de kolom Dienst geeft de service aan die het logbericht heeft gegenereerd en komt overeen met het filter Dienst. Logregels en exportmetadata vallen buiten deze weergave."><figcaption><p>Werkelijke Nederlandstalige logweergave: de kolom Dienst geeft de service aan die het logbericht heeft gegenereerd en komt overeen met het filter Dienst. Logregels en exportmetadata vallen buiten deze weergave.</p></figcaption></figure>

| Kolom | Beschrijving |
|--------|-------------|
| **Tijdstempel** | Datum en tijdstip waarop de gebeurtenis plaatsvond. Sorteerbaar. |
| **Ernst** | Kleurgecodeerde badge: Info (blauw), Warning (geel), Error (rood), Debug (grijs). |
| **Dienst** | De service of module die het logbericht heeft gegenereerd (bijv. api, auth, api-service). |
| **Bericht** | Het volledige logbericht met details van de gebeurtenis. |

De resultaten zijn gepagineerd — gebruik de bedieningselementen onderaan om door de pagina's te navigeren.

## Logboekdetails

Selecteer een logregel om de detailweergave te openen. De samenvatting toont de ernst, het tijdstip, de dienst en het log-ID, met daaronder het bericht van de gebeurtenis.

De sectie **Logboekdetails** bevat de volledige gebeurtenis als opgemaakte JSON. Afhankelijk van de gebeurtenis kan dit metadata bevatten, zoals de bron, omgeving, gebruiker, resource, actie en netwerk- of clientinformatie. Velden zonder waarde kunnen als `null` worden weergegeven.

Selecteer het kopieerpictogram rechtsonder in **Logboekdetails** om het volledige JSON-record naar het klembord te kopiëren. Gebruik de terugpijl naast **Activiteitenlogboek** om naar de lijst terug te keren.

## Acties in de voettekst

| Actie | Beschrijving |
|--------|-------------|
| **Auto-refresh** | Schakelaar om de logweergave met regelmatige tussenpozen automatisch te vernieuwen. |
| **Refresh Now** | Ververs de loggegevens handmatig. |
| **Export JSON** | Exporteer de huidige gefilterde logboeken als JSON-bestand. Stel eerst de filters in om alleen te exporteren wat u nodig hebt. |
| **Download Logs** | Download de volledige loggegevens, ongeacht de filters. |

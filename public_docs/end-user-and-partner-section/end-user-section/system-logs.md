# Systeemlogboeken

Ontbreekt een document na de import of is de export mislukt? Zoek het documentnummer op in **Systeemlogboeken**. Vergelijk de meldingen vlak voor en na de fout. Zo zie je welke dienst het probleem meldde, wanneer het optrad en of het ook andere documenten trof.

## Toegang en tabbladen

Met [beheerdersrechten](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/admin-privileges.md) open je `/system-logs` in je DocBits-omgeving. Je kunt ook naar **Systeemlogboeken** zoeken via de [algemene snelzoekfunctie](global-quick-search.md). Heb je geen toegang, [maak dan een supportticket aan](technical-support-in-docbits/create-a-ticket.md). Met de [debugverzamelaar](debug-collector.md) verzamel je informatie over je huidige browsersessie.

De tabbladen hebben Engelse namen. Begin bij **Log Entries**.

| Tabblad | Functie |
| --- | --- |
| **System Overview** | Voorbeeldgegevens over de beschikbaarheid van het systeem en de verwerking van documenten |
| **Performance Metrics** | Geplande grafieken per organisatie en leverancier om knelpunten op te sporen |
| **Error Analysis** | Gepland overzicht van terugkerende fouten en hun frequentie |
| **Real-time Monitoring** | Geplande weergave van nieuwe meldingen zodra ze binnenkomen |
| **Service Health** | Geplande statusweergave per dienst |
| **Log Entries** | Meldingen zoeken, lezen en exporteren |

<figure><img src="../../.gitbook/assets/system-logs-overview-nl.png" alt="Systeemlogboeken met het tabblad System Overview en de aanduiding HEALTHY"><figcaption><p>HEALTHY is een vaste voorbeeldwaarde. Onderzoek een storing via Log Entries.</p></figcaption></figure>

## Een bewerking terugvinden

1. Kies **Startdatum** en **Einddatum** via de kalenderpictogrammen. De eerste zoekopdracht beslaat de afgelopen zeven dagen.
2. Kies bij **Logniveau** bijvoorbeeld **ERROR**. Selecteer de betrokken dienst bij **Dienst**. Bij het openen vraagt DocBits gegevens op van `doc2-api`, ook als dit veld leeg is.
3. Vul bij **Zoektekst** een documentnummer of batch-ID in. Klik op **Filters toepassen**. Met **Wissen** verwijder je de filters en herstel je de periode van zeven dagen. De logboekvermeldingen blijven bewaard.

<figure><img src="../../.gitbook/assets/system-logs-filters-nl.png" alt="Filters voor datum, logniveau, dienst en zoektekst met vijf tellers en de kolomkoppen"><figcaption><p>De aantallen zijn afgeschermd. Kies Fouten om alleen meldingen van dat niveau te bekijken.</p></figcaption></figure>

## De aantallen en meldingen lezen

De kaarten **Totaal aantal logs**, **Fouten**, **Waarschuwingen**, **Informatie** en **Foutopsporing** houden rekening met de dienst en de zoektekst. Ze blijven zeven dagen beslaan, ook als je voor de lijst andere datums kiest. Klik op een kaart om op dat niveau te filteren. Klik op het totaal om het niveaufilter te verwijderen.

Open in **Tabelweergave** een rij voor het tijdstip, het logniveau, de dienst en het volledige bericht. Met de pijlen ga je naar de vorige of volgende melding. Met **×** sluit je de details. Onder de tabel kun je bladeren en het aantal meldingen per pagina aanpassen.

## Logboeken exporteren voor support

Ga naar **Ruwe weergave** om dezelfde meldingen als platte tekst te lezen. Kies **Logboeken exporteren** om een tekstbestand met de gefilterde gegevens aan te vragen.

<figure><img src="../../.gitbook/assets/system-logs-raw-nl.png" alt="De exportknop naast Tabelweergave en Ruwe weergave"><figcaption><p>De exportknop verschijnt in de ruwe weergave.</p></figcaption></figure>

Controleer de periode en de opgenomen meldingen voordat je het bestand aan het ticket toevoegt. Verwijder vertrouwelijke informatie. Laadt de lijst niet, vermeld dan het tijdstip, de dienst en de foutmelding in het ticket.

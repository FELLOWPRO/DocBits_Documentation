# Privacybeleid voor DocBits Company Brain voor Chrome

Van kracht sinds 17 december 2026 · Versie 1.2.1

Met DocBits Company Brain kunt u vanuit het zijpaneel van Chrome de kennisbank van uw organisatie doorzoeken, vragen stellen en webfragmenten of notities opslaan. **Wanneer u het paneel opent, wordt de pagina die u bekijkt niet naar DocBits verstuurd.** U bepaalt wat u vastlegt. Controleer het voorbeeld en de geselecteerde werkruimte voordat u iets opslaat.

## Wat er gebeurt als u de extensie gebruikt

- **Aanmelden.** Kies Sandbox (Test), Prod (EU) of Prod (US). U meldt zich aan op de website van DocBits. De extensie ontvangt uw wachtwoord niet. Chrome geeft een autorisatiecode terug die de extensie via OAuth met PKCE inwisselt voor een toegangstoken. Om te laten zien welke inhoud voor u beschikbaar is, verwerkt DocBits uw accountprofiel, de organisaties waarvan u lid bent, uw rechten en de namen en ID’s van werkruimten en kennisbanken.
- **Zoeken en chatten.** Als u een zoekopdracht of vraag indient, stuurt de extensie deze samen met uw keuze van werkruimte en kennisbank naar DocBits. Bij vragen stuurt de extensie ook de gespreks-ID en de antwoordmodus mee. DocBits kan eerdere berichten en relevante passages gebruiken om een antwoord met bronvermelding te genereren. Gesprekken kunnen op de server worden opgeslagen.
- **Webfragmenten.** Wanneer u iets wilt vastleggen, leest de extensie tijdelijk de titel en URL van het actieve tabblad en, afhankelijk van uw keuze, de geselecteerde tekst, een gedeelte van de pagina of de tekst van het artikel. De extensie verwijdert queryparameters en fragmenten uit de vastgelegde URL’s. Titels, paden en tekst kunnen nog steeds persoonsgegevens bevatten. Bij het opslaan ontvangt DocBits de tekst uit het voorbeeld, de titel en de eventueel getoonde bronlink, of de geselecteerde URL. Bij import via een URL vraagt de server van DocBits de pagina op bij de betreffende website. De beheerder van die website ontvangt het opgevraagde pad en het netwerkadres van de server.
- **Notities.** Wanneer u een notitie opslaat, worden de titel en de tekst in Markdown naar de geselecteerde kennisbank verstuurd. Iedereen met toegang tot die kennisbank kan de opgeslagen notities en webfragmenten vinden en lezen.
- **Sneltoetsen.** Chrome geeft de gekozen opdracht door aan de extensie om het paneel te openen, een vraag te beginnen of een webfragment voor te bereiden. De extensie houdt uw browsegeschiedenis niet bij en registreert geen toetsaanslagen op webpagina’s.

## Waar de verwerking plaatsvindt

Het optionele AI-filter van Chrome selecteert op uw apparaat alinea’s uit het voorbeeld. Het verstuurt die tekst niet naar een externe AI-dienst. DocBits verwerkt zoekopdrachten, indexering en chat op zijn servers. Afhankelijk van de configuratie van uw organisatie kunnen gecontracteerde aanbieders van hosting, indexering en AI de inhoud verwerken die voor deze functies nodig is, waaronder vragen, fragmenten en de context van gesprekken.

De extensie maakt via HTTPS verbinding met de authenticatie- en API-diensten van DocBits voor de geselecteerde omgeving. Deze diensten ontvangen verbindingsgegevens, zoals uw IP-adres en het tijdstip van het verzoek, om de dienst te leveren en te beveiligen. DocBits gebruikt de infrastructuur van DigitalOcean in Frankfurt voor de productieomgeving in de EU en in San Francisco voor die in de VS. Gebruik alleen een door uw organisatie goedgekeurde regio en gebruik in Sandbox voorbeeldgegevens. Vraag uw beheerder naar de aanbieders, de verwerkingslocaties en de waarborgen die de overeenkomst van uw organisatie biedt bij eventuele doorgiften buiten de Europese Economische Ruimte.

## Opslag en verwijdering

Chrome bewaart de gekozen omgeving en de openbare OAuth-client-ID lokaal totdat u de gegevens van de extensie wist of de extensie verwijdert. Bij sneltoetsopdrachten die nog moeten worden uitgevoerd, bewaart de tijdelijke sessieopslag de opdracht, de ID’s van het tabblad en het venster en het tijdstip. De extensie houdt toegangstokens en niet-opgeslagen concepten in het geheugen. Als u het paneel sluit, eindigt de lokale sessie. Als u zich afmeldt, wordt ook verzocht om het token in te trekken.

Wanneer u zich afmeldt of de extensie verwijdert, blijven de chats, notities, webfragmenten en zoekindexen op de server staan. Uw organisatie bepaalt hoe lang ze worden bewaard op basis van haar overeenkomst met DocBits en met inachtneming van wettelijke verplichtingen. Vraag de beheerder van uw werkruimte om opgeslagen inhoud of gesprekken te verwijderen. Back-ups verlopen volgens het toepasselijke back-upschema. Zie [Gegevensopslag, bewaartermijnen en verwijdering](data-storage-and-retention.md) voor meer informatie over hosting, logboeken en back-ups.

## Beperkt gebruik

Het gebruik en de doorgifte van gebruikersgegevens door FELLOWPRO AG, inclusief informatie die via Google-API’s is ontvangen, voldoen aan het [beleid van de Chrome Web Store voor gebruikersgegevens en de bijbehorende vereisten voor beperkt gebruik](https://developer.chrome.com/docs/webstore/program-policies/limited-use). Wij gebruiken de gegevens uitsluitend om de hier beschreven functies aan te bieden, te beveiligen en te verbeteren. Wij verkopen de gegevens niet en gebruiken ze niet voor advertenties, kredietwaardigheidsbeoordelingen of kredietverlening. Wij delen ze alleen voor zover het beleid dit toestaat. Medewerkers en dienstverleners mogen inhoud alleen lezen met uw specifieke toestemming, om veiligheidsredenen of juridische redenen, of in geaggregeerde en geanonimiseerde vorm voor toegestane interne activiteiten.

## Verantwoordelijkheid, rechten en contact

FELLOWPRO AG, Anzinger Straße 21a, 85586 Poing, Duitsland, biedt de extensie aan. Uw organisatie bepaalt het doel en de rechtsgrond voor de verwerking van de inhoud van haar werkruimte. Wanneer FELLOWPRO die inhoud namens uw organisatie verwerkt, treden wij op als verwerker op grond van de toepasselijke verwerkersovereenkomst. Voor onze eigen activiteiten op het gebied van accountbeheer en beveiliging baseren wij ons waar van toepassing op de uitvoering van een overeenkomst met u en op ons gerechtvaardigd belang om misbruik te voorkomen en de toegang te beveiligen (artikel 6, lid 1, onder b en f, AVG).

Afhankelijk van het toepasselijke recht kunt u verzoeken om inzage, rectificatie, wissing, beperking van de verwerking of overdraagbaarheid van gegevens. U kunt ook bezwaar maken tegen de verwerking, uw toestemming voor de toekomst intrekken en een klacht indienen bij een toezichthoudende autoriteit voor gegevensbescherming. Neem voor gegevens van de werkruimte contact op met uw organisatie. Voor hulp kunt u terecht bij [FELLOWPRO Compliance](mailto:compliance@fellowpro.com) of onze [functionaris voor gegevensbescherming](mailto:info@datenbeschuetzerin.de). Stuur geen wachtwoorden of toegangstokens.

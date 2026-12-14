# Wat het wel en niet kan

Company Brain is een **onderzoekshulpmiddel met bronnen**. Het vindt wat in uw documenten staat en toont waar. Het vervangt noch de controle aan de bron noch een professionele, juridische of kwaliteitsbeslissing. Met name voor chemie, life sciences en gevaarlijke stoffen geldt: **open de bron en lees de passage zelf voordat u een beslissing neemt.**

Onze tests gebruikten verzonnen, korte en schone demodocumenten (30 per branche in acht branches; tien testcontracten voor Legal and contracts). De meeste liepen in november 2026 op een aparte testinstallatie. Op de huidige ontwikkelomgeving hebben wij daarnaast de schermen, één voorbeeldvraag met bronvoorbeeld, de brancheprofielen en de documentlijst gecontroleerd. Het verwijderen van documenten, rollen, de scheiding van organisaties en de verwerking van uploads zijn daar niet opnieuw getest. Hoe goed de assistent met uw documenten werkt, kan alleen een pilot met uw eigen documenten laten zien.

Gebruikte labels hieronder:

* **Proven in test:** zo waargenomen in onze tests (november 2026).
* **Known limitation:** geldt vandaag; wij vermelden het uitdrukkelijk.

## Antwoorden

| Uitspraak | Label |
| --- | --- |
| Antwoorden komen uit uw geüploade documenten en noemen het document. Een klik opent de plaats waar het antwoord is gevonden. In de tests noemde de assistent bij beantwoordbare vragen de bron, met twee afzonderlijke uitzonderingen die zich niet herhaalden. | Proven in test |
| Van ongeveer 650 testvragen werden 654 van 656 correct beantwoord via de programmeerinterface en 143 van 144 in de browser. De fouten waren een paginanummer dat één pagina afweek, een antwoord zonder bronverwijzing en een zwakke verschilvraag. Dit is een resultaat met korte demodocumenten, geen belofte voor uw documenten. | Proven in test |
| Een taalmodel kan zich vergissen. Open bij getallen die met geld, veiligheid of termijnen te maken hebben de bron. | Known limitation |
| Ontbreekt een gegeven, dan zegt de assistent "niet in de documenten" (88 van 88 van dergelijke testvragen zonder verzonnen waarde). Dat betekent: niet in de geüploade documenten, niet: bestaat niet. In dat geval kunnen bronverwijzingen verschijnen; het zijn documenten die zijn gecontroleerd, geen bewijs. | Proven in test |
| Bij tegenstrijdigheden tussen twee versies noemt de assistent de nieuwere en verwijst naar de oudere; bij twee verschillende waarden noemt hij beide met hun bronnen. | Proven in test |
| Geldigheidsvragen: draagt een verlopen document zelf de aantekening "geldig", dan blijft het antwoord soms vaag. Met de toevoeging "Antwoord met ja of nee en noem de geldig-tot-datum." was het in de gecontroleerde gevallen duidelijk. | Proven in test |
| Rekenvragen over meerdere documenten (verschil van twee waarden) werden in de test correct beantwoord. Een verschilvraag over een sectienummer, dat geen hoeveelheid is, niet. | Proven in test |
| Totalen, lijsten en filters over veel documenten ("alle openstaande facturen boven 10.000 EUR") komen uit het DocBits-dashboard en de geëxtraheerde velden, niet uit Company Brain. | Known limitation |
| Company Brain neemt geen beslissingen en geeft geen juridisch advies. Goedkeuren, betalen en beoordelen blijven bij uw specialisten. Het is geen archief; originelen blijven in uw archief of documentbeheersysteem. | Known limitation |
| Company Brain is geen gevalideerd systeem. Gebruik het voor GxP-toepassingen, bijvoorbeeld in life sciences, alleen als opzoekhulp, niet als gevalideerde basis voor beslissingen. | Known limitation |

## Documenten en formaten

| Uitspraak | Label |
| --- | --- |
| PDF, gescande PDF, Word, Excel, Markdown, tekst en foto's (als tekst) werden gelezen en met een bron beantwoord. Het bronvoorbeeld werkt voor deze formaten; bij Excel wordt de rij niet gemarkeerd, bij afbeeldingen is de tekst niet bevestigd. | Proven in test |
| E-mailbestanden (.eml) en XML-bestanden worden bij het uploaden geweigerd. Import via een webadres is uitgeschakeld. | Known limitation |
| De verwerkingstijd was 8 tot 23 seconden per document voor kleine bestanden (2 tot 137 KB). Tijden voor grote bestanden hebben wij niet gemeten. | Proven in test |
| Het scherm vermeldt een maximum van 50 MB per bestand. Bestanden van die omvang of veel grote bestanden tegelijk hebben wij niet getest. | Known limitation |
| Volume: wij testten met 30 documenten per set kennisbanken. Kennisbanken met honderden of duizenden documenten hebben wij niet getest. | Known limitation |
| Lange contracten met veel clausules, correspondentie, handschrift, stempels en slechte kopieën zijn niet getest; controleer hier aan de hand van de bron. | Known limitation |
| De automatische korte beschrijving van Excel- en CSV-documenten mislukt soms. De inhoud wordt wel gelezen en beantwoordt vragen. | Known limitation |

## PDF-tabellen

| Uitspraak | Label |
| --- | --- |
| Tabellen in PDF worden **rij voor rij** gelezen. In onze tests waren vragen over één regel, de hoogste en laagste waarde en het aantal rijen van een overzichtstabel correct. Samengevoegde cellen, meerdere tabellen op één pagina en tabellen over meerdere pagina's zijn niet getest; controleer waarden daar in het voorbeeld. | Known limitation |

## Scans

| Uitspraak | Label |
| --- | --- |
| Gescande PDF's worden met tekstherkenning gelezen en zijn daarna doorzoekbaar. Dit geldt voor gedrukte, schone scans over de volledige pagina. | Proven in test |
| Zonder bereikbare tekstherkenning blijft een scan zonder tekst; het document eindigt dan met een foutmelding in plaats van te blijven hangen. Een afbeelding die maar een deel van de pagina beslaat, wordt niet als scan behandeld. | Proven in test |
| Controleer handschrift, stempels en slechte kopieën aan de hand van de bron. | Known limitation |

## Paginanummers

| Uitspraak | Label |
| --- | --- |
| Bij lange documenten (ongeveer 30 pagina's) was het paginanummer in de herhaalrun bij alle tien de vragen correct; in de eerste run week er één één pagina af. Een paginanummer is niet gegarandeerd: bevestig de pagina in het voorbeeld. | Known limitation |

## Afbeeldingen en galerij

| Uitspraak | Label |
| --- | --- |
| De galerij toont alleen afbeeldingen die **in documenten zijn ingebed** (bijvoorbeeld in PDF of Word), en alleen als de beeldverwerking aan staat. Foto's en scans die apart worden geüpload, verschijnen daar niet. | Known limitation |
| Beschrijvingen van galerijafbeeldingen zijn momenteel leeg ("No caption"); zoeken naar beschrijvingstekst in de galerij levert niets op. | Known limitation |
| Foto's die apart worden geüpload, worden met tekstherkenning gelezen. Vragen over de geschreven tekst in de foto waren in 24 van 24 runs correct. De assistent beoordeelt de beeldinhoud niet (bijvoorbeeld "Is de pallet beschadigd?"). | Proven in test |
| In eerdere testversies was het uploaden van een foto op het scherm geblokkeerd totdat de beeldverwerking aan stond. Wij hebben dit in de huidige versie niet opnieuw gecontroleerd. Foto's kunnen als tekst worden gelezen. | Known limitation |

## Organisaties, rechten en gegevens

| Uitspraak | Label |
| --- | --- |
| Elke organisatie heeft een eigen omgeving. Een tweede organisatie kreeg geen toegang tot de kennisbank, de documenten, de download en de assistenten van de eerste. | Proven in test |
| Rollen: wie alleen mag lezen (Viewer) kan niet uploaden, wijzigen, verwijderen of downloaden. Leden hebben standaard Contributor-rechten. | Proven in test |
| Verwijderde documenten verschijnen niet meer in antwoorden; de opslag wordt vrijgegeven. | Proven in test |
| **Suborganisaties zijn gescheiden.** Een kennisbank hoort bij de suborganisaties die er toegang toe hebben, en elk document hoort bij precies één suborganisatie. Een gebruiker die in een suborganisatie werkt, ziet de gegevens van die suborganisatie en organisatiebrede gegevens, niet de gegevens van een andere suborganisatie; elke suborganisatie leest en wijzigt alleen haar eigen documenten. De weergave **CROSS** toont alle suborganisaties. Ze is alleen-lezen en chats blijven privé; om een kennisbank aan te maken of documenten te uploaden, kiest u eerst een suborganisatie. Dit volgt uit het programma en zijn geautomatiseerde isolatiecontroles. Wij hebben het niet end-to-end op een live omgeving getest; controleer het daarom in een pilot voordat u vertrouwelijke documenten opslaat. | Known limitation |
| Er is een opslagquotum per organisatie; wordt dat overschreden, dan wordt de upload geweigerd. | Proven in test |

Vragen over de verwerkingslocatie, het gebruikte taalmodel en verwerkersovereenkomsten worden voor uw omgeving bindend beantwoord in uw offerte. Deze documentatie doet daarover geen uitspraken.

## Taal

| Uitspraak | Label |
| --- | --- |
| Duits, Engels en Frans zijn getest. In alle tests volgde de taal van het antwoord de vraag, ook als het document in een andere taal was geschreven. Dit is **niet gegarandeerd**; geef zo nodig in de vraag de gewenste taal aan. Andere talen hebben wij niet getest. | Proven in test |
| De schermen volgen de taal van uw DocBits-gebruiker. Wij hebben Engels en Duits gecontroleerd. In eerdere testversies verschenen sommige meldingen in het Chinees. | Known limitation |

## Bediening en functies

| Uitspraak | Label |
| --- | --- |
| Het opslaan van de sectiegrootte in de instellingen van de kennisbank werkte in onze tests niet betrouwbaar; wij hebben dit in de huidige versie niet opnieuw gecontroleerd. | Known limitation |
| Mermaid-diagrammen in Markdown-documenten worden niet getekend. | Known limitation |
| Op het scherm kunnen documenten niet tussen kennisbanken worden verplaatst; tussen mappen binnen één kennisbank wel. | Known limitation |
| De kopie van een kennisbank heeft dezelfde naam als het origineel. | Known limitation |
| DocBits-documenten (facturen, pakbonnen, contracten) als kennisbron zonder opnieuw uploaden (**From DocBits**): de overdracht is via de interface voor ontwikkelaars geverifieerd en het selectiepaneel bestaat. Wij hebben via het paneel geen documenten toegevoegd. Iedereen die de kennisbank kan openen, kan de toegevoegde inhoud lezen. | Known limitation |
| Het wekelijkse overzicht (Automations) staat standaard uit, levert zijn resultaat in de geschiedenis van de assistent en verstuurt geen e-mail. In de tests liep het bij handmatig starten in acht van de negen branches. | Proven in test |
| Hulpmiddelen waarvoor u zich bij een externe dienst moet aanmelden, kunnen in Company Brain momenteel niet worden aangemeld. | Known limitation |
| De kennisgrafiek is onderdeel van het brancheprofiel Legal and contracts. Ze is getest op aparte demokennisbanken; voor de tien testcontracten van het profiel bestaan verwachte resultaten, maar nog geen afgeronde acceptatierun. | Known limitation |

## Responstijden

| Uitspraak | Label |
| --- | --- |
| De responstijd was gemiddeld 6 tot 9 seconden, enkele antwoorden tot 25 seconden (meerdere tests liepen tegelijk). Vragen over tegenstrijdigheden duurden het langst (11 tot 15 seconden). Geen enkel antwoord duurde langer dan 60 seconden. | Proven in test |
## Wat is in uw omgeving ingeschakeld?

Onder Instellingen, Organisatie, Functies ziet u de status van elke functie. Die geldt voor uw organisatie en kan afwijken van onze testomgeving.

* **Aan:** de organisatie staat de functie toe. Zelf toegevoegde modellen zijn bijvoorbeeld alleen bruikbaar zolang de functie voor eigen modellen (**Own models**) op **Aan** staat.
* **Uit:** de functie wordt aangeboden, maar is uitgeschakeld. Controleer de vereisten; daarna kan een beheerder de functie inschakelen.
* **Nog niet beschikbaar:** de functie wordt momenteel niet aangeboden in uw omgeving en u kunt ze niet inschakelen.

In onze testomgeving (gecontroleerd op 14 december 2026) waren eigen modellen en MCP-diensten geactiveerd. Webzoekopdrachten, externe gegevensbronnen, code-omgeving en kanalen toonden Nog niet beschikbaar. Dit is een voorbeeld, geen belofte: wij beloven deze functies, of een bepaald kanaal of een bepaalde koppeling, niet voor uw omgeving. Wat onder Instellingen, Organisatie, Functies wordt getoond, is bepalend. De weergave van een schakelaar alleen bewijst geen bruikbare verbinding.

[Administratie](administration.md) · [Samenwerken met meerdere agenten](multi-agent.md)

## Niet getest (geen uitspraak mogelijk)

* Belasting door meerdere organisaties tegelijk, zeer grote imports, parallelle uploads van bestanden van meer dan 20 MB.
* Het downloaden van meer dan 200 documenten of zeer grote volumes.
* Gedrag wanneer de samenvattings- of embeddingdienst uitvalt tijdens een tekstwijziging.

Zie ook: [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Problemen oplossen](troubleshooting.md).

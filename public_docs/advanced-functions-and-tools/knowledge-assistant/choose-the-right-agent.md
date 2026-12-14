# De juiste agent kiezen

## Welke agent past bij mijn vraag?

Demo Nord stopt met de levering van P7. De afdeling Inkoop wil vandaag drie dingen weten. Wanneer stopt de levering? Hoeveel zijn de bevestigde bestellingen waard? Welke fabrieken hebben een alternatief nodig? Kies de agent die bij uw vraag past.

Deze vijf vermeldingen zijn geïntegreerde agents. De selectie van het taalmodel is een aparte instelling. Eigen agents kunt u apart configureren voor vaste taken en gegevensbronnen.

<figure><img src="../../.gitbook/assets/cb-select-nl-choice.png" alt="Welke agent past bij mijn vraag?"><figcaption><p>Welke agent past bij mijn vraag?</p></figcaption></figure>

| Uw vraag | Agent in de chat | Wat u controleert |
| --- | --- | --- |
| Een datum vinden | [Standard](choose-the-right-agent/standard.md) | Ontvangst en einddatum van de levering |
| Meerdere documenten vergelijken | [Thorough](choose-the-right-agent/thorough.md) | Regel en uitzondering |
| Een proces begrijpen | [Wiki-vragen](choose-the-right-agent/wiki-questioner.md) | Verantwoordelijkheden en controlestappen |
| Met tabellen rekenen | [DocBits-data-analist](choose-the-right-agent/docbits-data-analyst.md) | Bedrag en uitgesloten regels |
| Afankelijkheden volgen | [Kennisgrafiek-expert](choose-the-right-agent/knowledge-graph-expert.md) | Verbinding en origineel bewijs |

<figure><img src="../../.gitbook/assets/cb-select-nl-menu.png" alt="Vermelding in het selectiemenu"><figcaption><p>Vermelding in het selectiemenu</p></figcaption></figure>

Bij oudere versies kunnen de eerste twee vermeldingen nog Quick Answer en Smart Reasoning heten. De volgorde en de zichtbare agents hangen af van de ingeschakelde functies.

Sommige namen in de schermafbeeldingen zijn Duits. Zo herkent u de agenten. **Wiki-vragen** ↔ Wiki-Fragen · **DocBits-data-analist** ↔ DocBits Datenanalyst · **Kennisgrafiek-expert** ↔ Wissensgraph-Experte

## Zo bereidt u de oefening voor

[Oefenpakket downloaden (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/nl/public_docs/.gitbook/assets/P7-V57-nl.zip)

Het ZIP-bestand bevat zes fictieve pdf-bestanden en een csv-bestand. Pak het uit. Voor de eerste poging is K57.pdf voldoende. Voor het vergelijken van alle vijf agents heeft u een eigen oefenkennisbank nodig.

### Snel starten met één bestand

Voor de snelle vraag kunt u K57.pdf direct in een nieuwe chat uploaden. Voor de wiki- en grafiek-oefeningen is een bijlage alleen niet voldoende.

### Bestanden

1. Open in Company Brain de kennisbanken. Maak een documentgebaseerde kennisbank aan en noem deze P7 Demo · V57. Gebruik een testomgeving met beperkte toegang.
2. Open vóór het uploaden de geavanceerde instellingen. Schakel de RAG-zoekfunctie in voor tekstpassages en schakel voor de wiki-oefening ook het automatische aanmaken van wiki-pagina's in. Voor relaties volgt u eerst de handleiding voor de kennisgraaf.
3. Sla de kennisbank op. Voeg de zeven uitpakbestanden toe als documenten en start de verwerking. Controleer de bestandslijst. Doorzoekbare tekst betekent nog niet dat ook wiki en graaf klaar zijn.

[De kennisgraaf inschakelen](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-nl-index.png" alt="Kennisbank en zoekfunctie"><figcaption><p>Kennisbank en zoekfunctie</p></figcaption></figure>

Open een nieuwe chat. Klik onder het invoerveld op de huidige agent en kies de naam uit de tabel. Typ @V57 en kies de kennisbank in de zoekresultatenlijst. Eén enkel bestandsresultaat beperkt de vraag tot dat bestand.

Controleer vóór het verzenden de naam boven het invoerveld. Verwijder vreemde bronnen met het kruisje. Beperk de toegang daarnaast via de machtigingen.

Als u slechts afzonderlijke bestanden ziet, controleer dan of u in de juiste organisatie bent en leesrechten voor de kennisbank hebt. Selecteer onder de resultaten de collectie met het mappictogram.

## Een geval, vijf perspectieven

De opname toont een test met de Duitse originalen van de oefenbestanden. In de download vindt u de versie in uw taal. Bestandsidentificaties en cijfers blijven gelijk. Woordelijk en vindplaatsen kunnen verschillen.

### 1 · [Standard](choose-the-right-agent/standard.md)

Op welke datum eindigt volgens K57 de levering van P7? Noem de bron.

<figure><img src="../../.gitbook/assets/cb-select-nl-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 bevestigt de einddatum van de levering voor P7 op 30.09.2027. De 15.06.2027 is de ontvangst van de brief. Over P8 zegt deze bron niets.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Vergelijk V57, N57 en K57. Wanneer eindigt de bevoorrading met P7 en P8? Onderbouw beide data.

<figure><img src="../../.gitbook/assets/cb-select-nl-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 noemt de 31.12.2027. N57 trekt het einde alleen voor P7 naar voren naar 30.09.2027. K57 bevestigt deze datum. P8 blijft op 31.12.2027. De inkoop heeft voor P7 eerder een vervanging nodig.

### 3 · [Wiki-vragen](choose-the-right-agent/wiki-questioner.md)

Hoe verloopt de leverancierswissel voor P7? Toon verantwoordelijkheden en koppel de wiki-pagina's.

<figure><img src="../../.gitbook/assets/cb-select-nl-out3.png" alt="Wiki-vragen · W57.pdf"><figcaption><p>Wiki-vragen · W57.pdf</p></figcaption></figure>

De inkoop registreert de opzegging en bepaalt de fabrieken. De kwaliteitsborging controleert Z17 en Z18. Ontbreekt een datum, dan vraagt ze schriftelijk om informatie. Pas na de controle bevestigt de fabrieksleiding de omschakeling.

### 4 · [DocBits-data-analist](choose-the-right-agent/docbits-data-analyst.md)

Gebruik B57.csv. Filter eerst op product P7 én status bevestigd. Sluit alle andere producten en geannuleerde bestellingen uit. Noem de geselecteerde bestelnummers en bereken alleen voor die regels de nettowaarde per fabriek en in totaal (aantal × eenheidsprijs).

<figure><img src="../../.gitbook/assets/cb-select-nl-out4.png" alt="DocBits-data-analist · B57.csv · B57.pdf"><figcaption><p>DocBits-data-analist · B57.csv · B57.pdf</p></figcaption></figure>

Voor P7 geven B01 en B02 in de fabriek Noord samen 1900 EUR. B03 in de fabriek Zuid geeft 1200 EUR. De bevestigde nettowaarde is 3100 EUR. B04 is geannuleerd en B05 hoort bij P8. Het bedrag is een bestelwaarde, geen prognose voor extra kosten.

### 5 · [Kennisgrafiek-expert](choose-the-right-agent/knowledge-graph-expert.md)

Welke fabrieken en lijnen zijn via P7 verbonden met Demo Nord? Toon de relaties met bronnen.

<figure><img src="../../.gitbook/assets/cb-select-nl-out5.png" alt="Kennisgrafiek-expert · R57.pdf"><figcaption><p>Kennisgrafiek-expert · R57.pdf</p></figcaption></figure>

Demo Nord levert P7. Fabriek Noord gebruikt P7 in L1 en fabriek Zuid in L2. Fabriek West gebruikt P8 in L3. Alleen de gezamenlijke leverancier maakt L3 nog niet tot een betrokken lijn.

## Vijf resultaten voor de overdracht

Verzamel de vijf gecontroleerde resultaten in een tabel met bron, bevinding, openstaande vraag en verantwoordelijke persoon. De wissel in het selectiemenu draagt geen taak automatisch over. Controleer bij delegering de hulpmiddelaanroepen en de afronding van elke taak. Ontbreekt de functie, draag dan de resultaten van hand over.

```text
Vat uitsluitend de gecontroleerde bevindingen samen over de leverancierswissel. Scheid einddata, bevestigde bestelwaarde, betrokken lijnen, ontbrekende bewijzen en bevoegdheden. Noem per bewering de bron. Markeer gaten. Geen bestelling, goedkeuring of bericht versturen.
```

### Tweel deeltaakjes testen in dezelfde chat

Selecteer voor deze oefening de tweede agent in de lijst. Start een nieuwe chat. De opdracht bevat de reeds gecontroleerde gegevens. Zo test u de delegatie. Voor het zoeken in originele documenten gebruikt u de afzonderlijke oefeningen.

```text
Start twee subagenten parallel met spawn_agent. Gebruik alleen deze gecontroleerde oefengegevens. A controleert de termijnen uit V57 en N57. B controleert de omvang uit R57 en B57. V57 eindigt op 31.12.2027, N57 trekt P7 door naar 30.09.2027. R57 noemt P7 in L1 en L2, P8 in L3. Bevestigde P7-waarde volgens B57 is 3100 EUR. Wacht op beide en vat de resultaten voor de inkoop samen in maximaal drie zinnen. Geen verzending, geen goedkeuring. Als u de twee subagenten niet kunt starten, vermeld dan welke niet is gestart. Antwoord in het Nederlands in maximaal drie korte zinnen met bronnen.
```

Open de aanroepen van de hulpmiddelen en zoek twee afgeronde taken. Twee alinea's in het antwoord zijn niet voldoende als bewijs. De rollen A en B gelden voor deze opdracht. De vijf vermeldingen in het menu worden daardoor niet automatisch samen uitgevoerd.

<figure><img src="../../.gitbook/assets/cb-select-nl-joint.png" alt="Aanroepen van hulpmiddelen controleren"><figcaption><p>Aanroepen van hulpmiddelen controleren</p></figcaption></figure>

[Samenwerking van meerdere agents](multi-agent.md) · [Eigen agents inrichten](agents.md) · [Automatiseringen](automations.md) · [Kennisbank en zoekfunctie](knowledge-bases-and-search.md)

## Nu zelf testen

Kies voor uw eerste poging een geval met bekend resultaat. Vervang de oefenbestanden daarna door vrijgegeven eigen documenten. Controleer eerst een geval met volledige documentatie en daarna een geval met een gat.

[Samenwerking van meerdere agents · 12](multi-agent-use-cases.md)

## Assistenten van de brancheprofielen

De **Custom Agents** in de lijst zijn de assistenten van uw brancheprofielen (zie [Brancheprofielen](industry-templates/README.md)). Ze zijn klaar voor de documenten van één branche: elk heeft vaste instructies en werkt met de kennisbanken van zijn profiel. Ze werken allemaal in meerdere stappen en gebruiken zoeken, documenten lezen en documenten weergeven; sommige kunnen u ook een vraag stellen. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Kiest u er een, dan verschijnen de bijbehorende kennisbanken als chips boven het invoerveld. Kies voor vragen over de documenten van uw branche de passende assistent in plaats van een ingebouwde agent.

## De kennisbanken kiezen

De ingebouwde agents zijn ingesteld om alle kennisbanken te doorzoeken die u mag lezen. De chips boven het invoerveld tonen welke kennisbanken worden gebruikt; u kunt er een verwijderen met de **×** om de zoekopdracht te beperken. Minder, passende kennisbanken geven nauwkeurigere antwoorden.

## Wiki en kennisgrafiek: wat u kunt verwachten

De twee gespecialiseerde agents helpen alleen bij kennisbanken met de bijbehorende index. Acht van de negen brancheprofielen gebruiken de standaard documentzoekopdracht ("RAG Search") en hebben noch een Wiki noch een kennisgrafiek. Het profiel **Legal and contracts** bouwt een kennisgrafiek in zijn kennisbank **Contracts and amendments** (zie [Juridisch en contracten](industry-templates/legal-and-contracts.md)). De optie Wiki en de instelling voor de kennisgrafiek worden aangeboden in de instellingen van de kennisbank, en beide agents verschijnen in de agentlijst. Wij hebben Wiki en kennisgrafiek getest op aparte demokennisbanken, niet end-to-end op de brancheprofielen.
## Wat is in uw omgeving ingeschakeld?

Onder Instellingen, Organisatie, Functies ziet u de status van elke functie. Die geldt voor uw organisatie en kan afwijken van onze testomgeving.

* **Aan:** de organisatie staat de functie toe. Zelf toegevoegde modellen zijn bijvoorbeeld alleen bruikbaar zolang de functie voor eigen modellen (**Own models**) op **Aan** staat.
* **Uit:** de functie wordt aangeboden, maar is uitgeschakeld. Controleer de vereisten; daarna kan een beheerder de functie inschakelen.
* **Nog niet beschikbaar:** de functie wordt momenteel niet aangeboden in uw omgeving en u kunt ze niet inschakelen.

In onze testomgeving (gecontroleerd op 14 december 2026) waren eigen modellen en MCP-diensten geactiveerd. Webzoekopdrachten, externe gegevensbronnen, code-omgeving en kanalen toonden Nog niet beschikbaar. Dit is een voorbeeld, geen belofte: wij beloven deze functies, of een bepaald kanaal of een bepaalde koppeling, niet voor uw omgeving. Wat onder Instellingen, Organisatie, Functies wordt getoond, is bepalend. De weergave van een schakelaar alleen bewijst geen bruikbare verbinding.

[Administratie](administration.md) · [Samenwerken met meerdere agenten](multi-agent.md)

Zie ook: [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#een-vraag-stellen-en-de-bron-openen) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).

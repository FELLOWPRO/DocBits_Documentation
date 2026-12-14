# De juiste agent kiezen

In **Chat** kiest u onder het invoerveld een **agent**. De agent bepaalt hoe uw vraag wordt beantwoord: met één snelle blik in uw documenten, of in meerdere stappen met hulpmiddelen. Deze pagina legt de vijf ingebouwde agents uit en wanneer u welke gebruikt. De agents van de brancheprofielen komen aan het eind aan bod.

{% hint style="info" %}
De assistenten van de brancheprofielen hebben wij uitgebreid getest. De vijf ingebouwde agents hebben wij niet systematisch getest. Hun beschrijvingen hieronder volgen hoe ze zijn ingesteld. Controleer een antwoord aan de hand van de bron, welke agent u ook gebruikt.
{% endhint %}

## De vijf ingebouwde agents

| Agent | Gebruik voor | Hoe het werkt | Snelheid en kosten (globaal) | Vereist | Beperkingen |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (standaard) | Een vraag over één of meer documenten: een waarde, een clausule, een datum. | Zoekt de beste passages in uw kennisbanken en antwoordt daarop in één stap. Herformuleert de vraag eerst om meer te vinden. | Meestal de snelste agent. | Documenten in een kennisbank. | Eén stap: plant of vergelijkt niet stap voor stap. Open de bron om de waarde te controleren. |
| **Smart Reasoning** | Een vraag die meerdere stappen vergt: documenten vergelijken, een eerste resultaat vervolgen, een document volledig lezen. | Werkt in een lus: denkt, zoekt, leest documenten en herhaalt dit totdat het kan antwoorden. Kan ook de kennisgrafiek raadplegen en u een vraag stellen. | Over het algemeen trager dan Quick Answer, omdat het in meerdere stappen werkt en het model vaker aanroept. | Documenten in een kennisbank. | Kan langer duren en meer stappen gebruiken dan de vraag nodig heeft. Gebruik voor een eenvoudige opzoeking Quick Answer. |
| **Wiki Questioner** | Vragen over een kennisbank met een **Wiki**: gegenereerde, gekoppelde samenvattingspagina's van uw documenten. | Zoekt en leest de wikipagina's en volgt koppelingen. Voor exacte citaten opent het het oorspronkelijke document. | Meerstaps, zoals Smart Reasoning. | Een kennisbank met de indexering "Wiki". | Bij een kennisbank zonder Wiki, zoals de brancheprofielen, heeft het niets om te doorzoeken. |
| **DocBits Data Analyst** | Cijfers uit een spreadsheet: totalen, gemiddelden, aandelen, aantallen in een **CSV- of Excel**-document. | Leest de tabelstructuur en rekent daarna met alleen-lezen SQL-query's in plaats van te schatten. Noemt aannames en controleert of totalen kloppen. | Meerstaps; de berekening gebeurt door een query, niet door het model. | Een CSV- of Excel-document in een kennisbank. | Werkt alleen met CSV- en Excel-bestanden. Vervangt het DocBits-dashboard niet. |
| **Knowledge Graph Expert** | Vragen over **verbanden tussen documenten**: welke contracten een partij heeft, wie borg staat, welke dochterondernemingen betrokken zijn. | Zoekt de entiteit op in de kennisgrafiek en controleert daarna elke naam, elk nummer en elke datum aan de hand van de bronpassages. Valt terug op een tekstzoekopdracht als de grafiek niets oplevert. | Meerstaps. | Een kennisbank met een **kennisgrafiek**. | Alleen zo goed als de grafiek. Zonder grafiek is het een tekstzoekopdracht. Geeft geen juridisch advies. |

## Welke agent moet ik gebruiken?

1. **Gaat het om een waarde, een clausule of een datum in uw documenten?** Gebruik **Quick Answer**.
2. **Vergt het antwoord meerdere stappen, bijvoorbeeld twee versies vergelijken of een verwijzing volgen?** Gebruik **Smart Reasoning** of een assistent van uw brancheprofiel.
3. **Zijn de gegevens een CSV- of Excel-tabel en hebt u berekende cijfers nodig?** Gebruik **DocBits Data Analyst**.
4. **Heeft uw kennisbank een Wiki en wilt u een overzicht of gekoppelde achtergrondinformatie?** Gebruik **Wiki Questioner**.
5. **Vraagt u hoe personen, bedrijven en contracten over documenten heen samenhangen en heeft de kennisbank een kennisgrafiek?** Gebruik **Knowledge Graph Expert**.

Weet u het niet zeker, begin dan met **Quick Answer** of de assistent van uw profiel en open de bron.

## Assistenten van de brancheprofielen

De **Custom Agents** in de lijst zijn de assistenten van uw brancheprofielen (zie [Brancheprofielen](industry-templates/README.md)). Ze zijn klaar voor de documenten van één branche: elk heeft vaste instructies en werkt met de kennisbanken van zijn profiel. Ze werken allemaal in meerdere stappen en gebruiken zoeken, documenten lezen en documenten weergeven; sommige kunnen u ook een vraag stellen. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Kiest u er een, dan verschijnen de bijbehorende kennisbanken als chips boven het invoerveld. Kies voor vragen over de documenten van uw branche de passende assistent in plaats van een ingebouwde agent.

## De kennisbanken kiezen

De ingebouwde agents zijn ingesteld om alle kennisbanken te doorzoeken die u mag lezen. De chips boven het invoerveld tonen welke kennisbanken worden gebruikt; u kunt er een verwijderen met de **×** om de zoekopdracht te beperken. Minder, passende kennisbanken geven nauwkeurigere antwoorden.

## Wiki en kennisgrafiek: wat u kunt verwachten

De twee gespecialiseerde agents helpen alleen bij kennisbanken met de bijbehorende index. Acht van de negen brancheprofielen gebruiken de standaard documentzoekopdracht ("RAG Search") en hebben noch een Wiki noch een kennisgrafiek. Het profiel **Legal and contracts** bouwt een kennisgrafiek in zijn kennisbank **Contracts and amendments** (zie [Juridisch en contracten](industry-templates/legal-and-contracts.md)). De optie Wiki en de instelling voor de kennisgrafiek worden aangeboden in de instellingen van de kennisbank, en beide agents verschijnen in de agentlijst. Wij hebben Wiki en kennisgrafiek getest op aparte demokennisbanken, niet end-to-end op de brancheprofielen.
## Wat is in uw omgeving ingeschakeld?

Onder Instellingen, Organisatie, Functies ziet u de status. Aan betekent dat de organisatie de functie toestaat. Bij Uit controleert u de vereisten. Nog niet beschikbaar betekent dat u de functie hier momenteel niet kunt inschakelen.

In onze testomgeving waren eigen modellen en MCP-diensten geactiveerd. Websuche, externe gegevensbronnen, code-omgeving en kanalen waren nog niet beschikbaar. De weergave van een schakelaar alleen bewijst geen bruikbare verbinding.

[Administratie](administration.md) · [Samenwerken met meerdere agenten](multi-agent.md)

## Een agent in de lijst herkennen

Ga uit van de **naam**; die is in de lijst en onder het invoerveld hetzelfde. De pictogrammen helpen maar weinig: Wiki Questioner, DocBits Data Analyst en Knowledge Graph Expert tonen een klein plaatje (boeken, staafdiagram, netwerk). Quick Answer en Smart Reasoning tonen een eenvoudig symbool. De eigen agents van de brancheprofielen tonen een gekleurde letterbalk met de eerste letter van hun naam.

Zie ook: [Taken en waar u ze vindt](tasks-and-where-to-find-them.md#een-vraag-stellen-en-de-bron-openen) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).

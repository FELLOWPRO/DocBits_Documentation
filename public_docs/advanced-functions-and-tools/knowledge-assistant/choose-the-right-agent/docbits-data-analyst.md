# DocBits-data-analist · Met tabellen rekenen

De inkoop heeft een bedrag nodig voor de betrokken bestellingen. De regels voor P8 en geannuleerde opdrachten zouden het totaal vertekenen.

## Zo bereidt u de oefening voor

[Oefenpakket downloaden (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/nl/public_docs/.gitbook/assets/P7-V57-nl.zip)

Het ZIP-bestand bevat zes fictieve pdf-bestanden en een csv-bestand. Pak het uit. Voor de eerste poging is K57.pdf voldoende. Voor het vergelijken van alle vijf agents heeft u een eigen oefenkennisbank nodig.

**Bestanden** · B57.csv · B57.pdf

1. Open in Company Brain de kennisbanken. Maak een documentgebaseerde kennisbank aan en noem deze P7 Demo · V57. Gebruik een testomgeving met beperkte toegang.
2. Open vóór het uploaden de geavanceerde instellingen. Schakel de RAG-zoekfunctie in voor tekstpassages en schakel voor de wiki-oefening ook het automatische aanmaken van wiki-pagina's in. Voor relaties volgt u eerst de handleiding voor de kennisgraaf.

Sla de kennisbank op. Voeg de zeven uitpakbestanden toe als documenten en start de verwerking. Controleer de bestandslijst. Doorzoekbare tekst betekent nog niet dat ook wiki en graaf klaar zijn.

## Uitproberen in de chat

1. Open een nieuwe chat. Klik onder het invoerveld op de huidige agent en kies de naam uit de tabel. Typ @V57 en kies de kennisbank in de zoekresultatenlijst. Eén enkel bestandsresultaat beperkt de vraag tot dat bestand.
2. Controleer vóór het verzenden de naam boven het invoerveld. Verwijder vreemde bronnen met het kruisje. Beperk de toegang daarnaast via de machtigingen.
3. Kies de kennisbank met B57.csv. Lees de berekeningsregel in B57.pdf. Vraag naar product, status, hoeveelheid en eenheidsprijs. Laat u de gebruikte regels noemen en vergelijk het totaal met de originele tabel.

**DocBits-data-analist** ↔ DocBits Datenanalyst

Als u slechts afzonderlijke bestanden ziet, controleer dan of u in de juiste organisatie bent en leesrechten voor de kennisbank hebt. Selecteer onder de resultaten de collectie met het mappictogram.

```text
Gebruik B57.csv. Filter eerst op product P7 én status bevestigd. Sluit alle andere producten en geannuleerde bestellingen uit. Noem de geselecteerde bestelnummers en bereken alleen voor die regels de nettowaarde per fabriek en in totaal (aantal × eenheidsprijs). Antwoord in het Nederlands in maximaal drie korte zinnen met bronnen.
```

<figure><img src="../../../.gitbook/assets/cb-select-nl-in4.png" alt="Uitgangsvraag · DocBits-data-analist"><figcaption><p>Uitgangsvraag · DocBits-data-analist</p></figcaption></figure>

## Antwoord uit de test

De opname toont een test met de Duitse originalen van de oefenbestanden. In de download vindt u de versie in uw taal. Bestandsidentificaties en cijfers blijven gelijk. Woordelijk en vindplaatsen kunnen verschillen.

<figure><img src="../../../.gitbook/assets/cb-select-nl-out4.png" alt="DocBits-data-analist · B57.csv · B57.pdf"><figcaption><p>DocBits-data-analist · B57.csv · B57.pdf</p></figcaption></figure>

Open de genoemde bron en vergelijk het antwoord met de controleoplossing. Ontbreekt er een bronlink, open het bestand dan rechtstreeks in de kennisbank. Een antwoord alleen toont nog niet welk hulpmiddel de agent daadwerkelijk heeft gebruikt.

### Controleoplossing

Voor P7 geven B01 en B02 in de fabriek Noord samen 1900 EUR. B03 in de fabriek Zuid geeft 1200 EUR. De bevestigde nettowaarde is 3100 EUR. B04 is geannuleerd en B05 hoort bij P8. Het bedrag is een bestelwaarde, geen prognose voor extra kosten.

In het CSV-bestand staat geen valuta. B57.pdf vermeldt dat de eenheidsprijzen in euro’s zijn.

Alleen bevestigde bestellingen voor P7 tellen mee voor de betrokken nettowaarde. De kolom hoeveelheid bevat stuksaantallen. De eenheidsprijs is vermeld in EUR. Geannuleerde regels tellen niet mee.

| Bestelling | Fabriek | Product | Status | Hoeveelheid | Eenheidsprijs (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Noord | P7 | Bevestigd | 10 | 120 |
| B02 | Noord | P7 | Bevestigd | 5 | 140 |
| B03 | Zuid | P7 | Bevestigd | 8 | 150 |
| B04 | Noord | P7 | Geannuleerd | 3 | 120 |
| B05 | West | P8 | Bevestigd | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Als er iets ontbreekt

Staat West in het antwoord of is het totaal 3500? Controleer B05. Die bestelling van 400 hoort bij P8. Vraag om de gebruikte rijnummers en controleer per rij zowel het product als de status voordat u het bedrag overneemt. Als de tabel niet wordt gevonden, controleer dan de import van het CSV- of Excel-bestand en de kolomnamen. B57.pdf alleen bevat geen bedragen. Bij een afwijking controleert u status, product en getalnotatie.

## Tien vragen om te kopiëren

De eerste vraag komt overeen met de test. De overige negen vragen zijn oefeningen voor uw eigen kennisbank. De bronvermeldingen in de opnames hebben betrekking op de voorbeelddata.

1. Gebruik B57.csv. Filter eerst op product P7 én status bevestigd. Sluit alle andere producten en geannuleerde bestellingen uit. Noem de geselecteerde bestelnummers en bereken alleen voor die regels de nettowaarde per fabriek en in totaal (aantal × eenheidsprijs).
2. Hoeveel bevestigde bestellingen voor P7 bevat de tabel?
3. Hoeveel stuks P7 zijn per fabriek bevestigd?
4. Hoe hoog is de waarde van de geannuleerde bestelling?
5. Welke rijen heb je gebruikt voor de bevestigde waarde van P7?
6. Hoe hoog is de bevestigde nettowaarde van P8?
7. Hoe groot is het verschil tussen de bevestigde waarden van P7 en P8?
8. Welk aandeel van de bevestigde P7-waarde valt voor fabriek Zuid?
9. Wat zou het resultaat zijn voor P7 als de cancelatie ten onrechte wordt meegenomen?
10. Komen de totalen van de fabrieken overeen met de totale waarde van alle bevestigde bestellingen?

## Wanneer u moet wisselen

Als u wilt weten of de bestelling uit de wijzigingsovereenkomst wordt vastgelegd, schakel over naar de contractvergelijking. Voor het verband tussen bestelling en lijn hebt u daarnaast een gebruiksbewijs nodig.

[Standard](standard.md) · [Thorough](thorough.md) · [Wiki-vragen](wiki-questioner.md) · [Kennisgrafiek-expert](knowledge-graph-expert.md)

## Verderwerken in het team

Voor terugkerende controles kunt u een eigen agent inrichten met de benodigde leesrechten. Test de opdracht eerst in de chat. Beperk een latere automatisering tot een interne conceptversie en controleer het verloop voor elk regelmatig gebruik.

### Opdracht voor de eigen agent

```text
Bereken voor elke nieuwe bestellijst de bevestigde nettewaarden per product en per fabriek. Geef filters, gebruikte regels en een controle-totaal. Leg onvolledige regels voor ter controle.
```

[Samenwerking van meerdere agents](../multi-agent.md) · [Eigen agents inrichten](../agents.md) · [Automatiseringen](../automations.md) · [Kennisbank en zoekfunctie](../knowledge-bases-and-search.md)

[Terug naar de selectie](../choose-the-right-agent.md)

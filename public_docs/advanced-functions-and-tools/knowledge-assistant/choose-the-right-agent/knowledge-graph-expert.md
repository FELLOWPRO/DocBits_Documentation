# Kennisgrafiek-expert · Afankelijkheden volgen

Demo Nord levert P7 en P8. In september stopt alleen de levering van P7. Voor welke productielijnen moet u dan een alternatief hebben?

## Zo bereidt u de oefening voor

[Oefenpakket downloaden (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/nl/public_docs/.gitbook/assets/P7-V57-nl.zip)

Het ZIP-bestand bevat zes fictieve pdf-bestanden en een csv-bestand. Pak het uit. Voor de eerste poging is K57.pdf voldoende. Voor het vergelijken van alle vijf agents heeft u een eigen oefenkennisbank nodig.

**Bestanden** · R57.pdf

1. Open in Company Brain de kennisbanken. Maak een documentgebaseerde kennisbank aan en noem deze P7 Demo · V57. Gebruik een testomgeving met beperkte toegang.
2. Open vóór het uploaden de geavanceerde instellingen. Schakel de RAG-zoekfunctie in voor tekstpassages en schakel voor de wiki-oefening ook het automatische aanmaken van wiki-pagina's in. Voor relaties volgt u eerst de handleiding voor de kennisgraaf.

## De kennisgraaf inschakelen

De vermelding ontbreekt in de chat? Controleer eerst de organisatie en daarna de afzonderlijke kennisbank. U heeft de juiste beheerrechten nodig. Ziet u het organisatiegebied niet, neem dan contact op met uw beheer.

### 1. Organisatie inschakelen

Open in Company Brain de instellingen en ga naar Organisatie. Zoek onder Functies naar de kennisgraaf. Controleer of u zich in de gewenste organisatie bevindt. De schakelaar geldt voor de gehele organisatie.

Ziet u Engelse opties? Zoek naar **Knowledge graph** bij de organisatie en **Advanced** in de kennisbank.

<figure><img src="../../../.gitbook/assets/cb-select-nl-setting.png" alt="Organisatie inschakelen"><figcaption><p>Organisatie inschakelen</p></figcaption></figure>

Activeer de schakelaar en wacht op de bevestiging. Volgens de interface kan de wijziging tot 30 seconden duren. Open Company Brain daarna opnieuw en controleer de agentkeuze. Een al geopend dialoogvenster kan nog de oude stand tonen.

Ontbreekt de optie nog steeds? Open de kennisbanken, wacht tot de lijst verschijnt en kies daar Nieuwe chat. Controleer het menu opnieuw.

### 2. Extractie in de kennisbank activeren

Open de instellingen van de oefenkennisbank. Klap Geavanceerd uit, kies Kennisgraaf en activeer de extractie van entiteiten en relaties. Entiteiten zijn hier leverancier, pomp, fabriek en lijn. In het menu heet deze optie Kennisgrafiek.

<figure><img src="../../../.gitbook/assets/cb-select-nl-graph.png" alt="Extractie in de kennisbank activeren"><figcaption><p>Extractie in de kennisbank activeren</p></figcaption></figure>

### 3. Relatietypen selecteren

Voer de drie relatietypen onderaan één voor één in. Klik na elke term op het voorstel. Controleer of er drie aparte vermeldingen met een klein kruisje blijven staan. Ingevoerde tekst alleen kan bij het verlaten van het veld verdwijnen.

`levert` · `gebruikt` · `exploiteert`

De drie begrippen hieronder beschrijven relaties in het voorbeeld. Gebruik voor uw eigen bestanden de daar gebruikelijke benamingen. Het automatische zoeken naar nieuwe relatie types is voor deze oefening niet vereist.

<figure><img src="../../../.gitbook/assets/cb-select-nl-tags.png" alt="Relatietypen selecteren"><figcaption><p>Relatietypen selecteren</p></figcaption></figure>

### 4. Voorbeeldtekst testen

Kopieer de volgende alinea uit R57 naar het veld voor de voorbeeldtekst. Start de extractie. Controleer de relatienlijst van links naar rechts. Verschijnt er alleen een algemene foutmelding, controleer dan eerst de geselecteerde relatietypen.

```text
Demo Nord levert P7. Fabriek Noord gebruikt P7 in lijn L1. Fabriek Zuid gebruikt P7 in lijn L2. Fabriek West gebruikt uitsluitend P8 in lijn L3. De omschakeling betreft de lijnen die P7 inzetten. Er zijn geen gegevens over onderleveranciers.
```

Bij de test waren vier relaties zichtbaar. Eén daarvan verbindt Demo Nord met P7. De lijnen stonden in de tekst. Controleer of de graaf ook de verbinding van de fabriek naar de lijn bevat. Een ontbrekende verbinding betekent niet automatisch dat de extractie is mislukt.

Sla de instellingen op en voeg de bestanden toe. Controleer bij al aanwezige documenten of relaties zijn aangemaakt. Test indien nodig een nieuwe verwerking in een aparte oefenkopie.

In de wiki toont de graafweergave verwijzingen tussen pagina's. Voor de inhoudelijke vraag heeft u de uit de documenten geëxtraheerde relaties nodig. Vraag naar de bronnen als een verbinding alleen in de samenvatting staat.

Sla de kennisbank op. Voeg de zeven uitpakbestanden toe als documenten en start de verwerking. Controleer de bestandslijst. Doorzoekbare tekst betekent nog niet dat ook wiki en graaf klaar zijn.

## Uitproberen in de chat

1. Open een nieuwe chat. Klik onder het invoerveld op de huidige agent en kies de naam uit de tabel. Typ @V57 en kies de kennisbank in de zoekresultatenlijst. Eén enkel bestandsresultaat beperkt de vraag tot dat bestand.
2. Controleer vóór het verzenden de naam boven het invoerveld. Verwijder vreemde bronnen met het kruisje. Beperk de toegang daarnaast via de machtigingen.
3. Stel de extractie in zoals hieronder beschreven. Vraag naar het pad van de leverancier via het product naar de fabriek en naar de lijn. Open R57 en controleer elke verbinding apart.

**Kennisgrafiek-expert** ↔ Wissensgraph-Experte

Als u slechts afzonderlijke bestanden ziet, controleer dan of u in de juiste organisatie bent en leesrechten voor de kennisbank hebt. Selecteer onder de resultaten de collectie met het mappictogram.

```text
Welke fabrieken en lijnen zijn via P7 verbonden met Demo Nord? Toon de relaties met bronnen. Antwoord in het Nederlands in maximaal drie korte zinnen met bronnen.
```

<figure><img src="../../../.gitbook/assets/cb-select-nl-in5.png" alt="Uitgangsvraag · Kennisgrafiek-expert"><figcaption><p>Uitgangsvraag · Kennisgrafiek-expert</p></figcaption></figure>

## Antwoord uit de test

De opname toont een test met de Duitse originalen van de oefenbestanden. In de download vindt u de versie in uw taal. Bestandsidentificaties en cijfers blijven gelijk. Woordelijk en vindplaatsen kunnen verschillen.

<figure><img src="../../../.gitbook/assets/cb-select-nl-out5.png" alt="Kennisgrafiek-expert · R57.pdf"><figcaption><p>Kennisgrafiek-expert · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-nl-proof.png" alt="Aanroepen van hulpmiddelen controleren"><figcaption><p>Aanroepen van hulpmiddelen controleren</p></figcaption></figure>

Open de genoemde bron en vergelijk het antwoord met de controleoplossing. Ontbreekt er een bronlink, open het bestand dan rechtstreeks in de kennisbank. Een antwoord alleen toont nog niet welk hulpmiddel de agent daadwerkelijk heeft gebruikt.

### Controleoplossing

Demo Nord levert P7. Fabriek Noord gebruikt P7 in L1 en fabriek Zuid in L2. Fabriek West gebruikt P8 in L3. Alleen de gezamenlijke leverancier maakt L3 nog niet tot een betrokken lijn.

### Als er iets ontbreekt

Zonder R57 ontbreken de gegevens over de lijnen. Een zoekopdracht in de tekst kan een antwoord leveren, terwijl in de graaf een verbinding ontbreekt. Controleer toolaanroepen en relatielijst voordat u een verbinding als geëxtraheerd beschouwt.

## Tien vragen om te kopiëren

De eerste vraag komt overeen met de test. De overige negen vragen zijn oefeningen voor uw eigen kennisbank. De bronvermeldingen in de opnames hebben betrekking op de voorbeelddata.

1. Welke fabrieken en lijnen zijn via P7 verbonden met Demo Nord? Toon de relaties met bronnen.
2. Welke producten levert Demo Nord volgens de bronnen?
3. Welke lijn in fabriek Noord zet P7 in?
4. Welke pomp wordt ingezet in L2?
5. Waarom hoort L3 niet bij de omschakeling van P7?
6. Welke fabrieken zijn afhankelijk van hetzelfde pomptype?
7. Welke bewijzen zijn gekoppeld aan P7?
8. Welk verband bestaat er tussen Demo Nord en fabriek West?
9. Voor welke verbindingen ontbreekt een bewijs over onderleveranciers?
10. Welke lijnen moet de inkoop aanspreken bij een storing van P7?

## Wanneer u moet wisselen

Voor de berekening van de opdrachtwaarde gebruikt u de tabelagent. Voor regels of verantwoordelijkheden opent u het wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Wiki-vragen](wiki-questioner.md) · [DocBits-data-analist](docbits-data-analyst.md)

## Verderwerken in het team

Voor terugkerende controles kunt u een eigen agent inrichten met de benodigde leesrechten. Test de opdracht eerst in de chat. Beperk een latere automatisering tot een interne conceptversie en controleer het verloop voor elk regelmatig gebruik.

### Opdracht voor de eigen agent

```text
Bepaal voor elke leveranciersmelding de betrokken producten, fabrieken en lijnen. Geef voor elke verbinding de bron aan. Markeer indirecte verbindingen en ontbrekende bewijzen voor de fabrieksleiding.
```

[Samenwerking van meerdere agents](../multi-agent.md) · [Eigen agents inrichten](../agents.md) · [Automatiseringen](../automations.md) · [Kennisbank en zoekfunctie](../knowledge-bases-and-search.md)

[Terug naar de selectie](../choose-the-right-agent.md)

# Verwerkingstijden van facturen in de chat laten toelichten

Is een factuur te laat betaald, dan kan Company Brain u vertellen **waar de tijd is gebleven**. U vraagt naar één factuur en de assistent licht de verwerkingstijd stap voor stap toe, met dagen per stap. Hij bouwt het antwoord op uit de documentgeschiedenis, de factuurgegevens en het tijdstip van import.

{% hint style="info" %}
Deze functie is optioneel en staat **standaard uit**. Een beheerder schakelt haar per organisatie in (zie [Verwerkingstijden van facturen instellen](invoice-processing-times-setup.md)). Geeft de assistent u geen tijdlijn, vraag uw beheerder dan of **Invoice processing times** is ingeschakeld.
{% endhint %}

{% hint style="info" %}
De voorbeelden op deze pagina gebruiken **verzonnen demofacturen**. Het hier beschreven gedrag hebben wij op 28 november 2026 gemeten op onze DocBits Local-testinstallatie. Hoe de functie zich gedraagt met uw facturen en in uw omgeving, valt buiten deze pagina.
{% endhint %}

## Wat u krijgt

Voor één factuur licht de assistent de verwerkingstijd toe in deze stappen, elk met het aantal dagen:

1. **Ontvangst**: de bron en het tijdstip waarop de factuur binnenkwam.
2. **Aanmaken in het systeem**
3. **Extractie**
4. **Validatie**
5. **Goedkeuring**
6. **Export**
7. **Betaling**

Bevat een contract een betalingstermijn (bijvoorbeeld in een raamovereenkomst), dan vergelijkt de assistent die met de vervaldatum uit uw ERP en noemt hij een tegenstrijdigheid als die er is. Zie [Contractvoorwaarden](#contractvoorwaarden).

## Hoe u het vraagt

1. Open **Company Brain** → **Chat**.
2. Kies onder het invoerveld de agent **Smart Reasoning**. Zie [De juiste agent kiezen](choose-the-right-agent.md).
3. Vraag naar één factuur en geef het **factuurnummer** of de **document-ID**.

Voorbeelden van vragen:

* "Waarom is factuur DEMO-UC1-R09 te laat betaald?"
* "Waar is de tijd gebleven bij factuur DEMO-UC1-R09?"
* "Hoeveel dagen duurde de goedkeuring van factuur DEMO-UC1-R09?"
* "Is de kortingstermijn van factuur DEMO-UC1-R09 gemist?"

De assistent heeft **één factuur** nodig. Een vraag over veel facturen tegelijk ("Welke facturen zijn deze maand te laat betaald?") wordt door deze functie niet beantwoord. Zie [Beperkingen](#beperkingen).

## Voorbeeldantwoord

De waarden komen uit de verzonnen demofactuur DEMO-UC1-R09. De formulering van een antwoord verschilt per geval; waarop u kunt vertrouwen, is dat elke stap zijn dagen vermeldt.

> **Factuur DEMO-UC1-R09 is 6 dagen te laat betaald.**
>
> * Van ontvangst tot betaling: in totaal **20 dagen**, bij een betalingstermijn van 14 dagen netto.
> * Ontvangst: 10 dagen.
> * Goedkeuring: 9 dagen.
> * Betaling: 1 dag.

Zo leest u het: de langste delen waren de eerste 10 dagen en de 9 dagen goedkeuring. Deze twee stappen verklaren het grootste deel van de vertraging. Open de factuur in DocBits om de geschiedenis achter elke stap te zien.

## Contractvoorwaarden

Voorwaarden uit een contract, bijvoorbeeld de betalingstermijn van een raamovereenkomst, worden **door de assistent gelezen uit de contracten in een kennisbank**. Ze zijn niet als gestructureerde velden opgeslagen.

* **Spreken** het contract en de ERP-vervaldatum **elkaar tegen**, dan noemt de assistent beide waarden.
* Bij een factuur **zonder contract** ziet u "no structured contract". De assistent werkt dan alleen met de gegevens van de factuur.

## Wat "not recorded" betekent

Sommige stappen worden niet voor elke factuur in het systeem vastgelegd, bijvoorbeeld goedkeuring, export of betaling. De assistent raadt geen waarde voor zo'n stap. Hij schrijft er **"not recorded"** bij. Dat betekent: DocBits heeft geen tijdstip voor deze stap, niet dat de stap geen tijd kostte.

## Waarom "no invoice found" verschijnt

U ziet alleen facturen van **uw eigen weergave**. Werkt uw gebruiker in een suborganisatie, dan worden facturen van andere suborganisaties **niet gevonden**. De assistent antwoordt dan "no invoice found" en zegt niet of de factuur elders bestaat. Verwacht u dat de factuur bestaat, controleer dan het factuurnummer en vraag uw beheerder in welke organisatie u werkt.

## Beperkingen

* **Geen bedragen.** De assistent licht tijden toe, geen sommen. Het bedrag van een contantkorting ontbreekt bijvoorbeeld. Een gemiste kortingstermijn is alleen aan de dagen te herkennen.
* **Eén factuur per vraag.** Een analyse over veel facturen (bijvoorbeeld de gemiddelde verwerkingstijd per leverancier) bestaat nog niet. Ze is gepland, maar niet beschikbaar.
* **De goedkeurder als persoon wordt niet beoordeeld.** U ziet hoe lang de goedkeuring duurde, niet wie goedkeurde.
* **Kalenderdagen.** Alle dagen zijn kalenderdagen, inclusief weekenden en feestdagen.
* **Afgeronde waarden.** De assistent rondt af. Een goedkeuring van 8,83 dagen wordt bijvoorbeeld als 9 dagen weergegeven.

## Meldingen die u kunt zien

| Melding | Wat het betekent | Wat u doet |
| --- | --- | --- |
| no invoice found | In uw weergave bestaat geen factuur met dit nummer of deze ID, of de factuur hoort bij een andere suborganisatie. | Controleer het nummer of de ID. Vraag uw beheerder in welke organisatie u werkt. |
| not recorded (bij een stap) | DocBits heeft voor deze stap geen tijdstip. | Open de factuur en controleer de geschiedenis. |
| no structured contract | Voor deze factuur is geen contractvoorwaarde beschikbaar. | Niets nodig; de assistent werkt alleen met de factuurgegevens. |

Zie ook: [Taken en waar u ze vindt](tasks-and-where-to-find-them.md), [De juiste agent kiezen](choose-the-right-agent.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).

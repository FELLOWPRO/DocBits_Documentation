# Kennisbanken: wat wordt gelezen en hoe u vraagt

Wanneer u een kennisbank aanmaakt, bepaalt u **niet** wat de assistent moet extraheren. Er is geen veldenlijst en geen extractiesjabloon per kennisbank. De assistent leest de **volledige tekst** van elk document dat u uploadt en antwoordt daaruit. Deze pagina legt uit wat dat betekent voor het aanmaken van een kennisbank en voor het stellen van vragen.

## Wat automatisch wordt gelezen

| Inhoud | Hoe het wordt gelezen |
| --- | --- |
| Tekst in PDF-, Word-, Markdown- en tekstbestanden | Volledig gelezen en in passages verdeeld. |
| Tabellen in PDF en Excel | **Rij voor rij** gelezen. |
| Gescande PDF's en foto's | Met tekstherkenning gelezen, daarna doorzoekbaar als elke andere tekst. |
| Een korte samenvatting per document | Automatisch geschreven nadat de tekst is gelezen. |

Alles in het document kan worden bevraagd, bijvoorbeeld een pakbonnummer, een productieorder of een afleveradres. U hoeft deze waarden niet vooraf te benoemen.

{% hint style="info" %}
Het extraheren van **velden** zoals factuurnummer, bedrag of leverancier is een andere functie: de documentverwerking in DocBits. Totalen, lijsten en filters over veel documenten komen uit het DocBits-dashboard, niet uit de Knowledge Assistant.
{% endhint %}

## Naam en beschrijving bij het aanmaken van een kennisbank

| Veld | Wat het doet |
| --- | --- |
| **Naam van de kennisbank** | Verschijnt in de lijst en in het vraagveld wanneer u de kennisbank selecteert. |
| **Beschrijving van de kennisbank** | Optioneel. De assistent ziet de eerste 240 tekens wanneer hij tussen meerdere kennisbanken moet kiezen. Ze verandert **niet** wat wordt gelezen of gevonden. |

Een lege beschrijving is prima zolang u de kennisbank zelf selecteert (zie hieronder). Heeft uw organisatie meerdere kennisbanken, schrijf dan één regel die zegt wat de documenten zijn, bijvoorbeeld "Pakbonnen en orderbevestigingen van Pfaudler, 2025".

## Vragen naar een bepaald nummer of een bepaalde naam

1. **Selecteer de kennisbank** in het vraagveld (de knop **@**), zodat de assistent alleen daar zoekt.
2. **Schrijf de waarde precies zoals ze in het document staat**, samen met het soort document en, als u het weet, het label. Bijvoorbeeld: "Welke productieorder en welk leveringsnummer staan op de pakbon van Pfaudler? Is 9353939 het leveringsnummer?"
3. **Open de bron** onder het antwoord en bevestig de waarde in het document.

Labels in de vraag en in het document hoeven niet overeen te komen. Een pakbon kan "Lieferungsnr." afdrukken waar u "leveringsnummer" of "Belegnummer" schrijft; het nummer zelf noemen helpt het meest.

## Als de assistent een waarde die in het document staat niet kan vinden

* Controleer of het document in de kennisbank **Completed** toont. Een document dat nog wordt verwerkt, wordt nog niet doorzocht.
* Selecteer de kennisbank van het document met **@** in plaats van alle kennisbanken te doorzoeken.
* Kies **Rebuild Document** voor het document, wacht tot het **Completed** toont en stel de vraag opnieuw. Zo wordt het document opnieuw gelezen en geïndexeerd.
* Zegt het antwoord nog steeds dat het de waarde niet kan verifiëren, meld dan de **documentnaam en de waarde** aan de support.

Zie ook [Problemen oplossen](troubleshooting.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).

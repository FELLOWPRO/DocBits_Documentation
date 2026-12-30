---
description: "Bekijk vijf gesproken hoofdstukken over Advanced Workflows en Workflow Logs in het Nederlands, met ondertitelbestanden en transcripties."
---

# Advanced Workflow-video’s

Leer hoe je een Advanced Workflow bouwt, test en diagnosticeert. Elk hoofdstuk heeft Nederlandse gesproken uitleg; de duur staat hieronder.

Het eerste hoofdstuk stelt Jan voor en toont daarna zijn handelingen in de echte DocBits-ontwerper. De volgende twee hoofdstukken gebruiken ook echte demonstratieconcepten van DocBits. De testversie van het uitvoeringsonderzoek toont echte documentverwerking en logbediening met lege resultaten. Het diagnosehoofdstuk gebruikt nog steeds lesdiagrammen die als zodanig zijn aangeduid. Voor volledige beschrijvingen van de bedieningselementen gebruik je de [handleiding Advanced Workflows](README.md), [Werkbalk & canvas](toolbar-and-canvas.md), [Knooppunten](nodes.md), [Variabelen](variables.md) en [Validatie & testen](validation-and-testing.md).

Ondertitelbestanden zijn in WebVTT-formaat beschikbaar onder elke video. Open de uitklapbare transcriptie om de uitleg te lezen zonder de video af te spelen.

| Hoofdstuk | Duur |
| --- | --- |
| [1. Bouwer en canvas](#builder-and-canvas) | 3:21 |
| [2. Knooppunten en routes](#nodes-and-routes) | 1:50 |
| [3. Variabelen, tests en activering](#variables-tests-and-activation) | 1:59 |
| [4. De juiste uitvoering vinden](#find-the-relevant-execution) | 1:52 |
| [5. Knooppunten volgen en onderzoeken](#trace-nodes-and-diagnose) | 1:43 |

## Bouwer en canvas {#builder-and-canvas}

Maak kennis met Jan en volg zijn uitleg rechtstreeks in de echte Nederlandstalige DocBits-interface. Volg Workflow Dashboard, Workflow List en License voordat hij een niet-opgeslagen voorbeeld in de ontwerper opent. Kijk hoe hij een concept een naam geeft, een factuurbedragcontrole en twee acties instelt, de kaarten ordent, beide routes verbindt en de testopties voor een document en Custom Data bekijkt. Het demoaccount blokkeert de validatie omdat het geen Advanced Workflow-abonnement heeft; de workflow blijft niet opgeslagen en inactief.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4" %}

[Video openen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4) · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.vtt) · [Transcript (tekst)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.txt) · 3:21

| In deze video | Begin |
| --- | --- |
| Maak kennis met de beheerder | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=0) |
| Toegang controleren | [0:03](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=3) |
| De workflow een naam geven | [0:27](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=27) |
| De bedragcontrole instellen | [0:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=41) |
| De actie Approval toevoegen | [1:06](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=66) |
| De actie Standard toevoegen | [1:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=86) |
| Kaarten ordenen | [1:47](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=107) |
| Routes verbinden | [2:01](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=121) |
| Tests voorbereiden | [2:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=146) |
| Valideren, opslaan en activeren | [2:51](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/nl.mp4#t=171) |

<details>
<summary>Transcript</summary>

**Maak kennis met de beheerder**

Ik beheer DocBits hier. Ik laat je zien hoe ik een factuurcontrole bouw en de twee routes verbind.

**Toegang controleren**

Ik begin op Workflow Dashboard en open Workflow List. Daarna controleer ik License. Workflow en Advanced Workflow hebben allebei actieve toegang nodig. Als beide zijn ingeschakeld, biedt New Workflow Advanced Workflow aan. Dit documentatieaccount heeft geen actieve workflowlicentie; daarom gaat de video verder met een niet-opgeslagen voorbeeld in de ontwerper.

**De workflow een naam geven**

Ik werk in de echte DocBits-ontwerper. Eerst geef ik dit concept een duidelijke naam. We controleren een factuurbedrag en gebruiken daarna twee eenvoudige acties om de mogelijke routes te tonen. Dit voorbeeld blijft niet opgeslagen.

**De bedragcontrole instellen**

Ik open Add en kies And. Onder Document Field selecteer ik de Docfield-voorwaarde. Ik stel het veld in op het totale bedrag. Dan kies ik Greater Than. En voer ik duizend in. Gebruik de veldsleutel van je eigen document. Precies duizend voldoet niet aan deze vergelijking.

**De actie Approval toevoegen**

Nu voeg ik een Then-kaart uit Document Field toe. De actie stelt een documentveld in. Ik gebruik de voorbeeldsleutel approval route en voer Approval in. Dit voorziet de route van een label. Een echt goedkeuringsproces heeft eigen bedrijfsacties nodig.

**De actie Standard toevoegen**

Ik voeg een tweede Then-kaart toe met dezelfde actie. De actie stelt een documentveld in. Ik gebruik de voorbeeldsleutel approval route. Dit keer krijgt het voorbeeldveld de waarde Standard. Beide kaarten zijn ingesteld. Ze hebben nog verbindingen nodig om te bepalen welke actie wordt uitgevoerd.

**Kaarten ordenen**

Ik sleep de kaarten naar een leesbare indeling. De twee acties komen rechts. De voorwaarde staat in het midden, met Start links. Kaarten verplaatsen verandert hun positie. Het maakt geen verbinding.

**Routes verbinden**

Ik sleep van de uitgang van Start naar de ingang van de voorwaarde. De route Success gaat met een blauwe verbinding naar Approval. De oranje route Failed Condition gaat naar Standard. Red Error is een aparte uitgang voor evaluatiefouten. Hier blijft die zonder verbinding. Bepaal in een productieworkflow hoe je zulke fouten afhandelt.

**Tests voorbereiden**

De knop Test in de werkbalk opent Select Test Document. Ik kan een voorbeelddocument kiezen of volledige Custom Data voorbereiden. Test bedragen boven, onder en precies op duizend. Controleer ook een ontbrekend bedrag. Dit account heeft geen Advanced Workflow-abonnement. Ik toon de voorbereiding van een test, geen uitgevoerd resultaat.

**Valideren, opslaan en activeren**

Ik zoek Validate om verbindingen en kaartinstellingen te controleren. Bij dit account blokkeert de ontbrekende licentie de validatie. Met een account dat toegang heeft, zou ik uitdrukkelijk op de server opslaan. Daarna controleer ik de activering apart. Vóór de eerste opslag is de schakelaar uitgeschakeld. De aanduiding voor het automatische concept verwijst naar een lokale browserkopie. Die betekent niet dat deze workflow is opgeslagen of ingeschakeld.

</details>

## Knooppunten en routes {#nodes-and-routes}

Volg een verbonden demonstratieconcept in de echte DocBits-ontwerper. Bekijk succes-, onwaar-voorwaarde- en foutroutes en verbind daarna twee bronknooppunten met Wait ALL, Wait ANY en OR. De voorbeeldacties schrijven voorbeeldwaarden om de routes te herkennen.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/nl.mp4" %}

[Video openen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/nl.mp4) · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/nl.vtt) · 1:50

<details>
<summary>Transcriptie</summary>

Start is de handmatige ingang. When definieert een gebeurtenistrigger. Geen van beide accepteert inkomende verbindingen. And controleert een voorwaarde. Then voert een actie uit. Beide bouwers delen de kaartcatalogus. Notities lichten het ontwerp toe zonder het uit te voeren.

Sleep een uitgang naar de volgende ingang. In de ontwerper betekent blauw succes, oranje een onware voorwaarde en rood een fout. And heeft drie uitkomsten. Then heeft succes en fout. Uitvoeringsweergaven tonen succes in groen.

Controleer of een factuur een drempel overschrijdt. Verbind blauw met goedkeuring, oranje met normale verwerking en rood met foutafhandeling. Een onware voorwaarde kan via de verbonden route doorgaan. Die stopt niet elke tak.

Wait ALL voegt takken samen. Elke bron moet een route hebben gevolgd die met de samenvoeging is verbonden. Verbind beide vereiste controles en de volgende actie. Een niet gekozen route kan geen vereist resultaat leveren.

Wait ANY en OR voegen takken samen als minstens één bron een verbonden route heeft gevolgd. OR vereist twee verschillende bronknooppunten. Deze samenvoegingen maken keuzes niet exclusief en annuleren geen andere acties. Test de volledige graaf.

Houd verwerkingsknooppunten bereikbaar vanaf een ingang. Vermijd cycli en inkomende verbindingen naar ingangsknooppunten. Neem een Then-actie op. Valideer gewijzigde routes. Geïmporteerde Delay-knooppunten vereisen een positieve duur. Het huidige menu Add biedt geen Delay.

</details>

## Variabelen, tests en activering {#variables-tests-and-activation}

Volg de verbonden factuurworkflow in de echte DocBits-ontwerper. Open Variables, vergelijk de typen en het formulier voor documentverwijzingen, zoek Validate, bereid tests met een document of Custom Data voor en herken Save en activering. De testscènes tonen de configuratie van voorbeeldinvoer; ze tonen geen uitgevoerd resultaat.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/nl.mp4" %}

[Video openen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/nl.mp4) · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/nl.vtt) · 1:59

<details>
<summary>Transcriptie</summary>

Open Variables met het accoladesymbool. Kies Text, Number, Yes or No of Document. Zoeken vindt variabelenamen. Een Document-variabele bevat een verwijzing die een specifieke workflowactie instelt. Dit formulier accepteert geen documentwaarden.

Kies een unieke naam, type en beginwaarde. Aanmaken, wijzigen en verwijderen van variabelen wordt direct voor de organisatie opgeslagen. Andere workflows kunnen deze waarden delen. Het canvas opslaan of verwerpen maakt variabelewijzigingen niet ongedaan.

Selecteer Validate. Bekijk fouten en waarschuwingen boven het canvas. Klik op een melding om het bijbehorende knooppunt te focussen. Controleer acties, ingangsverbindingen, ankerpunten, cycli en samenvoegingen. Structurele validatie bewijst niet dat de uitvoeringsgegevens juist zijn.

Afspelen in de werkbalk opent Select Test Document. Kies een document, Custom Data of Test Without Document voor onafhankelijke kaarten. Afspelen op Start begint direct. Tests gebruiken het huidige canvas, inclusief niet-opgeslagen wijzigingen, en simuleren destructieve acties.

Maak aparte tests boven, onder en precies op duizend, plus ontbrekende gegevens. Controleer na de uitvoering de knooppuntmeldingen en looptijden: groen succes, oranje onwaar, rood fout, grijs overgeslagen. Test correcties opnieuw; gebruik Test Manager voor herhaalbare scenario’s.

Automatisch opslaan bewaart na wijzigingen ongeveer elke dertig seconden een lokaal browserconcept. Sla uitdrukkelijk op de server op. De activeringsschakelaar is niet beschikbaar vóór de eerste opslag. Controleer de ingeschakelde status in Workflow List voordat je automatische uitvoering verwacht.

</details>

## De juiste uitvoering vinden {#find-the-relevant-execution}

{% hint style="info" %}
Testversie: echte DocBits-documentacties, Document Flow, staptijden, lege Workflow Logs en status- en datumfilters. Het demonstratiedocument heeft geen opgeslagen Advanced Workflow-uitvoering. Uitvoeringsrijen, paginering en knooppuntdiagnose zijn niet opgenomen in deze testversie.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/nl.mp4" %}

[Video openen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/nl.mp4) · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/nl.vtt) · 1:52

<details>
<summary>Transcriptie</summary>

**Begin bij het document**

Open in het document-Dashboard het menu Actions en kies Document flow. De echte verwerkingsgeschiedenis toont import en OCR. Open een stap om de wachttijd en verwerkingstijd te bekijken. Deze verwerkingsstappen staan los van Advanced Workflow-knooppunten.

**Lees de echte tellers**

Hier staan de Workflow Logs van hetzelfde document. Blauw is het totaal, rood zijn fouten, geel zijn niet-vervulde voorwaarden en groen zijn successen. Dit demonstratiedocument heeft geen vastgelegde workflowuitvoeringen. Daarom tonen alle vier de tellers nul.

**Controleer de uitvoeringskolommen**

De tabel bevat kolommen voor workflownaam, aanmaaktijd, looptijd en resultaat. Gebruik de tijdstempel om herhaalde uitvoeringen te onderscheiden. Deze testversie heeft geen uitvoeringsrij om te openen. Een lege lijst bewijst op zichzelf geen uitvoeringsfout.

**Open de statusfilters**

Het afstelpictogram opent het werkelijke filtermenu. Sorteer op naam of aanmaaktijd en kies oplopende of aflopende volgorde. Status biedt succes, niet-vervulde voorwaarde en fout. De interface die je hier ziet, is het echte DocBits-scherm.

**Kies datums en wis filters**

Kies een periode met de start- en eindvelden of de kalender. Datums gebruiken jaar, maand en dag. Toepassen vraagt de resultaten op. Filters wissen herstelt de selecties. Wis de zoekopdracht afzonderlijk. In deze versie blijven de maandnamen in de kalender Engels.

**Testversie: een opgeslagen uitvoering ontbreekt nog**

Met deze testversie controleer je de documentnavigatie, verwerkingsdetails en logbediening. Een opgeslagen Advanced Workflow-uitvoering is nog nodig om echte rijen, paginering, routes en knooppuntmeldingen te tonen. Die resultaten worden in deze video niet nagebootst.

</details>

## Knooppunten volgen en onderzoeken {#trace-nodes-and-diagnose}

Vouw een geavanceerde uitvoering uit, selecteer knooppunten, onderscheid onware voorwaarden, fouten en overgeslagen knooppunten, bekijk samenvoegingsresultaten en corrigeer, test en controleer daarna de workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/nl.mp4" %}

[Video openen](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/nl.mp4) · [Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/nl.vtt) · 1:43

<details>
<summary>Transcriptie</summary>

Vouw de workflowrij uit. Een geavanceerde uitvoering toont de graaf links en meldingen rechts. Standaardworkflows tonen een reeks kaarten. De beschikbare uitvoeringsgegevens beschrijven die run, die kan afwijken van de huidige ontwerper.

Verschuif of zoom en klik op een knooppunt. Card Logs toont de meldingen. Regelknooppunten, waaronder Wait ALL en Wait ANY, kunnen meldingen op knooppuntniveau tonen. Lees de melding samen met het geselecteerde knooppunt en de tijdstempel van de uitvoering.

Groen betekent succes, oranje onware voorwaarde, rood fout en grijs overgeslagen. Een overgeslagen knooppunt is niet uitgevoerd. Controleer of een andere tak is gekozen of een vereiste ingang van de samenvoeging ontbrak voordat je dat knooppunt wijzigt.

Volg de werkelijke route vanaf de ingang. Bekijk bij een onware bedragcontrole de oranje route. Lees bij een fout de melding en bekijk de rode route. Een foutafhandeling kan slagen terwijl de hele uitvoering de oorspronkelijke fout blijft melden.

Controleer bij Wait ALL elke bron en verbonden uitkomst. Zoek bij ANY of OR een passende bron. Twee ankerpunten van één bron zijn geen onafhankelijke goedkeuringen. Een oranje voorwaarderesultaat kan bedoeld zijn.

Noteer workflownaam, documentverwijzing, tijdstempel, knooppunt en exacte melding. Corrigeer de configuratie of gegevens en test daarna een herhaalbaar scenario. Sla op en controleer de activering. Vergelijk een nieuwe uitvoering met de oude run. Eerdere logboeken beschrijven nog steeds eerder gedrag.

</details>

Ga verder met de [handleiding Advanced Workflows](README.md) of [Workflow Logs](../workflow-logs.md).

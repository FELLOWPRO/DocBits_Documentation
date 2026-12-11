# Een kennisbank inrichten

Wanneer u een kennisbank aanmaakt, bepaalt u hoe DocBits uw documenten leest. Deze pagina legt elke keuze uit met een voorbeeld, zodat u de eerste keer de juiste kiest. Sommige keuzes kunt u niet meer wijzigen zodra de kennisbank documenten bevat.

{% hint style="info" %}
In het dialoogvenster **Een kennisbank creëren** ziet u eerst alleen de naam. Open de rij **Advanced** om het type, de indexering, de beschrijving, de chunking en de overige instellingen hieronder te zien. De instellingen van een bestaande kennisbank opent u met het tandwielpictogram naast het tabblad **Documents**.
{% endhint %}

## Stap 1: Het type kiezen

| Type | Kies het wanneer | Voorbeeld |
| --- | --- | --- |
| **Op documenten gebaseerd** | U bestanden hebt die mensen lezen: contracten, richtlijnen, handleidingen, pakbonnen. | Een map met leverancierscontracten. U vraagt "Wat is de opzegtermijn in het contract met leverancier X?" en het antwoord noemt het contract. |
| **Veelgestelde vragen** | U al een lijst met vragen met vaste antwoorden hebt. | De lijst van uw supportteam "Hoe zet ik mijn wachtwoord terug?" met het goedgekeurde antwoord. |

* **Op documenten gebaseerd** leest hele bestanden en verdeelt ze in passages. Dit is de juiste keuze voor de meeste kennisbanken.
* **Veelgestelde vragen** is voor gestructureerde lijsten met vragen en antwoorden, niet voor gewone documenten. Een FAQ-kennisbank heeft zijn eigen **FAQ Settings** en biedt de onderstaande instellingen voor indexering, chunking, geavanceerde opties en grafiek niet aan.

{% hint style="warning" %}
Het type kunt u niet meer wijzigen zodra de kennisbank inhoud bevat.
{% endhint %}

## Stap 2: Kiezen hoe documenten worden geïndexeerd

| Indexering | Wat het doet | Kies het wanneer |
| --- | --- | --- |
| **RAG-zoekopdracht** | Verdeelt elk document in passages en maakt ze doorzoekbaar op betekenis en op trefwoord. | U nauwkeurige antwoorden uit bepaalde passages wilt: "Wat zegt clausule 7?" |
| **Wiki-kennisbank** | Bouwt met hulp van het taalmodel gekoppelde samenvattingspagina's uit uw documenten. | U een overzicht en verbanden tussen onderwerpen wilt: "Welke producten levert deze leverancier?" |

U kunt beide inschakelen.

{% hint style="warning" %}
De indexering kunt u alleen wijzigen zolang de kennisbank leeg is. Voegt u eerst documenten toe, dan moet u de kennisbank leegmaken om haar te wijzigen.
{% endhint %}

## Stap 3: De kennisbank beschrijven

De **Beschrijving van de kennisbank** (maximaal 200 tekens) vertelt mensen en agents wat erin zit. Agents lezen haar om te beslissen of een vraag bij deze kennisbank hoort, dus een goede beschrijving stuurt de juiste vragen naar de juiste plek.

Een goede beschrijving noemt:

* het onderwerp ("Leverancierscontracten 2023 tot 2026"),
* het soort documenten ("ondertekende PDF-contracten en addenda"),
* waar de kennisbank niet voor is ("geen facturen, die staan in de kennisbank Facturen").

**Door AI gegenereerde beschrijving:** Upload documenten, wacht tot hun samenvattingen klaar zijn en gebruik dan **Generate AI description**. DocBits schrijft de beschrijving op basis van de documenten. Uw eigen tekst wordt nooit overschreven; met **Use as description** kopieert u haar naar het beschrijvingsveld (ingekort tot 200 tekens), waarna u opslaat. De kaart noemt ook onderwerpen en typische vragen en toont wanneer ze is gegenereerd en uit hoeveel documenten.

{% hint style="info" %}
Genereren vereist een suborganisatie. Werkt u in de bovenliggende organisatie, kies dan eerst een suborganisatie. In de bovenliggende organisatie kan niets worden aangemaakt of geüpload.
{% endhint %}

## Stap 4: Het documenttype kiezen (chunking)

DocBits verdeelt elk document in passages (chunks). Te kleine chunks verliezen context; te grote chunks maken antwoorden vaag. De knoppen **Document kind** vullen verstandige waarden in voor de meest voorkomende gevallen. U kunt daarna nog steeds elke waarde wijzigen.

| Document kind | Hoe het splitst | Kies het voor |
| --- | --- | --- |
| **Standard** | Kiest een strategie per document. Kleine passages geven hun omringende sectie terug. | Gemengde documenten. Begin hier als u twijfelt. |
| **Scans** | Splitst op zinnen met meer overlap, omdat uit scans gelezen tekst geen kopteksten heeft. | Gescande brieven, faxen, gefotografeerde pagina's. |
| **Long reports** | Splitst bij kopteksten in grotere passages en geeft de omringende sectie terug. | Jaarverslagen, auditrapporten, handleidingen met hoofdstukken. |
| **Tables / Excel** | Houdt tabellen bij elkaar zonder overlap. Samenvattingen noemen het blad en elke kolom. | Prijslijsten, voorraadlijsten, spreadsheets. |
| **Contracts** | Splitst bij clausules en kopteksten met overlap, zodat een clausule haar context behoudt. Duits en Engels. | Contracten, algemene voorwaarden, raamovereenkomsten. |
| **Custom** | Verschijnt automatisch wanneer uw waarden bij geen enkele voorinstelling passen. DocBits noemt de dichtstbijzijnde voorinstelling. | Alles wat u zelf hebt afgestemd. |

Onder **Chunking-instellingen** stelt u ook de chunkgrootte in, de overlap tussen chunks, parent-child chunking en taalhints. Met **Preview chunking** plakt u een voorbeeldtekst en ziet u hoe die zou worden gesplitst, zonder een document te uploaden.

{% hint style="warning" %}
Controleer uw waarden nadat u de chunking-instellingen hebt opgeslagen. In eerdere tests werd het opslaan van de sectiegrootte niet altijd overgenomen.
{% endhint %}

## Stap 5: Geavanceerde instellingen

Alle zijn optioneel. Ze veranderen hoe lang het verwerken van een document duurt.

| Instelling | Wat ze doet | Voorbeeld |
| --- | --- | --- |
| **AI Question Generation** | Schrijft bij elke passage verwante vragen terwijl het document wordt gelezen. Zo vindt de zoekfunctie een passage ook als iemand met andere woorden vraagt. De verwerking duurt langer. U kunt het model, het aantal vragen (1 tot 10) en instructies instellen. | Instructie: "Schrijf vragen zoals een inkoper ze zou stellen." |
| **Automatic Tagging** | Kiest na het lezen passende tags uit de tags die u al hebt aangemaakt. Maakt of verwijdert nooit tags en kost één extra modelaanroep. U kunt de tags per document beperken en documenten overslaan die al tags hebben. | De tags "Contract", "Factuur", "Offerte" worden automatisch toegewezen. |
| **Auto-generate knowledge base description** | Houdt de beschrijving actueel nadat documenten zijn toegevoegd, verwijderd of opnieuw samengevat. | Een kennisbank die elke week groeit. |
| **Table Metadata Instructions** | Voegt zakelijke context toe aan de samenvattingen van CSV- en Excel-bestanden. | "Dit is een prijslijst. Bedragen zijn in EUR en per 100 stuks." |

## Stap 6: Kennisgrafiek

De **Knowledge Graph** is een aparte instelling. Ze verschijnt onder **Indexering en parsing** alleen wanneer uw beheerder de functie **Knowledge graph** voor de organisatie heeft ingeschakeld en u in een suborganisatie werkt. Schakel **Enable Entity-Relationship Extraction** in en DocBits leest de tekst en vindt de dingen erin (entiteiten, zoals bedrijven, personen of producten) en hoe ze samenhangen (relaties).

Voorbeeld: uit de zin "Müller GmbH levert de pomp P-200 aan de fabriek in Hamburg" bewaart de grafiek *Müller GmbH*, *pomp P-200* en *Hamburg* als entiteiten, met de relaties "levert" en "bevindt zich in".

U kunt de relatietypen invoeren waarnaar gezocht moet worden, instructies toevoegen zoals "richt je op contractpartijen, bedragen en data", en de extractie met een voorbeeldtekst testen voordat u haar gebruikt.

{% hint style="info" %}
Dit is niet hetzelfde als de linkgrafiek binnen een Wiki. De Wiki-grafiek toont verwijzingen tussen Wiki-pagina's. De kennisgrafiek toont entiteiten en relaties die uit uw tekst zijn gehaald. Het resultaat ziet u in de [Kennisgrafiekverkenner](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-nl.png" alt="Tabblad Kennisbank met de knop Een kennisbank creëren, een melding over organisation-wide kennisbanken en kaarten van kennisbanken met hun aantal documenten"><figcaption><p>Het tabblad Kennisbank.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-nl.png" alt="Dialoogvenster Een kennisbank creëren, Basisgegevens, met naam, kennisbanktype Op documenten gebaseerd of Veelgestelde vragen, indexeringsstrategie RAG-zoekopdracht of Wiki-kennisbank en beschrijving"><figcaption><p>Het dialoogvenster "Een kennisbank creëren".</p></figcaption></figure>

## Volgende stappen

* [Wat is de DocBits-kennisbank?](what-is-the-knowledge-base.md)
* [Taken en waar u ze vindt](tasks-and-where-to-find-them.md)
* [De juiste agent kiezen](choose-the-right-agent.md)

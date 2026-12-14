# Beheer

Onder Instellingen, Organisatie, Functies ziet u de status van elke functie. **Aan:** de organisatie staat de functie toe. **Uit:** de functie wordt aangeboden, maar is uitgeschakeld; controleer de vereisten, daarna kan een beheerder de functie inschakelen. **Nog niet beschikbaar:** de functie wordt momenteel niet aangeboden in uw omgeving en kan niet worden ingeschakeld. [Samenwerken met meerdere agenten](multi-agent.md)

Deze pagina is bedoeld voor beheerders. Ze noemt alles wat u voor Company Brain instelt en waar u het vindt. Leden zonder beheerdersrechten gebruiken Chat, de kennisbanken en de agents die u beschikbaar stelt.

## Company Brain inschakelen

1. Open **Settings** → **Module** → **Document Integration**.
2. Zoek de kaart **Company Brain** en schakel die in.

Het item **Company Brain** verschijnt daarna in het linkermenu. De kaart zegt ook waar de functies staan: webzoekopdrachten, skills, geheugen, kennisgrafiek en meer worden ingesteld in de instellingen van Company Brain, onder Functions. Een knop opent die instellingen.

## Het tabblad Organisation

Al het andere dat u voor de hele organisatie instelt, staat onder **Company Brain** → **Instellingen** → **Organisation**. Alleen beheerders zien dit tabblad. **My settings** ernaast bevat uw persoonlijke instellingen. Zie [Goedkeuringen en toegangsniveaus](approvals.md).

Het tabblad heeft drie delen: **Model Settings**, **Industry templates** (in het Nederlandse scherm **Industriële sjablonen**) en **Functions**.

### Model Settings

De lijst toont de modellen van uw organisatie per soort: **Chat**, **Embedding**, **ReRank** en **Vision**. De standaardmodellen van DocBits zijn **DocBits Fast**, **DocBits Vision**, **DocBits Embedding** en **DocBits Reranker**. Met **Add Model** voegt u een eigen model toe. Een eigen model geldt voor de hele organisatie, inclusief alle suborganisaties. Elk lid kan het gebruiken en niemand kan de sleutel lezen. Vragen en documentinhoud gaan naar de aanbieder van dat model.

### Industriële sjablonen (Industry templates)

Negen kaarten, één per branche. **Inschakelen** maakt drie kennisbanken en drie agents aan voor uw hele organisatie. Uitschakelen verwijdert de agents weer. Kennisbanken en documenten blijven. Zie [Brancheprofielen](industry-templates/README.md).

<figure><img src="../../.gitbook/assets/cb-templates-nl.png" alt="Sectie Industriële sjablonen met de kaarten Bouw, Chemicaliën, Elektrisch, Handel, Voedsel, Levenswetenschappen, Werktuigbouwkunde, Legal and contracts en Vervoer, elk met de aanduiding 3 agenten en 3 kennisbanken en een knop Inschakelen"><figcaption><p>De negen brancheprofielen. De kaarten van uitgeschakelde profielen bieden Inschakelen aan.</p></figcaption></figure>

### Functions

Sommige functies sturen gegevens buiten DocBits of draaien buiten uw organisatie. Elke functie staat uit totdat u haar inschakelt, en de instelling geldt voor de hele organisatie, inclusief alle suborganisaties. De functies stelt u alleen hier in, niet in de module-instellingen.

<figure><img src="../../.gitbook/assets/cb-functions-nl.png" alt="Sectie Functions met schakelaars voor Web search, Web search without confirmation, Import from web addresses, Data sources en verdere functies"><figcaption><p>De functies van Company Brain. Elke schakelaar geldt voor de hele organisatie.</p></figcaption></figure>

| Functie | Wat ze doet |
| --- | --- |
| **Webzoekopdracht** (Web search) | De assistent mag het internet doorzoeken. Zoekopdrachten verlaten DocBits. Zie [Webzoekopdrachten inschakelen en beheren](web-search-admin.md). |
| **Webzoekopdracht zonder bevestiging** (Web search without confirmation) | Een zoektekst die uit de vraag zelf komt, wordt verstuurd zonder te vragen. Vereist dat webzoekopdrachten aan staan. |
| **Importeren vanaf webadressen** (Import from web addresses) | Pagina's van webadressen kunnen aan kennisbanken worden toegevoegd. DocBits haalt deze adressen van internet op. |
| **Gegevensbronnen** (Data sources) | Koppel externe diensten als bron van documenten. Met deze diensten worden gegevens uitgewisseld. |
| **Codesandbox** (Code sandbox) | De assistent voert programmacode uit in een afgeschermde omgeving en kan daarmee bestanden maken. |
| **Vaardigheden** (Skills) | Installeer en gebruik extra vaardigheden voor de assistent. Ze komen uit externe bronnen. Vereist de code sandbox. |
| **Lokale browser** (Local browser) | De assistent mag een browser op een gekoppelde computer bedienen en daar webpagina's openen. |
| **Geheugen** (Memory) | De assistent onthoudt details over personen over gesprekken heen en slaat ze op. |
| **Spraakinvoer** (Voice input) | Gesproken invoer wordt naar een spraakdienst gestuurd en in tekst omgezet. |
| **Eigen modellen** (Own models) | Gebruik uw eigen AI-modellen met uw eigen sleutel. |
| **Kanalen** (Channels) | Maak de assistent van buitenaf bereikbaar, bijvoorbeeld via chatdiensten. |
| **MCP-diensten** (MCP services) | Externe toolservices die de assistent mag aanroepen. Vragen en gegevens worden naar deze diensten gestuurd. |
| **Afbeeldingen en documenten met foto's** (Images and documents with pictures) | Afbeeldingen uit vragen en documenten worden naar de AI-dienst van het platform gestuurd om te worden beschreven. Foto's kunnen personen tonen. |
| **Kennisgrafiek** (Knowledge graph) | Entiteiten en relaties worden met het AI-model uit documenten gehaald en bij de kennisbank opgeslagen. Nodig voor contractpartijen en grafiekvragen. Zie [Kennisgrafiek](knowledge-graph.md). |
| **Automatisch importeren van DocBits-documenten** (Automatic import of DocBits documents) | Documenten van de gekozen typen worden naar een kennisbank gekopieerd zodra ze de gekozen status bereiken. Een document in DocBits verwijderen verwijdert de kopie. |
| **Invoice processing times** | De assistent kan opzoeken waar de dagen van één factuur zijn gebleven. Zie [Verwerkingstijden van facturen instellen](invoice-processing-times-setup.md). |
| **Unit of measure reconciliation** | De assistent vergelijkt factuur, inkooporder, goederenontvangst en vrachtbrief regel voor regel. Alleen lezen. Zie [Afstemming van maateenheden instellen](uom-reconcile-setup.md). |
| **Supply chain investigations** | Vijf onderzoekstools voor orderwijzigingen, goederenontvangst, vervaldata, afstemming en leverancierskwaliteit. Alleen onderzoek, geen boekingen. |

Sommige schakelaars tonen **Nog niet beschikbaar.** in uw omgeving. Die functie wordt daar niet aangeboden. Zelf toegevoegde modellen zijn alleen bruikbaar zolang **Eigen modellen** (Own models) op **Aan** staat. Wij beloven webzoekopdrachten, kanalen, codesandbox, gegevensbronnen of een bepaald kanaal of een bepaalde koppeling niet voor uw omgeving; het scherm Functies toont wat uw organisatie kan gebruiken. In onze ontwikkelomgeving toonde **Eigen modellen** bij de laatste controle **Aan**, terwijl **Webzoekopdracht** (Web search), **Kanalen** (Channels), **Codesandbox** (Code sandbox) en **Gegevensbronnen** (Data sources) **Nog niet beschikbaar.** toonden.

<!-- Beleg: Oberfläche dev (Company Brain, Settings, Organisation, Functions), Stand 14.12.2026 (Ticket CORE-7990). Eigene Modelle An; Websuche, Kanäle, Code-Umgebung und Datenquellen Noch nicht verfügbar. Nicht als Zusage für andere Umgebungen formuliert. -->

## Suborganisaties

Een kennisbank hoort bij een suborganisatie. Zo blijven documenten en antwoorden gescheiden tussen de eenheden van één organisatie.

* In de bovenliggende organisatie kunt u lezen en toewijzen, maar niets aanmaken of uploaden. Maak kennisbanken aan en upload documenten in een suborganisatie.
* Kennisbanken zonder suborganisatie zijn gemarkeerd als **Organisation-wide** en zijn in de weergave van de suborganisatie alleen-lezen. De banner met de melding dat er organisation-wide kennisbanken zonder suborganisatie zijn, alleen-lezen in deze weergave, heeft de knop **Assign**. Een kaart biedt **Assign to sub-organisation** aan.
* Agents en automatiseringen volgen dezelfde toewijzing. Een lid ziet de kennisbanken, agents en automatiseringen van de suborganisatie waarin hij of zij werkt.
* Functies en profielen gelden voor de hele organisatie, inclusief elke suborganisatie.

## Rollen

* **Administrator:** schakelt de module, de brancheprofielen en de functies in en uit en stelt het plafond van het toegangsniveau in.
* **Contributor (standaardrol voor leden):** uploadt, bewerkt en verwijdert eigen kennisbanken en maakt nieuwe aan.
* **Viewer:** leest en stelt vragen. Uploaden, bewerken, verwijderen, aanmaken en downloaden zijn geblokkeerd.

## Checklist voor de start

1. Schakel **Company Brain** in onder **Settings** → **Module** → **Document Integration**.
2. Open **Company Brain** → **Instellingen** → **Organisation** en schakel het profiel van uw branche in.
3. Bepaal welke functies u nodig hebt. Laat de rest uit.
4. Controleer het **Hoogste toegangsniveau** onder **Instellingen** → **Assistant** → **My settings**.
5. Maak een suborganisatie aan of kies er een en upload de eerste documenten.
6. Stel drie vragen waarvan u het antwoord kent, en één over iets dat niet in de documenten staat.

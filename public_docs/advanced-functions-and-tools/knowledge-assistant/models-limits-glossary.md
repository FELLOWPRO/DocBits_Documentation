# Modellen, grenzen en verklarende woordenlijst

Deze pagina legt uit wat de Knowledge Assistant gebruikt om te lezen, te zoeken en te antwoorden, wat de kennisgrafiek niet kan en welke termen in dit onderdeel voorkomen.

## Wat hij gebruikt

De Knowledge Assistant werkt met modellen met verschillende taken. Het platform stelt ze beschikbaar.

| Taak | Wat het doet |
| --- | --- |
| **Embeddingmodel** | Zet tekst om in getallen, zodat vergelijkbare passages kunnen worden gevonden. Het wordt gebruikt bij het lezen van documenten en bij uw vraag |
| **Rerankingmodel** | Sorteert de gevonden passages op hoe goed ze de vraag beantwoorden |
| **Chatmodel** | Schrijft het antwoord. Het leest ook documenten om de verbindingstypen van de kennisgrafiek voor te stellen |
| **Visiemodel** | Leest foto's en afbeeldingen in documenten |

Vragen over de verwerkingslocatie, het gebruikte taalmodel en verwerkersovereenkomsten worden voor uw omgeving bindend beantwoord in uw offerte. Deze documentatie doet daarover geen uitspraak.

## Waar de kennisgrafiek wordt bewaard

De verbindingen van de kennisgrafiek worden opgeslagen in hetzelfde zoeksysteem als uw documenten (OpenSearch). De beoordeling van verbindingstypen ([Verbindingstypen beoordelen](review-connection-types.md)) en de bronnen ([Kiezen waar een verbinding vandaan komt](set-connection-source.md)) werken met deze opslag. Gebruikt een kennisbank een andere grafiekopslag, dan wordt de beoordeling niet aangeboden.

## Grenzen

* **Verborgen tot goedkeuring.** Als **Find new connection types automatically** is ingeschakeld, verschijnen nieuwe verbindingstypen pas in zoekopdrachten en chat wanneer iemand ze goedkeurt.
* **Alleen nieuwe documenten.** Het inschakelen van de instelling en het opslaan van een bronregel gelden voor documenten die daarna worden gelezen. Bestaande verbindingen veranderen niet.
* **Eén bron per document.** Een document telt als document, DocBits-document, tabel of wiki-pagina, nooit als twee tegelijk.
* **Voorstellen hangen af van het model.** Welke verbindingstypen worden voorgesteld, hangt af van het taalmodel en van uw documenten. De namen kunnen per document verschillen ("stelt uit", "heeft uitgesteld"). Gebruik **It is the same as …** om ze samen te voegen.
* **Regels per itemtype** hangen af van het type dat het model benoemt. Ze zijn minder nauwkeurig dan regels op verbindingstypen.
* **Omvang.** De beoordeling toont maximaal de 100 meest voorkomende typen per lijst. De lijst met goedgekeurde typen bevat maximaal 50 typen.
* **Wie kan beslissen.** Alleen mensen die de kennisbank mogen bewerken, kunnen beoordelen en beslissen.

## Verklarende woordenlijst

| Term | Betekenis |
| --- | --- |
| **Kennisbank** | Een verzameling documenten waarover u vragen kunt stellen |
| **Kennisgrafiek** | De dingen die in de documenten zijn gevonden (items) en de verbindingen daartussen |
| **Item** | Eén ding in de grafiek, bijvoorbeeld een bedrijf, een factuur of een bestelling |
| **Itemtype** | Wat een item is, bijvoorbeeld "Bestelling" of "Leverancier". Het kan worden gebruikt voor een bronregel |
| **Verbinding** | Een koppeling tussen twee items, bijvoorbeeld "Mueller GmbH stelt factuur RE-2291 uit" |
| **Verbindingstype** | De soort van een verbinding, bijvoorbeeld "stelt uit" |
| **Goedgekeurd, afgewezen** | Uw beslissing over een voorgesteld verbindingstype. Afgewezen typen zijn verborgen en worden niet opnieuw voorgesteld |
| **Bron** | Waar een verbinding is gevonden: document, DocBits-document, tabel of wiki |
| **Suborganisatie** | Een deel van uw organisatie in DocBits. Kennisbanken en documenten horen bij suborganisaties. Zie [Wat het wel en niet kan](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | De weergave over alle suborganisaties. Ze is alleen-lezen en chats blijven privé. Om een kennisbank aan te maken of documenten te uploaden, kiest u eerst een suborganisatie |

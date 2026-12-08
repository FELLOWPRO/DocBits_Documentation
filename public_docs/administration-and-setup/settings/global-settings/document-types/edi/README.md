# e-docs

Elektronische documenten zoals XRechnung, ZUGFeRD/Factur-X, CFDI of FatturaPA komen binnen als XML of als hybride PDF. DocBits leest het bestand, extraheert de factuurgegevens en maakt daar een leesbare PDF van. In de **E-Doc**-instellingen staan de regels voor elk formaat dat uw organisatie gebruikt.

**Wanneer hebt u deze pagina nodig?** In de meeste gevallen volstaan de standaardregels en hoeft u niets te wijzigen. Open het E-Doc-beheer wanneer een veld van de verkeerde plek wordt gelezen, een documenttype zoals een creditnota niet wordt herkend, of uw klant een lay-outwijziging in de leesbare PDF wil. Regels wijzigen is een taak voor beheerders die het betreffende XML-formaat kennen. De E-Doc-pagina's tonen Nieuw, Alles terugzetten naar de standaardinstellingen en Verwijderen alleen aan beheerders; de overige acties zijn zichtbaar voor elke gebruiker die de pagina kan openen. Beperk de toegang tot de pagina dus tot mensen die regels mogen wijzigen.

{% hint style="warning" %}
**Gevolgen voor lopende documenten:** De actieve versie van een regel geldt voor alle nieuwe elektronische documenten van dat formaat in uw organisatie. Test wijzigingen eerst op een concept met een voorbeelddocument en activeer het concept pas wanneer het resultaat klopt. Documenten die al zijn verwerkt, worden niet gewijzigd door het activeren van een nieuwe versie.
{% endhint %}

## De E-Doc-beheer openen

1. Open **Instellingen → Documentverwerking → Documenttypen**.
2. Selecteer het documenttype, bijvoorbeeld **Factuur**, en open **E-Doc** in de voettekst van de kaart. De koppeling verschijnt alleen voor documenttypen die elektronische documenten ondersteunen.

De formaten zijn per land gegroepeerd. Elk land toont zijn vlag, zijn naam en hoeveel formaten het bevat.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-nl.png" alt="Het E-Doc-beheer met per land gegroepeerde formaten, elk land met vlag, naam en aantal formaten"><figcaption><p>De formaten zijn per land gegroepeerd en staan aanvankelijk ingeklapt.</p></figcaption></figure>

Selecteer een land om de formaten te openen. Binnen een land staat de nieuwste versie vooraan. Gecombineerde formaten zoals Factur-X / ZUGFeRD staan onder Duitsland. Het zoekveld doorzoekt formaat- en landnamen tegelijk; DocBits onthoudt uw zoekopdracht per gebruiker en documenttype.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-nl.png" alt="Duitsland geopend in het E-Doc-beheer, met de Duitse formaten en hun aantal stappen"><figcaption><p>Open een land om de formaten te zien.</p></figcaption></figure>

## Formaten en hun stappen

Elk formaat toont zijn stappen als drie kaarten met pijlen, in de volgorde waarin DocBits ze uitvoert:

| Stap | Wat hij doet |
| --- | --- |
| **Transformatie** | Zet de inkomende XML om naar de DocBits-XML. |
| **Extractiepaden** | Bepaalt welke waarden DocBits uit de getransformeerde XML haalt. |
| **Voorbeeld** | Bepaalt de lay-out van de leesbare PDF die DocBits maakt. |

De overige attributen van het formaat, bijvoorbeeld de Structure Descriptor van EDI-formaten, staan onder de kaarten. Elke kaart toont of de stap **Standaard** of **Aangepast** is, het type (XSLT of JSON), het versienummer en de datum. Een land en een formaat tonen een badge **aangepast** met het aantal aangepaste stappen dat ze bevatten.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-nl.png" alt="Een uitgeklapt formaat in het E-Doc-beheer met de kaarten Transformatie, Extractiepaden en Voorbeeld, verbonden door pijlen"><figcaption><p>De drie stappen van een formaat: Transformatie, Extractiepaden en Voorbeeld.</p></figcaption></figure>

Selecteer een kaart om die stap te openen. Het menu met de drie puntjes op een kaart biedt deze acties:

| Actie | Wanneer | Wat het doet |
| --- | --- | --- |
| **Aanpassen** | Standaardstap | Maakt een eigen kopie voor uw organisatie (versie 1 van uw aangepaste stap) en opent die. De standaard blijft ongewijzigd. |
| **Bewerken** | Aangepaste stap | Opent de stap. |
| **Terugzetten naar standaardinstellingen** | Aangepaste stap | Verwijdert uw aangepaste stap met **al haar versies**, zodat de standaard weer geldt. Dit kan niet ongedaan worden gemaakt. |
| **Verwijderen** | Beheerdersweergave | Verwijdert de aangepaste stap met al haar versies. Een standaardstap kan niet worden verwijderd. Dit kan niet ongedaan worden gemaakt. |

Boven de kaarten voegt **Nieuw** een extra attribuut voor het formaat toe, en **Alles terugzetten naar de standaardinstellingen** (alleen zichtbaar wanneer er aangepaste stappen bestaan) verwijdert alle aangepaste stappen van het formaat met al hun versies. De interface toont **Nieuw**, **Alles terugzetten naar de standaardinstellingen** en **Verwijderen** alleen aan beheerders.

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-nl.png" alt="Driepuntsmenu van de kaart Transformatie van het EDI-formaat met de actie Aanpassen"><figcaption><p>Het driepuntsmenu van een standaardstap biedt <strong>Aanpassen</strong>.</p></figcaption></figure>

## Een stap bewerken

De detailpagina heeft voor alle drie de stappen dezelfde opbouw:

* De kop toont het formaat en een dropdown met zijn versies, inclusief de status van elke versie. Via de dropdown kunt u een versie activeren, bewerken of verwijderen.
* **Builder**, **Code** en **Stroom** schakelen tussen de visuele editor, het onderliggende stylesheet of JSON, en het pijplijnresultaat.
* **Voorbeelddocument** biedt de nieuwste documenten van dit formaat aan; u kunt ook een document-ID of URL plakken.
* **Alle stappen uitvoeren** voert transformatie, extractie en voorbeeld voor het voorbeelddocument in één keer uit. Een uitvoering is beperkt tot 5 MB per waarde en 20 uitvoeringen per minuut voor uw organisatie; wacht even als DocBits meldt dat er te veel verzoeken zijn.
* **Opslaan** (of **Ctrl + S**) slaat een concept op. Opslaan is uitgeschakeld zolang de XML (XSLT) of JSON ongeldig is, zodat fouten worden onderschept voordat ze worden opgeslagen.
* Als u een stap met niet-opgeslagen wijzigingen verlaat, vraagt DocBits of u wilt annuleren, verwerpen of opslaan.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-nl.png" alt="Versie-dropdown van de EDI-transformatie geopend in de kop, met v4 Actief, v3 Goedgekeurd en v2 Goedgekeurd met hun datums, vinkjes om te activeren en potloden om te bewerken"><figcaption><p>De versie-dropdown toont elke versie met haar status en biedt de acties activeren en bewerken.</p></figcaption></figure>

Een actieve of al gebruikte versie bewerken verandert haar niet: DocBits maakt een conceptkopie en opent die. Een standaardstap wordt nooit gewijzigd: de eerste bewerking maakt een eigen kopie voor uw organisatie. Een ongebruikt concept wordt ter plekke bewerkt. Een handgeschreven stap is nog geen builder-sjabloon: het tabblad **Builder** meldt dat en biedt **Nieuwe versie maken en omzetten** aan, en het tabblad **Code** toont hetzelfde aanbod als banner (**Omzetten naar builder-sjabloon**). Omzetten maakt een nieuwe versie, en het origineel blijft beschikbaar en actief totdat u de nieuwe activeert.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-nl.png" alt="Tabblad Builder van de EDI-stap Voorbeeld met de melding Deze stap is nog geen builder-sjabloon en de knoppen Code tonen en Nieuwe versie maken en omzetten"><figcaption><p>Een handgeschreven stap kan worden omgezet in een builder-sjabloon.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-nl.png" alt="De detailpagina van een transformatie met de versie-dropdown, de tabbladen Builder, Code en Stroom, de voorbeelddocumentkiezer en het stylesheet in de code-editor"><figcaption><p>De detailpagina: versie-dropdown in de kop, tabbladen Builder, Code en Stroom, voorbeelddocument en de stap zelf.</p></figcaption></figure>

### Transformatie

De **Builder** toont de bron-XML links, de mapping in het midden en de resulterende XML rechts. Selecteer een element in de bronboom en sleep het naar een veld, of voeg een vaste tekstwaarde toe.

Een veld kan uit meerdere delen bestaan, en elk deel kan een voorwaarde hebben: **bestaat**, **ontbreekt**, **is gelijk aan**, **is niet gelijk aan** of een vrije XPath-expressie, gekoppeld met **alle** of **een**. De drie deelvensters zijn in grootte aan te passen, en het resultaatgebied heeft een **Velden**-lijst en de **XML**-weergave.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-nl.png" alt="Tabblad Builder van de EDI-transformatie met links de bron-XML-boom, in het midden de mapping met voorwaarden en rechts het resultaat met de weergaven Velden en XML; er is nog geen voorbeelddocument gekozen"><figcaption><p>De transformatie-builder: bron-XML, mapping met voorwaarden en resultaat.</p></figcaption></figure>

### Extractiepaden

De extractiepaden-builder toont de DocBits-XML links, de velden in het midden en het pad dat elk veld gebruikt rechts. Selecteer een veld en stel het pad in; bestaande invoer, ook oudere platte invoer, blijft werken.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-nl.png" alt="De extractiepaden-builder met de DocBits-XML-boom links, de veldenlijst in het midden en het XPath van elk veld rechts"><figcaption><p>De extractiepaden-builder: DocBits-XML, velden en hun paden.</p></figcaption></figure>

### Voorbeeld

De voorbeeld-builder rangschikt de PDF met sleepblokken en toont het resultaat ernaast. Paginagrootte, marges, lettergrootte, kleuren en blokafstand worden voor het hele document ingesteld en gelden voor elk blok.

### Stroom

**Stroom** toont de hele pijplijn voor het gekozen voorbeelddocument: wat de transformatie heeft opgeleverd, welke waarden de extractiepaden vonden en hoe het voorbeeld ze weergeeft. Gebruik dit om een wijziging van begin tot eind te controleren zonder de pagina te verlaten.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-nl.png" alt="Tabblad Stroom van de EDI-transformatie met de pijplijn Bron-XML, Transformatie, DocBits-XML, Extractiepaden met Velden en tabellen en Voorbeeld met Voorbeelddocument; het detailgebied vraagt eerst een voorbeelddocument te kiezen"><figcaption><p>Het tabblad Stroom toont de hele pijplijn. Kies een voorbeelddocument om de gegevens in elke fase te zien.</p></figcaption></figure>

## Effectieve regels en activering

Uw organisatie kan een eigen versie van een regel hebben, die dan voor dat formaat voorrang heeft op de standaard. Een nieuwe of gewijzigde versie is een **concept** totdat u die activeert via de versie-dropdown in de kop; alleen de actieve versie wordt uitgevoerd. Om terug te gaan naar een eerdere aangepaste versie, activeert u die opnieuw. Om terug te gaan naar de standaardregel, gebruikt u **Terugzetten naar standaardinstellingen**, wat ook uw aangepaste versies verwijdert.

Als een elektronische creditnota als Invoice verschijnt, volgt u de [probleemoplossingsgids voor classificatie](credit-note-recognized-as-invoice.md). Die behandelt de standaard of organisatiespecifieke bron, typecodes, extractiepaden en veilige activering.

## Landengidsen

Per land noemen de landengidsen de exacte formaatlabels, de XML-syntaxis, de versies en de beschikbare regelcomponenten: [eDocs-formaten, versies en landengidsen](supported-electronic-documents/README.md). Voorbeeldbestanden en exportschermafbeeldingen staan in [E-Invoice-voorbeelden](e-invoice-examples/README.md).

## Gerelateerde pagina's

* [EDI-instellingen](edi/README.md)
* [EDI-transformatiebestandsgids](edi/edi-transformation-file-guide.md)
* [Ondersteunde elektronische documenten](supported-electronic-documents/README.md)

De schermafbeeldingen op deze pagina tonen de interface in het Nederlands.

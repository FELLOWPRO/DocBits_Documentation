# EDI-instellingen

Electronic Data Interchange (EDI) is de geautomatiseerde uitwisseling van zakelijke documenten zoals bestellingen, orderbevestigingen, verzendberichten en facturen tussen bedrijven. In DocBits bepalen de EDI-instellingen hoe een inkomend EDI-bericht (bijvoorbeeld een X12 810-factuur of 850-inkooporder) wordt gelezen, naar XML wordt omgezet en aan DocBits-velden wordt gekoppeld, zodat het net als elk ander document wordt verwerkt.

## Waar vindt u het

**Instellingen → Documentverwerking → Documenttypen**, open daarna **E-Doc** bij het documenttype dat u wilt configureren (bijvoorbeeld Factuur of Inkooporder) en klap het formaat **EDI** uit. Beheerders onderhouden deze bestanden normaal gesproken. Wijzig deze bestanden alleen als u formaten voor elektronische documenten voor uw organisatie onderhoudt.

## De vier configuratiebestanden

Een EDI-sjabloon bestaat uit maximaal vier bestanden per documenttype. DocBits past ze in deze volgorde toe:

| Stap | Bestand | Type | Wat het doet | Gids |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Groepeert herhalende EDI-segmenten (bijvoorbeeld `N1` tot `N4`), zodat samenhangende segmenten als één eenheid worden gelezen. | [Gids Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformation | XSLT | Zet het geparseerde EDI-bericht om naar de gestructureerde XML die DocBits gebruikt. | [Gids Transformation](edi-transformation-file-guide.md) |
| 3 | Extraction Paths | JSON | Koppelt XPath-expressies in die XML aan DocBits-velden en tabelkolommen. | [Gids Extraction Paths](edi-extraction-paths-file-guide.md) |
| 4 | Preview | XSLT | Bepaalt de leesbare weergave van het gestructureerde document. | [Gids Preview](edi-preview-file-guide.md) |

Voor referentietabellen op veldniveau per berichttype, zie de [EDI-mappings](edi-mappings/README.md). Korte walkthroughs staan op de pagina [EDI-video's](edi-videos.md). Houd er rekening mee dat een [creditnota als factuur kan worden herkend](../credit-note-recognized-as-invoice.md) als de typecode niet correct is gemapt.

## Hoe versies werken

Elk bestand heeft in de kop van zijn detailpagina een versie-dropdown met de status van elke versie (**Active**, **Approved** of **Draft**). De actieve versie kan niet rechtstreeks worden bewerkt: kies **Bewerken** om een concept te maken, wijzig en test het concept en activeer het daarna met het vinkje in de dropdown. Het activeren van een versie vervangt de eerder actieve versie voor nieuwe documenten; test dus vóór het activeren.

## Aanbevelingen

* Test elk concept met **Alle stappen uitvoeren** en een representatief EDI-document dat u onder **Voorbeelddocument** kiest voordat u het activeert.
* Houd waar mogelijk één wijziging per concept aan, zodat u kunt zien welke wijziging een verschil veroorzaakte.
* Eerdere versies blijven ter referentie in de versie-dropdown staan. Een bestand dat naar de standaard is teruggezet of is verwijderd, verliest al zijn aangepaste versies.
* Leg vast waarom een wijziging is doorgevoerd, bijvoorbeeld in uw eigen wijzigingslogboek.

Als iets niet werkt zoals verwacht, zie [Probleemoplossing](troubleshooting-5.md).

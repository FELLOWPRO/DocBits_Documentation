---
description: "Zoek de geconfigureerde eDocs-familie, syntaxis, versie en het profiel op voordat u de documentverwerking test."
---

# eDocs-formaten, versies en landengidsen

Elektronische facturen komen in veel formaten binnen. Deze pagina en de landengidsen helpen u vast te stellen of DocBits een configuratie heeft voor het formaat dat u ontvangt, welke versies beschikbaar zijn en waar u ze in de instellingen vindt. Begin met het brondocument en de bijbehorende landengids. Alleen een landnaam identificeert geen bestandsformaat.

{% hint style="info" %}
De gidsen beschrijven de beschikbare regels en configuratiecomponenten; ze vormen geen certificering van elk bestand, elke wettelijke vereiste of een productie-uitrol. Uw organisatie kan de standaardinstellingen overschrijven.
{% endhint %}

## De ondersteuningsmatrix correct lezen

Een formaat heeft vier onafhankelijke eigenschappen. Voorbeelden:

* **Familie:** het elektronische documentformaat, bijvoorbeeld XRechnung, Factur-X, KSeF of CFDI.
* **Syntaxis:** de werkelijke gegevensinhoud, bijvoorbeeld CII-XML, UBL-XML of een PDF met ingesloten XML. Een PDF-scan, JSON-export of QR-afbeelding is geen gelijkwaardige XML-inhoud.
* **Versie:** de gedeclareerde publicatie- of schemaversie, bijvoorbeeld 3.0.2 voor XRechnung. Een algemeen familielabel bevestigt niet dat elke versie wordt ondersteund.
* **Profiel:** een deelverzameling van bedrijfsregels of gegevens, bijvoorbeeld BASIC, EN16931, EXTENDED of selfbilling. Een profiel is geen publicatieversie.

Elk formaat in de landengidsen wordt getoond met zijn **componenten**. Elke component is een aparte configuratiestap:

| Component | Wat het doet |
| --- | --- |
| Recognition | DocBits herkent het bestand als dit formaat en dit bedrijfsdocument. |
| Transformation | Zet de bron-XML om naar een gestructureerde XML-boom. |
| Preview | Bepaalt de leesbare weergave van het document. |
| Extraction Paths | Vult DocBits-velden en tabelkolommen uit de getransformeerde XML. |

Een geconfigureerd profiel heeft niet noodzakelijk een eigen herkenningsregel. Het documenttype in een landengids is het type waaronder de configuratie wordt opgezocht; een Transformation kan een creditnota nog steeds via een Invoice-mapping classificeren, dus test een creditnota en controleer het opgeslagen type. Het weergeven van een bestand of het extraheren van gegevens bevestigt op zichzelf niet alle wettelijke regels, handtekeningen, fiscale goedkeuring of aflevering via een netwerk.

## Belangrijke opmerkingen

* Catalogusvermeldingen beschrijven beschikbare configuratie. Controleer de effectieve regels in uw organisatie en test representatieve bronbestanden voordat u op een formaat vertrouwt.
* Bestandsverwerking, wettelijke validatie en netwerkverzending vereisen afzonderlijke controles.
* **Chorus Pro** is een verzendplatform. Het verwerken van Factur-X- of Peppol-XML bewijst geen connectiviteit met Chorus Pro of fiscale goedkeuring. Bevestig de vereiste connector, omgeving en verzendprocedure afzonderlijk.
* Bewaar bij een aanvullende eis een origineel voorbeeld en bepaal het formaat, de syntaxis, versie, het profiel en het type bedrijfsdocument. Vergelijk dat met de landengids en test daarna de vereiste extractie en export in uw organisatie.
* Versieverwijzingen: [ZUGFeRD 2.5](zugferd-2-5.md), [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md).

## Landengidsen

De tabel verwijst naar de gids van elk land of elke regio en naar één internationale gids. Elke gids vermeldt de exacte formaatlabels zoals ze in DocBits verschijnen, de documenttypen en de beschikbare componenten.

| Land / regio | Families en versieomvang |
| --- | --- |
| [Oostenrijk](austria.md) | ebInterface 4.3, 5.0, 6.0 en 6.1 hebben afzonderlijke vermeldingen. |
| [Denemarken](denmark.md) | OIOUBL 2.1 is de vermelde Deense variant. |
| [Finland](finland.md) | Finvoice 1.3, 2.0, 2.01 en 3.0 hebben afzonderlijke vermeldingen. TEAPPSXML is een andere familie. |
| [Frankrijk](france.md) | Factur-X heeft algemene en versiespecifieke vermeldingen, waaronder 1.0.05, 1.08 en 1.09. VRBL FR CIUS 1.0 staat hier los van. |
| [Duitsland](germany.md) | XRechnung heeft dertien versielabels van 1.0 tot 3.0.2, elk in CII en UBL. ZUGFeRD omvat oudere profielen en 2.5-vermeldingen voor CII en UBL. |
| [Italië](italy.md) | FatturaPA is de geconfigureerde Italiaanse familie. |
| [Nederland](netherlands.md) | SI-UBL 2.0 heeft een eigen vermelding. |
| [Noorwegen](norway.md) | EHF Invoice 3.0 staat vermeld naast EHF Order, Order Response en Despatch Advice. |
| [Polen](poland.md) | KSeF heeft algemene, FA2- en FA3-vermeldingen. |
| [Slovenië](slovenia.md) | e-SLOG 1.6 en 2.0 hebben afzonderlijke vermeldingen. |
| [Spanje](spain.md) | Facturae heeft algemene vermeldingen en vermeldingen voor 3.2, 3.2.1 en 3.2.2. |
| [Zweden](sweden.md) | Svefaktura 1.0 is de vermelde Zweedse variant. |
| [Australië](australia.md) | PINT A-NZ heeft regelvermeldingen voor facturen en creditnota’s die met Nieuw-Zeeland worden gedeeld. |
| [Nieuw-Zeeland](new-zealand.md) | PINT A-NZ heeft regelvermeldingen voor facturen en creditnota’s die met Australië worden gedeeld. |
| [India](india.md) | India GST E-Invoice en GST CreditNote hebben afzonderlijke vermeldingen. |
| [Indonesië](indonesia.md) | Indonesia E-Faktur is de geconfigureerde familie. |
| [China](china.md) | De catalogus bevat Fapiao, E-Fapiao, General VAT Invoice en Special VAT Invoice. |
| [Japan](japan.md) | JP PINT en JP PINT Self-Billing zijn afzonderlijke vermeldingen. |
| [Zuid-Korea](korea.md) | Korea E-Tax Invoice en Korea NTS zijn geconfigureerde families. |
| [Maleisië](malaysia.md) | MyInvois heeft regelvermeldingen voor facturen en creditnota’s. |
| [Filipijnen](philippines.md) | Philippines EIS is de geconfigureerde familie. |
| [Singapore](singapore.md) | InvoiceNow heeft vermeldingen voor facturen en creditnota’s; InvoiceNow SG is een ander geconfigureerd label. |
| [Taiwan](taiwan.md) | Taiwan eGUI is de geconfigureerde familie. |
| [Thailand](thailand.md) | Thailand E-Tax Invoice is de geconfigureerde familie. |
| [Vietnam](vietnam.md) | Vietnam E-Invoice is de geconfigureerde familie. |
| [Argentinië](argentina.md) | Argentina AFIP en Factura Electronica zijn geconfigureerde labels. |
| [Brazilië](brazil.md) | Brazilië heeft NF-e-, NFC-e-, CT-e-, NFS-e- en SPED NFS-e-vermeldingen. NFS-e omvat de versies 1.00 en 2.00 tot 2.04; SPED omvat 1.00.02 en 1.01. |
| [Chili](chile.md) | Chile DTE heeft vermeldingen voor facturen, creditnota’s en verzenddocumenten. |
| [Colombia](colombia.md) | Colombia Factura Electronica en Documento Soporte hebben afzonderlijke vermeldingen. |
| Costa Rica | Er is momenteel geen Costa Rica-specifieke formaatvermelding geconfigureerd. De huidige ingebouwde verwerking is niet bevestigd: vraag support de uitgerolde mapping te verifiëren en test een representatief bronbestand vóór de uitrol. |
| [Ecuador](ecuador.md) | Ecuador SRI heeft algemene vermeldingen en vermeldingen voor 1.0.0, 1.1.0, 2.0.0 en 2.1.0. Withholding (bronbelasting) is een afzonderlijk documenttype. |
| [Mexico](mexico.md) | Mexico CFDI 3.3 en 4.0 hebben afzonderlijke vermeldingen. |
| [Paraguay](paraguay.md) | Paraguay DTE, SIFEN en SIFEN 150 zijn geconfigureerde labels. |
| [Peru](peru.md) | Peru CPE heeft algemene vermeldingen en vermeldingen voor UBL 2.0 en UBL 2.1. Factura Electronica is een ander label. |
| [Uruguay](uruguay.md) | Uruguay CFE heeft algemene vermeldingen en vermeldingen voor 24 en 25. E-Factura en E-Nota Credito staan ook vermeld. |
| [Kazachstan](kazakhstan.md) | Kazakhstan ESF is de geconfigureerde familie. |
| [Saoedi-Arabië](saudi-arabia.md) | ZATCA Fatoorah, Reporting, Simplified en Tax Invoice hebben afzonderlijke vermeldingen. |
| [Turkije](turkey.md) | Turkey E-Fatura en E-Arsiv zijn afzonderlijke geconfigureerde families. |
| [Verenigde Arabische Emiraten](united-arab-emirates.md) | UAE VAT Invoice is het geconfigureerde label. |
| [Internationaal](international.md) | Internationale vermeldingen omvatten Peppol BIS 3.0, UBL 2.1, zuivere CII, EDI, INVOIC02, cXML, OCI, BOD en SPS Commerce RSX 7.7.4. |

## Factur-X / ZUGFeRD: verzin geen publicatieversie

Een geharmoniseerde CII Guideline ID kan een familie en profiel identificeren, terwijl meerdere versies dezelfde 1p0-markering gebruiken. Factur-X XMP Version 1.0 is een schemamarkering, geen publicatie zoals 1.08 of 1.09. ZUGFeRD XMP kan zijn versie declareren. Behoud het algemene familieresultaat wanneer gezaghebbende metadata ontbreekt en verifieer het oorspronkelijke bestand bij de afzender.

MINIMUM en BASIC WL kunnen regelgegevens weglaten die verderop in de verwerking nodig zijn. BASIC, EN16931/COMFORT en EXTENDED bieden een verschillende gegevensdekking. Een uitgebreider profiel kan velden bevatten die uw extractietoewijzing niet gebruikt. Controleer vereiste velden met echte voorbeelden.

## De componentenmatrix in de landengidsen lezen

Elke landengids noemt de exacte formaatlabels, het documenttype waarop ze van toepassing zijn en welke configuratiecomponenten bestaan:

* **C** = classificatie (herkent het bestand als dit formaat), **T** = Transformation, **P** = Preview, **E** = Extraction Paths.
* Een streepje betekent dat de controle voor dit exacte formaat en documenttype geen eigen component heeft gemeld. Het sluit een gedeelde of terugvalmapping niet uit. Verifieer de effectieve mapping met een representatief bestand voordat u erop vertrouwt.
* Het documenttype is de zoeksleutel voor de regel (bijvoorbeeld `INVOICE` of `CREDIT_NOTE`). Het garandeert niet het uiteindelijk opgeslagen factuurtype: een transformatie kan een creditnota via een `INVOICE`-mapping classificeren.

## Een formaat in uw organisatie controleren

1. Bewaar de oorspronkelijke XML of de PDF met ingesloten XML. Lees de naamruimte, het schema of de aanpassingsidentificatie en de gedeclareerde versie of het profiel.
2. Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het betreffende bedrijfsdocument (bijvoorbeeld **Invoice**) en open **E-Doc**. Zoek het exacte elektronische documentformaat dat in de gids staat.
3. Controleer de effectief gebruikte bron, Default of Custom, en de actieve configuratieversie. Bekijk Transformation, Preview en Extraction Paths. Het opslaan van een concept activeert het niet.
4. Test representatieve bronbestanden voor elke syntaxis, versie en elk bedrijfsdocument dat u nodig hebt. Controleer de belangrijkste velden, bedragen, belastingen, de classificatie als factuur of creditnota en de ERP-export.
5. Bevestig het validatiebeleid en het transport afzonderlijk. Behoud aangepaste mappings en controleer goedkeuringen en de exportgeschiedenis voordat u bestaande documenten opnieuw start.

Voor creditnota's die als factuur verschijnen en voor het veilig activeren van een wijziging, zie [Acceptatiecontroles](../credit-note-recognized-as-invoice.md).

Om formaten met een AI-assistent te beoordelen of te wijzigen, zie [DocBits configureren met Claude of Codex](../../../../../../advanced-functions-and-tools/docbits-mcp/configuration-with-claude-or-codex.md). Dat behandelt de verbinding, kopieerbare prompts, voorbeelden, wijzigingen met versiebeheer, controles en terugdraaien.

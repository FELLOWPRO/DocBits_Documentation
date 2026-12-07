# Peppol BIS Billing 3.0

Peppol BIS Billing 3.0 is het Europese e-factuurformaat dat op het Peppol-netwerk wordt gebruikt. Het is een UBL-XML-factuur die de Europese norm EN 16931 volgt. DocBits leest zo'n factuur rechtstreeks uit de XML, extraheert de factuurgegevens naar de DocBits-velden en genereert een leesbare PDF-preview, zodat er niets hoeft te worden ingetypt of uit een scan herkend.

Gebruik deze pagina om te zien welke Peppol-elementen DocBits leest en waar u ze kunt aanpassen.

{% hint style="info" %}
DocBits verwerkt het **bestand** van de Peppol-factuur. Voor het ontvangen van bestanden uit het Peppol-netwerk is een access point of een andere manier nodig om de XML aan DocBits te leveren (bijvoorbeeld via e-mail of upload); dit is een aparte integratie. Zie de [internationale gids](../supported-electronic-documents/international.md).
{% endhint %}

## Waar vindt u het

**Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc**, open daarna het formaat **PEPPOL BIS 3.0** (vermeld onder International). Het formaat heeft de drie stappen **Transformation**, **Extraction Paths** en **Preview**; zie [Elektronische documenten en EDI-configuratie](../README.md) voor hoe ze samenwerken.

* De Transformation van dit formaat en de XML-mapping ervan staan beschreven in [Transformatiebestand en mapping](transformation-file-and-mapping.md), inclusief een download van het standaard Transformation-bestand.
* Om een stap te wijzigen maakt u een concept met het potloodpictogram, test u het met een representatief document en activeert u het met het vinkje.

## Wat DocBits leest

De standaardconfiguratie dekt deze onderdelen van de Peppol-factuur:

| Onderdeel | UBL-element | Inhoud |
| --- | --- | --- |
| Leverancier | `cac:AccountingSupplierParty` | Elektronisch adres (`cbc:EndpointID`), naam, wettelijk registratienummer (`cbc:CompanyID`), straat, plaats en postcode |
| Koper | `cac:AccountingCustomerParty` | Elektronisch adres, naam, wettelijk registratienummer, straat, plaats en postcode |
| Factuurgegevens | `cbc:ID`, `cbc:IssueDate`, `cbc:DueDate`, `cbc:InvoiceTypeCode` | Factuurnummer, factuurdatum, vervaldatum en factuurtype |
| Factuurregels | `cac:InvoiceLine` | Regelnummer, gefactureerde hoeveelheid, regelbedrag, omschrijving, artikelnaam, artikelnummer van de leverancier, prijs per eenheid en basishoeveelheid |
| Betalingsinstructies | `cac:PaymentMeans` | Code voor de betaalmethode (`cbc:PaymentMeansCode`) en betalingskenmerk (`cbc:PaymentID`) |
| Belasting | `cac:TaxTotal` | Totaal belastingbedrag en de details per belastingsubtotaal (`cac:TaxSubtotal`) |

De Transformation koppelt elk van deze elementen aan een gestructureerde XML-boom, die de Extraction Paths vervolgens aan DocBits-velden en tabelkolommen toewijzen. De volledige elementenlijst staat in [Transformatiebestand en mapping](transformation-file-and-mapping.md).

## Preview

DocBits genereert uit de geïmporteerde velden een PDF met een standaardlay-out, zodat gebruikers een leesbaar document ter referentie hebben. De lay-out wordt bepaald in de stap **Preview** van het formaat en kan daar worden aangepast.

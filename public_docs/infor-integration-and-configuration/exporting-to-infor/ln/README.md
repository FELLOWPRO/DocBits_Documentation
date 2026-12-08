# Integratie met Infor LN

DocBits kan leveranciers en bestellingen uit LN importeren en facturen naar LN exporteren. Leveranciers terugschrijven vanuit het portaal is een aparte integratie.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-nl.png" alt="Schema van stamgegevens naar DocBits, facturen naar LN of CSD en de aparte interface voor het leveranciersportaal."><figcaption><p>Algemeen schema. Controleer de afgesproken interface en het resultaat in de gekozen omgeving.</p></figcaption></figure>

## Gegevensstromen en voorwaarden

Importeer bestaande gegevens met de [LN-importhandleiding](../../importing-customer-master-data/ln/suppliers-and-purchase-orders/README.md), inclusief ontvangsten als het proces die vereist. Bevestig omgeving, financieel/logistiek bedrijf, DocBits-organisatie/suborganisatie en leveranciersnummers. Controleer valuta, belastingen, rekeningen, dimensies en bestel-, regel- en ontvangstverwijzingen.

## Facturen instellen

1. Open **Instellingen → Documentverwerking → Export** voor het juiste documenttype en de suborganisatie.
2. Kies voor de LN-API **Infor IDM + LN**, met ION-inloggegevens, IDM-mapping en LN-mapping. De bewerking is `ExternalInvoiceRegistration`; zie het [mappingvoorbeeld](example-export-ln/README.md).
3. Gebruik voor BOD **Infor ION** of **Infor IDM + ION BOD**, met de goedgekeurde BOD-mapping en ontvangende LN-stroom. Zie [LN-configuratie](ln-configuration.md).
4. Controleer en sla op. Test een factuur buiten productie en controleer DocBits, ION/IDM waar gebruikt en LN.

Een LN-API-mapping is geen BOD-mapping. De [checklist](../integration-checklist.md) behandelt velden, acceptatie en diagnose. Zie bij HTTP 500 de [LN-foutenhandleiding](../../../overview-and-basics/faq/infor-ln-ln-integration/export-error-error-exporting-document-to-ln.-status-code-500/README.md).

## Leveranciersportaal

Een factuur exporteren maakt geen leverancier aan. Het M3-sjabloon roept programma’s zoals `CRS620MI` aan; een andere URL maakt daarvan geen LN-interface. Zie [Leveranciersportaal en Infor LN](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-ln.md).

[Exportmappings voor Infor LN en CSD](../export-mapping-for-ln-and-csd.md)

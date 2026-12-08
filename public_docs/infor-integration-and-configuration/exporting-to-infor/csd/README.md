# Integratie met Infor CSD

Infor CSD betekent **Infor CloudSuite Distribution**, in de documentatie ook **Distribution SX.e** genoemd. Deze handleiding geldt voor een factuurintegratie via ION/BOD.

<figure><img src="../../../.gitbook/assets/ln-csd-integration-overview-nl.png" alt="Schema van stamgegevens naar DocBits, facturen naar LN of CSD en de aparte interface voor het leveranciersportaal."><figcaption><p>Algemeen schema. Controleer de afgesproken interface en het resultaat in de gekozen omgeving.</p></figcaption></figure>

## Reikwijdte en voorwaarden

CSD levert afgesproken vendors, bestellingen en ontvangsten aan DocBits. DocBits verstuurt gevalideerde facturen via de goedgekeurde ION-transformatie. De [BOD-importhandleiding voor leveranciers](../../importing-customer-master-data/importing-via-the-api/supplier-bod.md) beschrijft de DocBits-ontvanger; bevestig het door CSD gepubliceerde document en de mapping.

De hier beschreven exporttypen hebben geen aparte CSD-keuze. Kies geen M3 of LN omdat CSD ook een Infor-ERP is. Bevestig bedrijf, organisatie/suborganisatie, bestaande vendors, mappings, ontvanger, IDM-gebruik en foutafhandeling.

## Instellen en controleren

1. Bereid het [ION-endpoint](../creating-an-ion-api-endpoint.md), de [inloggegevens](../creating-an-ion-api-file.md) en de [BOD-mapping](../creating-a-bod-mapping-file.md) voor.
2. Configureer de stroom van DocBits via de afgesproken transformatie naar CSD. `CaptureDocument` wordt niet automatisch een CSD-factuur.
3. Kies onder **Instellingen → Documentverwerking → Export** **Infor ION** of **Infor IDM + ION BOD** als IDM is inbegrepen. Voeg de juiste inloggegevens en mappings toe.
4. Controleer het doel voordat u opslaat en activeert. Test een factuur buiten productie en controleer het record in **Vendor Invoice Center Entry**, plus DocBits, ION en eventueel IDM.

## Facturen zonder bestelling

CSD heeft **Allow Invoices Without Purchase Orders** onder **Vendor Setup → eCommerce → Process Invoice Settings**. Als dit uitstaat, kan een factuur zonder bestelling worden geweigerd zonder een Vendor Invoice Center Entry-record aan te maken. Een instelling op een ship-from-record heeft voorrang als zo’n record bestaat. Bevestig het proces met de CSD-beheerder; zie de [Infor-veldbeschrijvingen](https://docs.infor.com/csdis/latest/en-us/useradminlib_csd_cloud/sxepgov/tfq1503926051241.html).

Controleer ook factuurtype, rekeningen en dimensies. Volg de [checklist](../integration-checklist.md) en controleer het ERP-resultaat voordat u opnieuw verzendt.

## Leveranciersportaal

Factuurintegratie levert op zichzelf geen aanmaak of wijziging van vendors vanuit het portaal. Zie [Leveranciersportaal en Infor CSD](../../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-csd.md).

[Exportmappings voor Infor LN en CSD](../export-mapping-for-ln-and-csd.md)

# EDI-mappings

De EDI-mappingpagina's zijn referentietabellen. Elke rij noemt een DocBits-veld, het EDI-element (segment en positie, bijvoorbeeld `BIG02`) dat gewoonlijk de waarde levert, en een korte beschrijving. Rijen die zijn gemarkeerd met "not mapped yet" hebben in de referentie geen bronelement. Gebruik de tabellen wanneer u de transformatie en de extraction paths voor een EDI-documenttype voorbereidt of beoordeelt; zie [EDI-instellingen](../README.md) voor hoe EDI wordt geconfigureerd.

Zo vindt u de mappinghiërarchie in de huidige applicatie:

1. Open **Instellingen → Documentverwerking → Documenttypen** en zoek het documenttype dat u voor het elektronische document gebruikt, zoals **Factuur**.
2. Selecteer **E-Doc** op de kaart van dat documenttype. De volgende weergave groepeert de beschikbare mappingonderdelen per formaat van elektronische documenten.
3. Zoek **EDI** in de formatenlijst en klap de groep uit. De afgebeelde hiërarchie bevat **Structure Descriptor**, **Transformation**, **Preview** en **Extraction Paths**. De kolommen tonen per onderdeel de naam, status, type, versie en datum van de laatste wijziging.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Kaart van het documenttype Invoice (Engelstalige interface) met de koppeling E-Doc in de voettekst"><figcaption>Selecteer E-Doc op de kaart van het betreffende documenttype. Dit voorbeeld gebruikt Invoice (Engelstalige interface).</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Uitgeklapte EDI-mappinggroep met Structure Descriptor, Transformation, Preview en Extraction Paths, met de typen JSON en XSLT"><figcaption>De uitgeklapte EDI-groep (Engelstalige interface). De kolom Status toont of een bestand de standaardversie of een aangepaste versie voor uw organisatie is.</figcaption></figure>

Open de pagina voor het berichttype waarmee u werkt:

* [EDI 810 (factuur) mapping](edi-810-invoice-mapping.md)
* [EDI 850 (inkooporder) mapping](edi-850-purchase-order-mapping.md)
* [EDI 855 (orderbevestiging inkooporder) mapping](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856 (Advance Shipment Notice) mapping](edi-856-advance-shipment-notice-mapping.md)

De tabellen zijn illustratief. Controleer elke mapping aan de hand van de implementatiegids van uw partner en test met een representatief bestand voordat u erop vertrouwt.

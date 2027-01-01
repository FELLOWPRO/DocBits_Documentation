# EDI-mappings

De EDI-mappingpagina's zijn referentietabellen. Elke rij noemt een DocBits-veld, het EDI-element (segment en positie, bijvoorbeeld `BIG02`) dat gewoonlijk de waarde levert, en een korte beschrijving. Rijen die zijn gemarkeerd met "not mapped yet" hebben in de referentie geen bronelement. Gebruik de tabellen wanneer u de transformatie en de extraction paths voor een EDI-documenttype voorbereidt of beoordeelt; zie [EDI-instellingen](../README.md) voor hoe EDI wordt geconfigureerd.

Zo vindt u de mappinghiërarchie in de huidige applicatie:

1. Open **Instellingen → Documenttypen** en zoek het documenttype dat u voor het elektronische document gebruikt, zoals **Factuur**.
2. Selecteer onderaan de kaart **Factuur** de koppeling **E-Doc** om de toewijzingen per indeling te zien.
3. Zoek **EDI** in de formatenlijst en klap de groep uit. De afgebeelde hiërarchie bevat **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** en **EXTRACTION PATHS**. De kolommen tonen per onderdeel de naam, status, type, versie en datum van de laatste wijziging.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-nl.png" alt="Kaart ‘Factuur’ met de koppeling ‘E-Doc’ onderaan" width="800"><figcaption><p>Selecteer ‘E-Doc’ op de kaart van het juiste documenttype voor de EDI-toewijzingen.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-nl.png" alt="EDI-groep met structuurbeschrijving, transformatie, voorbeeld en extractiepaden" width="800"><figcaption><p>De kolom ‘Status’ laat zien of uw organisatie het standaardbestand of een aangepaste versie gebruikt.</p></figcaption></figure>

Open de pagina voor het berichttype waarmee u werkt:

* [EDI 810 (factuur) mapping](edi-810-invoice-mapping.md)
* [EDI 850 (inkooporder) mapping](edi-850-purchase-order-mapping.md)
* [EDI 855 (orderbevestiging inkooporder) mapping](edi-855-purchase-order-acknowledgement-mapping.md)
* [EDI 856 (Advance Shipment Notice) mapping](edi-856-advance-shipment-notice-mapping.md)

De tabellen zijn illustratief. Controleer elke mapping aan de hand van de implementatiegids van uw partner en test met een representatief bestand voordat u erop vertrouwt.

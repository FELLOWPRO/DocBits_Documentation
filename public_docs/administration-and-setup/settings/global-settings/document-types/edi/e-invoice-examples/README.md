# Voorbeelden van e-facturen

[E-facturen controleren met de regels van KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits EDI Configuration Guide: Structure Descriptors, Transformation & Extraction Paths
{% endembed %}

Deze pagina laat zien hoe een e-factuur eruitziet nadat DocBits haar heeft verwerkt en geëxporteerd naar de doelsystemen: het documentbeheersysteem (IDM), Infor ERP / SAP en Infor M3. Bij elk formaat hieronder vindt u een voorbeeldbestand om te downloaden en schermafbeeldingen van het resultaat. De schermafbeeldingen zijn historische voorbeelden uit de externe systemen; taal en lay-out van hun interface kunnen afwijken van uw installatie, en uw eigen velden hangen af van uw exportconfiguratie. Voor de veldmapping van de XRechnung CII-formaten, zie het [XRechnung-overzicht](../xrechnung/README.md).

| Formaat | Syntaxis | Voorbeeldbestand | Exportschermafbeeldingen |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | niet beschikbaar | hieronder op deze pagina |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | hieronder op deze pagina |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | hieronder op deze pagina |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | hieronder op deze pagina |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | hieronder op deze pagina |
| FacturX | CII (PDF met ingesloten XML) | `extended.xml`, `Basic.xml` | hieronder op deze pagina |

## XRechnung 1.2 en 2.0

**XRechnung UBL 1.2** voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Hoe het bestand wordt geëxporteerd (1.2)](xrechnung-1.2.md)

**XRechnung UBL 2.0** voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Hoe het bestand wordt geëxporteerd (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Voor deze versie is geen voorbeeldbestand beschikbaar.

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden, leveranciergegevens en de pdf-voorvertoning van een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden, leveranciergegevens en de pdf-voorvertoning van een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Formulier Ontvangen inkoopfactuur in Infor voor een voorbeeldfactuur met algemene gegevens, data, bedragen en een tabblad met belastingregels"><figcaption><p>Formulier Ontvangen inkoopfactuur in Infor voor een voorbeeldfactuur met algemene gegevens, data, bedragen en een tabblad met belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Leveranciersfactuurlijst APS450 met de geëxporteerde voorbeeldfactuur met een bedrag van 1514,87 EUR"><figcaption><p>Leveranciersfactuurlijst APS450 met de geëxporteerde voorbeeldfactuur met een bedrag van 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Infor IDM-documentweergave van de geëxporteerde factuur met pdf-voorvertoning en het tabblad Attributes met factuurnummer, data en totalen"><figcaption><p>Infor IDM-documentweergave van de geëxporteerde factuur met pdf-voorvertoning en het tabblad Attributes met factuurnummer, data en totalen</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en het tabblad Tax Lines by External Invoice"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en het tabblad Tax Lines by External Invoice</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Rij in de leveranciersfactuurlijst van Infor M3 voor een voorbeeldleverancier met een bedrag van 357,00 EUR"><figcaption><p>Rij in de leveranciersfactuurlijst van Infor M3 voor een voorbeeldleverancier met een bedrag van 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="IDM-document met het tabblad Attributes met factuurnummer, data, inkooporder, netto-, belasting- en totaalbedrag en een voorbeeldleverancier naast de factuurvoorvertoning"><figcaption><p>IDM-document met het tabblad Attributes met factuurnummer, data, inkooporder, netto-, belasting- en totaalbedrag en een voorbeeldleverancier naast de factuurvoorvertoning</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, data, bedragen van 8.980,00 EUR en een belastingregel voor belastingcode 004"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, data, bedragen van 8.980,00 EUR en een belastingregel voor belastingcode 004</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Rij in de leveranciersfactuurlijst van Infor M3 voor een voorbeeldfactuur van een voorbeeldleverancier, bedrag 10686,20 EUR, type 20-Supplier invoice"><figcaption><p>Rij in de leveranciersfactuurlijst van Infor M3 voor een voorbeeldfactuur van een voorbeeldleverancier, bedrag 10686,20 EUR, type 20-Supplier invoice</p></figcaption></figure>

## XRechnung 3.0

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="IDM-documentweergave met de gerenderde factuur-pdf en het tabblad Attributes met factuurnummer, data, bedragen en valuta"><figcaption><p>IDM-documentweergave met de gerenderde factuur-pdf en het tabblad Attributes met factuurnummer, data, bedragen en valuta</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en een belastingregel voor Duitsland"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en een belastingregel voor Duitsland</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Rij in de leveranciersfactuurlijst van Infor M3 met leveranciersfactuurnummer, begunstigde, leveranciersnaam, bedrag in EUR en data"><figcaption><p>Rij in de leveranciersfactuurlijst van Infor M3 met leveranciersfactuurnummer, begunstigde, leveranciersnaam, bedrag in EUR en data</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Infor-documentattributen voor een voorbeeldfactuur met de door DocBits geëxtraheerde waarden"><figcaption><p>Infor-documentattributen voor een voorbeeldfactuur met de door DocBits geëxtraheerde waarden</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en een belastingregel"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en een belastingregel</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Rij in het Infor-raster voor een voorbeeldfactuur met bedrag, leveranciersnaam en correlatie-ID"><figcaption><p>Rij in het Infor-raster voor een voorbeeldfactuur met bedrag, leveranciersnaam en correlatie-ID</p></figcaption></figure>

## FacturX

Voorbeeldbestanden: profiel Extended en Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="FacturX Extended-export naar IDM"><figcaption><p>FacturX Extended-export naar IDM</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="FacturX Extended-export naar Infor ERP / SAP"><figcaption><p>FacturX Extended-export naar Infor ERP / SAP</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="FacturX Extended-export naar Infor M3"><figcaption><p>FacturX Extended-export naar Infor M3</p></figcaption></figure>

### Basic

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="FacturX Basic-export naar IDM"><figcaption><p>FacturX Basic-export naar IDM</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="FacturX Basic-export naar Infor ERP / SAP"><figcaption><p>FacturX Basic-export naar Infor ERP / SAP</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="FacturX Basic-export naar Infor M3"><figcaption><p>FacturX Basic-export naar Infor M3</p></figcaption></figure>

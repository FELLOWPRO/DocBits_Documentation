# Voorbeelden van e-facturen

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits EDI Configuration Guide: Structure Descriptors, Transformation & Extraction Paths
{% endembed %}

Deze pagina laat zien hoe een e-factuur eruitziet nadat DocBits haar heeft verwerkt en geëxporteerd naar de doelsystemen: het documentbeheersysteem (IDM), Infor ERP / SAP en Infor M3. Bij elk formaat hieronder vindt u een voorbeeldbestand om te downloaden en schermafbeeldingen van het resultaat. De schermafbeeldingen zijn historische voorbeelden uit de externe systemen; taal en lay-out van hun interface kunnen afwijken van uw omgeving.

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

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

## XRechnung 2.2

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

## XRechnung 2.3

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

## XRechnung 3.0

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

## XRechnung Cross Industry Invoice

Voorbeeldbestand:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

## FacturX

Voorbeeldbestanden: profiel Extended en Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

### Basic

**Exporteren naar het documentbeheersysteem (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur"><figcaption><p>Infor IDM-documentweergave met het tabblad Attributes met factuurvelden en een voorbeeldfactuur</p></figcaption></figure>

**Geëxporteerd naar Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels"><figcaption><p>Ontvangen inkoopfactuur in Infor ERP / SAP met factuurgegevens, bedragen en belastingregels</p></figcaption></figure>

**Geëxporteerd naar Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur"><figcaption><p>Leveranciersfactuurlijst in Infor M3 met de geëxporteerde voorbeeldfactuur</p></figcaption></figure>

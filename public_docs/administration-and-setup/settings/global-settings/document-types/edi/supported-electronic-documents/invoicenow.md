---
description: Ondersteuning voor INVOICENOW elektronisch document in DocBits
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Controleer de Singaporese profielidentificaties. Een nationaal profiel en algemeen Peppol BIS kunnen dezelfde UBL-syntaxis gebruiken zonder alle bedrijfsregels te delen. Landenoverzicht: [Singapore](singapore.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Singapore |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | UBL 2.1 XML (Peppol) |
| **Standaard** | InvoiceNow (IMDA) |

InvoiceNow is het nationale e-factureringsinitiatief van Singapore, gebouwd op het Peppol-netwerk en geleid door de IMDA (Infocomm Media Development Authority). Het stelt bedrijven in staat gestructureerde elektronische facturen uit te wisselen via Peppol Access Points in het UBL 2.1-formaat.

## InvoiceNow SG

DocBits heeft ook een vermelding **InvoiceNow SG**. Dit is de Singaporese lokalisatie van de Peppol BIS Billing-standaard: ze breidt het basismodel van Peppol uit met Singapore-specifieke bedrijfsregels, GST-verwerking en eisen voor identificatie met het UEN (Unique Entity Number). Beide vermeldingen gebruiken UBL 2.1 XML, dezelfde voorvertoning en dezelfde componenten en worden daarom op deze pagina beschreven. Controleer de Singaporese profielidentificaties in uw bestand om te zien welke van toepassing is.

## Waar u het vindt

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformation, Extraction Paths, Preview). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

| Component | Status |
| --- | --- |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

Dit zijn de stappen die DocBits voor dit formaat biedt. Ze certificeren geen digitale handtekening en geen acceptatie door een belastingautoriteit of netwerk. Test vóór de livegang representatieve bestanden van uw eigen handelspartners.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Voorvertoning van een InvoiceNow-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een InvoiceNow-factuur uit Singapore</p></figcaption></figure>

## Gerelateerd

- [Singapore](singapore.md)
- [Peppol BIS 3.0](peppol-bis-3-0.md)
- [Ondersteunde elektronische documenten](./)

---
description: Ondersteuning voor INVOICENOW elektronisch document in DocBits
---

# 🇸🇬 INVOICENOW

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Singapore](singapore.md). Controleer de Singaporese profielidentificaties. Een nationaal profiel en algemeen Peppol BIS kunnen dezelfde UBL-syntaxis gebruiken zonder alle bedrijfsregels te delen.
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Singapore |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | UBL 2.1 XML (Peppol) |
| **Standaard** | InvoiceNow (IMDA) |

InvoiceNow is het nationale e-factureringsinitiatief van Singapore, gebouwd op het Peppol-netwerk en geleid door de IMDA (Infocomm Media Development Authority). Het stelt bedrijven in staat gestructureerde elektronische facturen uit te wisselen via Peppol Access Points in het UBL 2.1-formaat.

## InvoiceNow SG

DocBits heeft ook een vermelding **InvoiceNow SG**. Dit is de Singaporese lokalisatie van de Peppol BIS Billing-standaard: ze breidt het basismodel van Peppol uit met Singapore-specifieke bedrijfsregels, GST-verwerking en eisen voor identificatie met het UEN (Unique Entity Number). Beide vermeldingen gebruiken UBL 2.1 XML, dezelfde voorvertoning en dezelfde componenten en worden daarom op deze pagina beschreven. Controleer de Singaporese profielidentificatoren.

## Ondersteuningsstatus

| Component | Status |
|-----------|--------|
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Voorvertoning van een InvoiceNow-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een InvoiceNow-factuur uit Singapore</p></figcaption></figure>

## Gerelateerd

* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Ondersteunde elektronische documenten](./)

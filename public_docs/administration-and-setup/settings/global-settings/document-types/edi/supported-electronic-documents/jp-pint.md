---
description: Ondersteuning voor JP PINT elektronisch document in DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Selfbilling is een variant van een bedrijfsproces, geen taalkeuze. Controleer de aanpassingsidentificatie en de geconfigureerde variant. Landenoverzicht: [Japan](japan.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Japan |
| **Documenttypen** | Factuur |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | JP PINT (Peppol International Model for Japan) |

JP PINT is de Japanse implementatie van het Peppol International (PINT) factuurmodel. Het past de wereldwijde Peppol-standaard aan op de Japanse zakelijke vereisten, waaronder ondersteuning voor het Qualified Invoice System (適格請求書) dat is ingevoerd onder de herziene Consumption Tax Act.

## Self-billing

DocBits heeft ook een vermelding **JP PINT Self-Billing** voor de self-billingvariant. Bij self-billing stelt de koper de factuur op namens de leverancier, zoals onder bepaalde voorwaarden in de Japanse belastingwetgeving is toegestaan. Ze volgt dezelfde JP PINT-structuur met omgekeerde partijrollen en wordt in DocBits getoond als zelf opgestelde factuur (Self-Billed Invoice). Self-billing is een bedrijfsprocesvariant en geen taalkeuze: controleer de customization identifier in uw bestand om te zien welke variant van toepassing is.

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

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Voorvertoning van een JP PINT-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Japanse JP PINT-factuur</p></figcaption></figure>

## Gerelateerd

- [Japan](japan.md)
- [Ondersteunde elektronische documenten](./)

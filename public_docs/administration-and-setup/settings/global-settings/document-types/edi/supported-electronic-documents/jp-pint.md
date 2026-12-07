---
description: Ondersteuning voor JP PINT elektronisch document in DocBits
---

# 🇯🇵 JP PINT

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Japan](japan.md). Selfbilling is een variant van een bedrijfsproces, geen taalkeuze. Controleer de aanpassingsidentificatie en de geconfigureerde variant.
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Japan |
| **Documenttypen** | Factuur |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | JP PINT (Peppol International Model for Japan) |

JP PINT is de Japanse implementatie van het Peppol International (PINT) factuurmodel. Het past de wereldwijde Peppol-standaard aan op de Japanse zakelijke vereisten, waaronder ondersteuning voor het Qualified Invoice System (適格請求書) dat is ingevoerd onder de herziene Consumption Tax Act.

## Self-billing

DocBits heeft ook een vermelding **JP PINT Self-Billing** voor de self-billingvariant. Bij self-billing stelt de koper de factuur op namens de leverancier, zoals onder bepaalde voorwaarden in de Japanse belastingwetgeving is toegestaan. Ze volgt dezelfde JP PINT-structuur met omgekeerde partijrollen en wordt in DocBits getoond als zelf opgestelde factuur (Self-Billed Invoice). Self-billing is een bedrijfsprocesvariant en geen taalkeuze: controleer de customization-id en de geconfigureerde variant.

## Ondersteuningsstatus

| Component | Status |
|-----------|--------|
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Voorvertoning van een JP PINT-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Japanse JP PINT-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

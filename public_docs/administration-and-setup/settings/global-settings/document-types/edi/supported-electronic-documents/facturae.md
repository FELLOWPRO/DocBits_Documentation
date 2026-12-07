---
description: Ondersteuning voor FACTURAE elektronisch document in DocBits
---

# 🇪🇸 FACTURAE

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Spanje](spain.md). Controleer de naamruimte en schemaversie. Gegevensextractie uit een ondertekend XML-bestand verifieert op zichzelf niet de handtekening of acceptatie door FACe.
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Spanje |
| **Documenttypen** | Factuur, Creditnota, Correctiefactuur |
| **Formaat** | XML |
| **Standaard** | Facturae |

Facturae is de Spaanse standaard voor elektronische facturering, verplicht voor B2G-transacties via het FACe-portaal (Punto General de Entrada de Facturas Electrónicas). DocBits ondersteunt de versies 3.2, 3.2.1 en 3.2.2 van de standaard.

## Versies

| Versie | Wat het is | Documenttypen |
| --- | --- | --- |
| Facturae 3.2 | Een veelgebruikte versie van de standaard. Ze definieert de XML-structuur voor facturen, inclusief identificatie van verkoper en koper, factuurregels, IVA-belastinggegevens en eisen voor de digitale handtekening. | Factuur, Creditnota, Correctiefactuur |
| Facturae 3.2.1 | Een onderhoudsupdate met correcties in het XML-schema, verbeterde validatieregels en extra belastingcategorieën die de Spaanse belastingwetgeving vereist. | Factuur, Creditnota, Correctiefactuur |
| Facturae 3.2.2 | Bijgewerkte belastingverwerking voor compatibiliteit met SII (Suministro Inmediato de Información) en betere ondersteuning voor correctiefacturen. | Factuur, Creditnota, Correctiefactuur |

Controleer de namespace en de schemaversie van uw bestand om te zien welke versie het gebruikt. De drie versies delen één voorvertoning en dezelfde componenten en worden daarom op deze pagina beschreven.

## Ondersteuningsstatus

| Component | Status |
|-----------|--------|
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Voorvertoning van een Facturae-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Spaanse Facturae-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

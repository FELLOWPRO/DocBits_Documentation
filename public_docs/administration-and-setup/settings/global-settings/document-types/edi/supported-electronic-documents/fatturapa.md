---
description: Ondersteuning voor FATTURAPA elektronisch document in DocBits
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Het familielabel certificeert niet elke FatturaPA-versie of verzending via SDI. Controleer het bronschema en de vereisten van de ontvanger. Landenoverzicht: [Italië](italy.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Italië |
| **Documenttypen** | Factuur, Creditnota, Vereenvoudigde factuur |
| **Formaat** | XML (FatturaPA 1.2.x) |
| **Standaard** | FatturaPA (SDI) |

FatturaPA is de Italiaanse standaard voor elektronische facturering, verplicht gesteld door de Agenzia delle Entrate. Sinds januari 2019 moeten alle facturen tussen Italiaanse bedrijven via het Sistema di Interscambio (SDI) worden verzonden. DocBits verwerkt FatturaPA-XML-documenten en extraheert alle header- en factuurregelvelden.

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

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Voorvertoning van een FatturaPA-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Italiaanse FatturaPA-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)

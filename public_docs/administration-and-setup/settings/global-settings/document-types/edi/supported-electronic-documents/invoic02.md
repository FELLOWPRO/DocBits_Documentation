---
description: Ondersteuning voor INVOIC02 elektronisch document in DocBits
---

# INVOIC02

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Deze pagina behandelt alleen het bericht INVOIC (factuur). Order-, antwoord- en verzendberichten gebruiken andere toewijzingen. DocBits leest het bestand; het biedt geen Peppol-toegangspunt of verbinding met handelspartners. Landenoverzicht: [Internationaal](international.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Internationaal |
| **Documenttypen** | Factuur |
| **Formaat** | EDIFACT |
| **Standaard** | UN/EDIFACT INVOIC D.02B |

INVOIC02 is een UN/EDIFACT-factuurbericht op basis van de directoryversie D.02B. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) is een veelgebruikte EDI-standaard in logistiek, retail en productie. DocBits parseert de EDIFACT-segmentstructuur en extraheert header-, factuurregel- en samenvattingsvelden.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Voorvertoning van een INVOIC02-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een INVOIC02-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)

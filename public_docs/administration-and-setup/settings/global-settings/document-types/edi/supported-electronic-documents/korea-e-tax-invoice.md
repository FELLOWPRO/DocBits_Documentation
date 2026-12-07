---
description: Ondersteuning voor KOREA E-TAX INVOICE elektronische documenten in DocBits
---

# 🇰🇷 KOREA E-TAX INVOICE

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** De labels noemen geen versie. Stem af op de werkelijke XML-structuur en beschouw extractie niet als bewijs van acceptatie door het belastingplatform. Landenoverzicht: [Zuid-Korea](korea.md).
{% endhint %}

| Eigenschap           | Waarde                             |
| -------------------- | ---------------------------------- |
| **Land / Regio**     | Zuid-Korea                         |
| **Documenttypen**    | Belastingfactuur                   |
| **Formaat**          | XML                                |
| **Standaard**        | Koreaanse e-Tax Invoice (NTS HomeTax) |

Korea E-Tax Invoice is de standaard voor elektronische belastingfacturen die wordt beheerd door de National Tax Service (NTS) via het HomeTax-systeem. Bedrijven moeten voor B2B-transacties elektronische belastingfacturen uitgeven en deze naar de NTS verzenden. Het formaat bevat het bedrijfsregistratienummer, de specificatie van de belastingbedragen en het NTS-goedkeuringsnummer.

## Waar u het vindt

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformation, Extraction Paths, Preview). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

| Component | Status |
| --- | --- |
| Voorbeeld     | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

Dit zijn de stappen die DocBits voor dit formaat biedt. Ze certificeren geen digitale handtekening en geen acceptatie door een belastingautoriteit of netwerk. Test vóór de livegang representatieve bestanden van uw eigen handelspartners.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/korea-e-tax-invoice-preview.png" alt="Voorbeeld van een Korea e-Tax Invoice in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Korea e-Tax Invoice</p></figcaption></figure>

## Gerelateerd

- [Korea NTS](korea-nts.md) (bredere NTS-documentfamilie, inclusief kassabonnen)
- [Ondersteunde elektronische documenten](./)

---
description: Ondersteuning voor INDONESIA E-FAKTUR elektronisch document in DocBits
---

# 🇮🇩 INDONESIA E-FAKTUR

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** De vermelding geeft geen versienummer aan. Controleer de werkelijke XML-inhoud; een afgedrukte factuur of QR-afbeelding bevestigt geen XML-ondersteuning. Landenoverzicht: [Indonesië](indonesia.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Indonesië |
| **Documenttypen** | Belastingfactuur (Faktur Pajak) |
| **Formaat** | XML/CSV |
| **Standaard** | e-Faktur (DJP - Direktorat Jenderal Pajak) |

e-Faktur is het Indonesische elektronische belastingfactuursysteem van de belastingdienst (Directorate General of Taxes, DJP). Het is verplicht voor alle PKP-belastingplichtigen (Pengusaha Kena Pajak) en bevat het serienummer NSFP (Nomor Seri Faktur Pajak), NPWP-belastingnummers en PPN-berekeningen (btw).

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

<figure><img src="../../../../../../.gitbook/assets/indonesia-e-faktur-preview.png" alt="Voorvertoning van een Indonesische e-Faktur-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Indonesische e-Faktur-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)

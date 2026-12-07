---
description: Ondersteuning voor EHF INVOICE 3.0 elektronisch document in DocBits
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Kies de toewijzing voor het werkelijke bedrijfsdocument. Een order of verzendbericht is geen factuur. Landenoverzicht: [Noorwegen](norway.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Noorwegen |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | EHF Invoice 3.0 (gebaseerd op Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 is de Noorse e-factureringsstandaard, beheerd door het Agency for Public Management and eGovernment (Difi). Versie 3.0 is afgestemd op Peppol BIS Billing 3.0, waardoor Noorse e-facturen interoperabel zijn binnen het Europese Peppol-netwerk.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Voorvertoning van EHF Invoice 3.0 in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Noorse EHF Invoice 3.0</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Peppol BIS 3.0](peppol-bis-3-0.md)

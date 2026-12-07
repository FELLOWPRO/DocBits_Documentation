---
description: Ondersteuning voor FACTURX elektronisch document in DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** De XML-markering 1p0 en Factur-X XMP Version 1.0 identificeren geen publicatieversie. Behoud het algemene label als de versie onbekend is. Landenoverzicht: [Frankrijk](france.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Frankrijk / Duitsland |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | CII (ingesloten in PDF/A-3) |
| **Standaard** | Factur-X |
| **Gebaseerd op** | EN 16931 |

Factur-X is het Franse hybride e-factuurformaat, gelijkwaardig aan het Duitse ZUGFeRD: een PDF/A-3-bestand met de factuurgegevens ingesloten als CII-XML. Een geharmoniseerde CII Guideline ID kan een familie en profiel identificeren, terwijl meerdere versies dezelfde 1p0-markering gebruiken. Factur-X XMP Version 1.0 is een schemamarkering, geen publicatie zoals 1.08 of 1.09. ZUGFeRD XMP kan zijn versie declareren. Behoud het algemene familieresultaat wanneer gezaghebbende metadata ontbreekt en verifieer het oorspronkelijke bestand bij de afzender.

## Versies

| Versie | Wat het is |
| --- | --- |
| Factur-X (generiek) | Gebruik dit wanneer de release niet uit het bestand blijkt. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Gelijkwaardige releases, gepubliceerd in 2020. De eerste gezamenlijk gepubliceerde versie, die de interoperabiliteit tussen het Franse en het Duitse e-factuurecosysteem tot stand bracht. Profielen: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Gelijkwaardige releases, gepubliceerd in november 2024. Correcties en updates van bedrijfsregels, verbeterde Schematron-validatie en afstemming op de CII D22B-specificatie. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Gelijkwaardige releases. Heeft een eigen pagina met de profiellijst en testaanwijzingen. |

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

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Voorvertoning van een Factur-X-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Franse Factur-X-factuur</p></figcaption></figure>

## Gerelateerd

- [Frankrijk](france.md)
- [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
- [ZUGFeRD-configuratie](../zugferd/)
- [Ondersteunde elektronische documenten](./)

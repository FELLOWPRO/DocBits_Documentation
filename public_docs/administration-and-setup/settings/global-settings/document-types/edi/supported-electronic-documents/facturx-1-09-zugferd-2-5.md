---
description: FACTURX 1.09 - ZUGFERD 2.5 elektronische documentondersteuning in DocBits
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** De XML-markering 1p0 en Factur-X XMP Version 1.0 identificeren geen publicatieversie. Behoud het algemene label als de versie onbekend is. Landenoverzicht: [Frankrijk](france.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Frankrijk / Duitsland |
| **Documenttypen** | Factuur, creditnota (controleer de daadwerkelijke toewijzing) |
| **Formaat** | CII-XML ingesloten in een PDF/A-3 |
| **Standaard** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Gebaseerd op** | EN 16931 |

ZUGFeRD 2.5 en Factur-X 1.09 zijn gelijkwaardige publicaties. Het hybride formaat sluit CII-XML D22B in een PDF/A-3 in; UBL is niet de XML-syntaxis van dit formaat. Raadpleeg de [FeRD-publicatiereferentie](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

De standaard definieert de profielen MINIMUM, BASIC WL, BASIC, EN16931 en EXTENDED. Een profielnaam in de catalogus bewijst geen automatische herkenning of volledige dekking van alle velden. MINIMUM en BASIC WL kunnen regelgegevens weglaten die voor uw integratie nodig zijn.

Er bestaat een latere [publicatie Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/) die afzonderlijk moet worden geïdentificeerd; alleen een familieaanduiding zoals `1p0` is onvoldoende.

## Waar u het vindt

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformation, Extraction Paths, Preview). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

DocBits heeft een configuratie voor `FACTURX 1.09 - ZUGFERD 2.5` voor facturen:

| Component | Configuratie |
| --- | --- |
| Voorbeeldweergave | `PREVIEW` (XSLT) |
| Veldextractie | `EXTRACTION_PATHS` (JSON) |
| Transformatie | `TRANSFORMATION` (XSLT) |

Deze vermeldingen bevestigen beschikbare configuratie, geen geslaagde verwerking van ieder bestand of profiel. Controleer de standaardbron of aangepaste bron en de actieve versie in uw organisatie. Achterwaartse compatibiliteit van de standaard garandeert geen ongewijzigde extractie- of transformatieresultaten. Test representatieve facturen en creditnota’s, de benodigde velden en de ERP-export afzonderlijk; wettelijke validatie en eisen van het overdrachtsnetwerk vereisen eigen acceptatietests.

## Gerelateerd

- [ZUGFeRD 2.5](zugferd-2-5.md)
- [ZUGFeRD-configuratie](../zugferd/configuration.md)
- [ZUGFeRD-veldtoewijzing](../zugferd/)
- [Ondersteunde elektronische documenten](./)

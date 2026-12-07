---
description: Ondersteuning voor SI-UBL 2.0 elektronische documenten in DocBits
---

# 🇳🇱 SI-UBL 2.0

Gebruik deze pagina wanneer Nederlandse leveranciers SI-UBL 2.0-facturen sturen. DocBits leest de UBL-XML en gebruikt die voor het voorbeeld en de factuurvelden.

{% hint style="info" %}
Een UBL-bestand is niet automatisch SI-UBL 2.0. DocBits herkent de Nederlandse standaard aan de customization identifier; controleer die identifier in het bestand en de bijbehorende nationale toewijzing.
{% endhint %}

| Eigenschap           | Waarde                               |
| -------------------- | ------------------------------------ |
| **Land / Regio**     | Nederland                            |
| **Documenttypen**    | Factuur, Creditnota                  |
| **Formaat**          | UBL 2.1 XML                          |
| **Standaard**        | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 is de Nederlandse e-factureringsstandaard op basis van OASIS UBL 2.1. Deze wordt onderhouden door NLCIUS (Netherlands Core Invoice Usage Specification) en sluit aan op EN 16931. SI-UBL wordt veel gebruikt in Nederlandse B2G- en B2B-transacties, met name via het Peppol-netwerk.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `SI-UBL 2.0`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [gids voor Nederland](netherlands.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: de regellijst heeft voor dit formaat geen aparte vermelding voor creditnota’s. Een transformatie kan een creditnota via de factuurtoewijzing classificeren; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Voorbeeld van een SI-UBL 2.0-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Nederlandse SI-UBL 2.0-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Nederland](netherlands.md)

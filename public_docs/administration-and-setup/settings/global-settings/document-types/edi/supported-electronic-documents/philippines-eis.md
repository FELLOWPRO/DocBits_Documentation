---
description: Ondersteuning voor PHILIPPINES EIS elektronische documenten in DocBits
---

# 🇵🇭 PHILIPPINES EIS

Gebruik deze pagina wanneer u documenten ontvangt van het Philippine Electronic Invoicing System (EIS). DocBits leest de XML-gegevensinhoud en gebruikt die voor het voorbeeld en de factuurvelden.

{% hint style="info" %}
De vermelding heeft geen versienummer. Controleer het schema van de gegevensinhoud en het documenttype voordat u op deze algemene EIS-vermelding vertrouwt. Het inlezen van een bestand dient niets in bij de BIR en een met succes ingelezen bestand is geen bewijs dat de BIR het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                  |
| -------------------- | --------------------------------------- |
| **Land / Regio**     | Filipijnen                              |
| **Documenttypen**    | Factuur, Officieel ontvangstbewijs      |
| **Formaat**          | XML                                     |
| **Standaard**        | EIS (Electronic Invoicing System - BIR) |

Philippines EIS is het Electronic Invoicing System van het Bureau of Internal Revenue (BIR). Het beoogt het factureren en het uitgeven van ontvangstbewijzen voor Filipijnse bedrijven te digitaliseren en vereist dat verkoopgegevens elektronisch naar het systeem van de BIR worden verzonden voor toezicht op de naleving van de belastingregels.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `PHILIPPINES EIS`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [gids voor de Filipijnen](philippines.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: de regellijst heeft voor dit formaat geen aparte vermelding voor creditnota’s. Een transformatie kan een creditnota via de factuurtoewijzing classificeren; test daarom een representatieve creditnota voordat u erop vertrouwt.
* Voor deze vermelding is alleen het XML-pad gedocumenteerd. JSON-gegevensinhoud wordt niet als ondersteund beschreven.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Voorbeeld van een Philippines EIS-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Philippines EIS-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor de Filipijnen](philippines.md)

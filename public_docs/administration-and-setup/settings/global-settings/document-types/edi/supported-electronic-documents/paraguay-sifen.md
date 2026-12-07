---
description: PARAGUAY SIFEN ondersteuning voor elektronische documenten in DocBits (DTE, SIFEN en SIFEN 150)
---

# 🇵🇾 PARAGUAY SIFEN

Gebruik deze pagina wanneer Paraguayaanse leveranciers elektronische facturen als XML sturen. DocBits leest de XML en gebruikt die voor het voorbeeld en de factuurvelden. Deze pagina behandelt de vermeldingen DTE, SIFEN en SIFEN 150.

{% hint style="info" %}
De drie vermeldingen zijn niet uitwisselbaar; controleer dus welke bij uw bestand past. Het inlezen van een bestand dient niets in bij SIFEN en een met succes ingelezen bestand is geen bewijs dat SIFEN het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                                        |
| -------------------- | ------------------------------------------------------------- |
| **Land / Regio**     | Paraguay                                                      |
| **Documenttypen**    | Factuur, Creditnota, Debetnota, Bronheffing                   |
| **Formaat**          | XML                                                           |
| **Standaard**        | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `PARAGUAY DTE` | Paraguayaans elektronisch belastingdocument (DTE), gereguleerd door de Subsecretaría de Estado de Tributación (SET). Omvat elektronische facturen en creditnota's met RUC-identificatie en belastingcategorieën. | Factuur, Creditnota |
| `PARAGUAY SIFEN` | SIFEN is het nationale geïntegreerde systeem voor elektronisch factureren, beheerd door SET. Elektronische documenten worden ter validatie bij SIFEN ingediend en krijgen een unieke controlecode (CDC). | Factuur, Creditnota, Debetnota, Inhouding |
| `PARAGUAY SIFEN 150` | Schemaversie 150 van SIFEN, met bijgewerkte validatieregels en veldeisen. | Factuur, Creditnota |

## Hoe DocBits dit verwerkt

Voor facturen heeft elke vermelding classificatie, Transformation, Preview en Extraction Paths. De [gids voor Paraguay](paraguay.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: voor `PARAGUAY DTE` en `PARAGUAY SIFEN` bevat de regellijst alleen een classificatievermelding voor creditnota’s en `PARAGUAY SIFEN 150` heeft er geen. Er is geen eigen Transformation-, Preview- of Extraction-component voor creditnota’s gemeld. Een gedeelde of terugvaltoewijzing kan van toepassing zijn; test dus een representatieve creditnota voordat u erop vertrouwt.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Voorbeeld van een Paraguay SIFEN-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Paraguay SIFEN-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Paraguay](paraguay.md)

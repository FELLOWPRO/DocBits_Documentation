---
description: Ondersteuning voor MYINVOIS elektronische documenten in DocBits
---

# 🇲🇾 MYINVOIS

Gebruik deze pagina wanneer Maleisische leveranciers MyInvois-documenten als UBL 2.1-XML sturen. DocBits leest de XML en vult daaruit de factuurvelden.

{% hint style="info" %}
DocBits leest het XML-pad van dit formaat. Het nationale platform accepteert ook JSON, maar dat betekent niet dat JSON-import in deze DocBits-toewijzing beschikbaar is. Het inlezen van een bestand dient niets in bij de LHDN en een met succes ingelezen bestand is geen bewijs dat de LHDN het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                                          |
| -------------------- | --------------------------------------------------------------- |
| **Land / Regio**     | Maleisië                                                        |
| **Documenttypen**    | Factuur, Creditnota, Debetnota, Zelffacturatie-factuur          |
| **Formaat**          | UBL 2.1 XML                                              |
| **Standaard**        | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)                    |

MyInvois is het e-factureringssysteem van Maleisië, beheerd door de Inland Revenue Board (LHDN). Facturen moeten ter validatie worden ingediend bij het MyInvois-portaal, waar ze een unieke identificatie ontvangen. Het systeem gebruikt UBL 2.1; raadpleeg de aankondigingen van de LHDN voor de actuele invoeringsdata voor de grootte van uw bedrijf.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `MYINVOIS`). Facturen en creditnota’s hebben elk een eigen regelvermelding met classificatie, Transformation, Preview en Extraction Paths. De [gids voor Maleisië](malaysia.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Voorbeeld van een MyInvois-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Maleisische MyInvois-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Maleisië](malaysia.md)

---
description: KSEF ondersteuning voor elektronische documenten in DocBits (algemeen, FA2 en FA3)
---

# 🇵🇱 KSEF

Gebruik deze pagina wanneer Poolse leveranciers facturen als KSeF-XML sturen. DocBits leest de XML en gebruikt die voor het voorbeeld en de factuurvelden. Deze pagina behandelt de algemene KSeF-vermelding en de schemaversies FA(2) en FA(3).

{% hint style="info" %}
FA(2) en FA(3) gebruiken verschillende structuren; controleer dus welk schema uw bestand gebruikt en test de bijbehorende vermelding. Het inlezen van een bestand dient geen factuur in bij KSeF en een met succes ingelezen bestand is geen bewijs dat KSeF het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                       |
| -------------------- | -------------------------------------------- |
| **Land / Regio**     | Polen                                        |
| **Documenttypen**    | Factuur, Creditnota, Correctiefactuur        |
| **Formaat**          | XML                                          |
| **Standaard**        | KSeF (Krajowy System e-Faktur)               |

KSeF is het Poolse nationale e-factuursysteem, beheerd door het Ministerie van Financiën en gebruikt door Poolse btw-plichtige bedrijven.

## Vermeldingen en versies

| Exact formaatlabel | Schema | Documenttypen |
| --- | --- | --- |
| `KSEF` | Generieke vermelding | Factuur, Creditnota, Correctiefactuur |
| `KSEF FA2` | FA(2), de tweede schemaversie. Definieert de XML-structuur voor gestructureerde facturen (faktury): gegevens van verkoper en koper, factuurregels, btw-tarieven en betalingsvoorwaarden. | Factuur, Correctiefactuur |
| `KSEF FA3` | FA(3), de nieuwste schemaversie. Voegt extra documenttypen toe, verbeterde verwerking van correctiefacturen en bijgewerkte validatieregels conform de Poolse btw-regelgeving. | Factuur, Correctiefactuur |

## Hoe DocBits dit verwerkt

Elke vermelding in de tabel heeft een eigen regel met classificatie, Transformation, Preview en Extraction Paths voor facturen. De [gids voor Polen](poland.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Test representatieve correctiefacturen voor het schema dat u ontvangt (FA(2) of FA(3)).

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Voorbeeld van een KSeF FA(3)-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld van een Poolse KSeF FA(3)-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Polen](poland.md)

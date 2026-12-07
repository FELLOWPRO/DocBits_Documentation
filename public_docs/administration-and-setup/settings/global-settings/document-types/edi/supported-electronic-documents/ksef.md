---
description: Ondersteuning voor KSEF elektronische documenten in DocBits
---

# 🇵🇱 KSEF

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Polen](poland.md). FA2 en FA3 gebruiken verschillende structuren. Controleer het bronschema en test de juiste toewijzing; het parseren dient geen factuur in bij KSeF.
{% endhint %}

| Eigenschap           | Waarde                                       |
| -------------------- | -------------------------------------------- |
| **Land / Regio**     | Polen                                        |
| **Documenttypen**    | Factuur, Creditnota, Correctiefactuur        |
| **Formaat**          | XML                                          |
| **Standaard**        | KSeF (Krajowy System e-Faktur)               |

KSeF is het Poolse nationale e-factuursysteem dat wordt beheerd door het Ministerie van Financiën. Het wordt verplicht voor alle Poolse btw-plichtige bedrijven. DocBits ondersteunt de schemaversies KSeF FA2 en FA3 voor de verwerking van facturen.

## Vermeldingen en versies

| Exact formaatlabel | Schema | Documenttypen |
| --- | --- | --- |
| `KSEF` | Generieke vermelding | Factuur, Creditnota, Correctiefactuur |
| `KSEF FA2` | FA(2), de tweede schemaversie. Definieert de XML-structuur voor gestructureerde facturen (faktury): gegevens van verkoper en koper, factuurregels, btw-tarieven en betalingsvoorwaarden. | Factuur, Correctiefactuur |
| `KSEF FA3` | FA(3), de nieuwste schemaversie. Voegt extra documenttypen toe, verbeterde verwerking van correctiefacturen en bijgewerkte validatieregels conform de Poolse btw-regelgeving. | Factuur, Correctiefactuur |

FA(2) en FA(3) gebruiken verschillende structuren. Controleer welk schema uw bestand gebruikt en test de bijbehorende vermelding. Het inlezen van een bestand dient geen factuur in bij KSeF en een met succes ingelezen bestand is geen bewijs dat KSeF het heeft geaccepteerd. Test representatieve correctiefacturen voor het schema dat u ontvangt (FA(2) of FA(3)).

## Ondersteuningsstatus

| Component     | Status         |
| ------------- | -------------- |
| Voorbeeld     | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Voorbeeld van een KSeF-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Poolse KSeF-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

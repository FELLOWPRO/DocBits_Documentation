---
description: Ondersteuning voor MEXICO CFDI 4.0 elektronische documenten in DocBits
---

# 🇲🇽 MEXICO CFDI 4.0

Gebruik deze pagina voor Mexicaanse CFDI-bestanden van versie 4.0, de huidige versie van de standaard. Oudere bestanden gebruiken [CFDI 3.3](mexico-cfdi-3-3.md).

{% hint style="info" %}
Controleer de naamruimte, de versie en het attribuut `TipoDeComprobante` van het bestand om te zien welk documenttype en welke versie u hebt. Een creditnota wordt niet herkend aan een negatief bedrag alleen. Het inlezen van een bestand dient niets in bij de SAT en een met succes ingelezen bestand is geen bewijs dat de SAT het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                             |
| -------------------- | -------------------------------------------------- |
| **Land / Regio**     | Mexico                                             |
| **Documenttypen**    | Factuur, Creditnota, Betalingsbewijs               |
| **Formaat**          | XML                                                |
| **Standaard**        | CFDI 4.0 (Comprobante Fiscal Digital por Internet) |

CFDI 4.0 is de huidige versie van de Mexicaanse standaard voor digitale belastingbewijzen. Vergeleken met [CFDI 3.3](mexico-cfdi-3-3.md) vereist deze versie de naam van de ontvanger en het belastingregime (régimen fiscal), voegt ze het exportveld toe en bevat ze het bijgewerkte digitale zegel en de bijgewerkte SAT-certificaatketen.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `MEXICO CFDI 4.0`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [gids voor Mexico](mexico.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: de regellijst heeft voor dit formaat geen aparte vermelding voor creditnota’s. Een transformatie kan een creditnota via de factuurtoewijzing classificeren; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/mexico-cfdi-4-0-preview.png" alt="Voorbeeld van een Mexico CFDI 4.0-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Mexico CFDI 4.0-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Mexico](mexico.md)

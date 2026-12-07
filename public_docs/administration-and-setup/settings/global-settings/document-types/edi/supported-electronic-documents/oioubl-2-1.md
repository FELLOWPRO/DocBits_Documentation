---
description: Ondersteuning voor OIOUBL 2.1 elektronische documenten in DocBits
---

# 🇩🇰 OIOUBL 2.1

Gebruik deze pagina wanneer Deense leveranciers OIOUBL 2.1-bestanden sturen. DocBits leest de UBL-XML en gebruikt die voor het voorbeeld en de factuurvelden.

{% hint style="info" %}
OIOUBL en [Peppol BIS](peppol-bis-3-0.md) zijn afzonderlijke profielen. UBL-syntaxis alleen geeft niet aan dat een bestand OIOUBL is; controleer daarom de profielidentificatie in het bestand.
{% endhint %}

| Eigenschap           | Waarde                                         |
| -------------------- | ---------------------------------------------- |
| **Land / Regio**     | Denemarken                                     |
| **Documenttypen**    | Factuur, Creditnota, Aanmaning, Rekeningoverzicht |
| **Formaat**          | UBL 2.1 XML                                    |
| **Standaard**        | OIOUBL 2.1                                     |

OIOUBL 2.1 is de huidige versie van de Deense e-factureringsstandaard. Gebaseerd op OASIS UBL 2.1 breidt deze de internationale standaard uit met Deense bedrijfsregels en codelijsten die door de Deense overheid worden vereist.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `OIOUBL 2.1`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [gids voor Denemarken](denmark.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: de regellijst heeft voor dit formaat geen aparte vermelding voor creditnota’s. Een transformatie kan een creditnota via de factuurtoewijzing classificeren; test daarom een representatieve creditnota voordat u erop vertrouwt.
* Aanmaning (Reminder) en Rekeningoverzicht (Statement) zijn documenttypen van de OIOUBL-standaard. De regellijst bevat alleen een vermelding voor facturen; test deze documenttypen dus voordat u erop vertrouwt.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Voorbeeld van een OIOUBL 2.1-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Deense OIOUBL 2.1-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Denemarken](denmark.md)
- [Denemarken OIOUBL](denmark-oioubl.md)

---
description: Ondersteuning voor KOREA NTS elektronische documenten in DocBits
---

# 🇰🇷 KOREA NTS

Gebruik deze pagina wanneer u Koreaanse belastingdocumenten ontvangt in de XML-structuur van de National Tax Service (NTS). DocBits leest de XML als gestructureerde gegevens en gebruikt die voor het voorbeeld en de factuurvelden.

{% hint style="info" %}
DocBits leest het bestand, toont het in het voorbeeld en vult de factuurvelden. Er wordt niets ingediend bij het Koreaanse belastingplatform en een met succes ingelezen bestand is geen bewijs dat het Koreaanse belastingplatform het heeft geaccepteerd. Korea NTS en [Korea E-Tax Invoice](korea-e-tax-invoice.md) zijn afzonderlijke vermeldingen zonder versienummer; vergelijk daarom de XML-structuur van uw bestand met de vermelding.
{% endhint %}

| Eigenschap           | Waarde                          |
| -------------------- | ------------------------------- |
| **Land / Regio**     | Zuid-Korea                      |
| **Documenttypen**    | Belastingfactuur, Kassabon      |
| **Formaat**          | XML                             |
| **Standaard**        | NTS (National Tax Service)      |

Korea NTS verwijst naar het bredere elektronische documentensysteem van de National Tax Service, dat belastingfacturen, kassabonnen en andere belastinggerelateerde documenten omvat. DocBits verwerkt NTS-documenten en extraheert alle standaardvelden, waaronder bedrijfsregistratienummers, leveringswaarden en belastingbedragen.

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `KOREA NTS`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [gids voor Zuid-Korea](korea.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* De vermelding heeft geen versienummer. Stem af op de werkelijke XML-structuur van uw bestand en test representatieve documenten.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Voorbeeld van een Korea NTS-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Korea NTS-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Zuid-Korea](korea.md)
- [Korea E-Tax Invoice](korea-e-tax-invoice.md)

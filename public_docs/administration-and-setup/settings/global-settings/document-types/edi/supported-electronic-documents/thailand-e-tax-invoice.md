---
description: Ondersteuning voor THAILAND E-TAX INVOICE elektronisch document in DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Gebruik deze pagina wanneer Thaise leveranciers e-Tax-facturen versturen. DocBits leest de gestructureerde XML, die ook in een PDF/A-3-bestand kan zijn ingebed, en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
DocBits leest de XML-gegevens. Het verifiëren van de digitale handtekening en de aflevering bij het Revenue Department horen niet bij het lezen van het bestand en vereisen afzonderlijke controles. Bewaar de oorspronkelijke XML of de PDF met de ingesloten XML.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Thailand |
| **Documenttypen** | Belastingfactuur, Ontvangstbewijs |
| **Formaat** | XML (ingebed in PDF/A-3) |
| **Standaard** | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice is de elektronische belastingfactuur- en ontvangstbewijsstandaard die wordt gereguleerd door het Revenue Department. De standaard gebruikt een hybride formaat dat lijkt op ZUGFeRD, waarbij gestructureerde XML-gegevens in een PDF/A-3-document worden ingebed. Het systeem vereist digitaal ondertekenen met een certificaat van een Thaise certificeringsinstantie (CA).

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `THAILAND E-TAX INVOICE`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Thailand-gids](thailand.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: de regellijst bevat voor dit formaat geen aparte creditnotavermelding. Een transformatie kan een creditnota classificeren via de factuurtoewijzing; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Voorvertoning van een Thailand e-Tax Invoice in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Thailand e-Tax Invoice</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Thailand-gids](thailand.md)

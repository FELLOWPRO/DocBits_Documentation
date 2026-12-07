---
description: Ondersteuning voor SVEFAKTURA 1.0 elektronisch document in DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Gebruik deze pagina wanneer Zweedse leveranciers nog Svefaktura 1.0-bestanden versturen. DocBits leest de UBL-XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
Svefaktura 1.0 is een verouderd formaat. Houd het gescheiden van [Peppol BIS Billing 3.0](peppol-bis-3-0.md) en controleer welk profiel de ontvanger verwacht.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Zweden |
| **Documenttypen** | Factuur |
| **Formaat** | UBL XML |
| **Standaard** | Svefaktura 1.0 |

Svefaktura 1.0 is het Zweedse e-factuurformaat op basis van UBL, beheerd door de Zweedse vereniging van lokale overheden en regio's (SFTI). Hoewel de Zweedse e-facturering inmiddels is overgestapt op Peppol BIS, blijft Svefaktura 1.0 in gebruik en wordt het ondersteund voor de verwerking van oudere documenten.

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `SVEFAKTURA 1.0`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Zweedse gids](sweden.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Voorvertoning van een Svefaktura 1.0-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Zweedse Svefaktura 1.0-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Zweedse gids](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)

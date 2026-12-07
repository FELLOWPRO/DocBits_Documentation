---
description: Ondersteuning voor UBL 2.1 elektronisch document in DocBits
---

# UBL 2.1

Gebruik deze pagina voor generieke UBL 2.1-bestanden die niet bij een landspecifieke standaard horen. DocBits leest de UBL-XML en gebruikt die voor de voorvertoning en de documentvelden.

{% hint style="info" %}
UBL 2.1 is een syntaxis, geen nationaal profiel. Bevat uw bestand een nationale of Peppol-profielidentificatie, gebruik dan de bijpassende vermelding, zoals [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) of [SI-UBL 2.0](si-ubl-2-0.md). Het lezen van een bestand verbindt u niet met het Peppol-netwerk; een toegangspunt is een aparte verbinding.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Internationaal |
| **Documenttypen** | Factuur, Creditnota, Order, Verzendbericht |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | OASIS UBL 2.1 (Universal Business Language) |

UBL 2.1 (Universal Business Language) is de open OASIS-standaard voor zakelijke documenten. Het vormt de basis voor veel nationale e-factuurstandaarden, waaronder Peppol BIS, XRechnung (UBL-variant), OIOUBL en SI-UBL. DocBits verwerkt generieke UBL 2.1-facturen die niet overeenkomen met een landspecifieke standaard.

Voor UBL 2.1 bestaan de volgende vermeldingen:

| Exact formaatlabel | Documenttype |
| --- | --- |
| `UBL 2.1` | Factuur |
| `UBL 2.1 CREDITNOTE` | Creditnota |
| `UBL 2.1 ORDER` | Inkooporder |
| `UBL 2.1 ORDER RESPONSE` | Orderbevestiging |
| `UBL 2.1 DESPATCH ADVICE` | Verzendbericht (leveringsbon) |

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `UBL 2.1`). Voor elk UBL-documenttype bestaan aparte vermeldingen (zie de tabel hierboven). De [Internationale gids](international.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Voorvertoning van een UBL 2.1-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een UBL 2.1-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Internationale gids](international.md)

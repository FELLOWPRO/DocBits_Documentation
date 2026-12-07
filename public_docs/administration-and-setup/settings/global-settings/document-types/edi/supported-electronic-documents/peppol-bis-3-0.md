---
description: Ondersteuning voor PEPPOL BIS 3.0 elektronische documenten in DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Gebruik deze pagina wanneer leveranciers facturen als Peppol BIS Billing 3.0 sturen, het gangbare Europese e-factuurprofiel. DocBits leest de UBL-XML en gebruikt die voor het voorbeeld en de factuurvelden.

{% hint style="info" %}
Het inlezen van een Peppol-bestand in DocBits verbindt u niet met het Peppol-netwerk. Bestanden ontvangen via een toegangspunt is een afzonderlijke koppeling. Zie voor Duitsland ook [XRechnung](../xrechnung/). Peppol-facturen, -orders, -orderbevestigingen en -verzendberichten hebben afzonderlijke vermeldingen.
{% endhint %}

| Eigenschap           | Waarde                                            |
| -------------------- | ------------------------------------------------- |
| **Land / Regio**     | Europese Unie / Internationaal       |
| **Documenttypen**    | Factuur, Creditnota                               |
| **Formaat**          | UBL 2.1 XML                                       |
| **Standaard**        | Peppol BIS Billing 3.0                            |

Peppol BIS Billing 3.0 is het Europese e-factureringsprofiel dat in het Peppol-netwerk wordt gebruikt. Het is gebaseerd op OASIS UBL 2.1 en implementeert de Europese norm EN 16931 voor elektronische facturering. Peppol maakt grensoverschrijdende B2B- en B2G-factuuruitwisseling mogelijk via gecertificeerde Access Points.

Er bestaan de volgende Peppol-vermeldingen:

| Exact formaatlabel | Documenttype |
| --- | --- |
| `PEPPOL BIS 3.0` | Factuur |
| `PEPPOL ORDER 3.0` | Inkooporder |
| `PEPPOL ORDER RESPONSE 3.0` | Orderbevestiging |
| `PEPPOL DESPATCH ADVICE 3.0` | Leveringsbon (Despatch Advice) |

## Hoe DocBits dit verwerkt

DocBits heeft een eigen formaatvermelding voor deze standaard (exact label: `PEPPOL BIS 3.0`). Voor facturen zijn classificatie, Transformation, Preview en Extraction Paths beschikbaar. De [internationale gids](international.md) vermeldt de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s: de regellijst heeft voor dit formaat geen aparte vermelding voor creditnota’s. Een transformatie kan een creditnota via de factuurtoewijzing classificeren; test daarom een representatieve creditnota voordat u erop vertrouwt.
* Peppol BIS 3.0 is een van meerdere UBL-gebaseerde profielen. Vergelijk de customization- en profielidentificaties in uw bestand met [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) en de algemene vermelding [UBL 2.1](ubl-2-1.md).

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Voorbeeld van een Peppol BIS 3.0-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Peppol BIS 3.0-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Internationale gids](international.md)
- [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)

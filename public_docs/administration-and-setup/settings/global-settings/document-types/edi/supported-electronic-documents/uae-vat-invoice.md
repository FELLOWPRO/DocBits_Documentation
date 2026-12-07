---
description: Ondersteuning voor UAE VAT INVOICE elektronisch document in DocBits
---

# 🇦🇪 UAE VAT INVOICE

Gebruik deze pagina wanneer leveranciers uit de Verenigde Arabische Emiraten gestructureerde btw-facturen versturen. DocBits leest de XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
Een btw-factuurtoewijzing betekent niet dat elke UAE Peppol- of PINT-versie wordt ondersteund. Bevestig de gegevensinhoud bij uw leverancier; integraties voor aflevering zijn een apart onderwerp.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Verenigde Arabische Emiraten |
| **Documenttypen** | Belastingfactuur, Vereenvoudigde belastingfactuur |
| **Formaat** | XML |
| **Standaard** | FTA VAT Invoice (Federal Tax Authority) |

UAE VAT Invoice is het factuurformaat dat is afgestemd op de eisen van de Federal Tax Authority (FTA). DocBits verwerkt gestructureerde btw-factuurdocumenten die de FTA-btw-regels volgen, inclusief identificatie via het TRN (Tax Registration Number) en de btw-berekening (bijvoorbeeld tegen het standaardtarief van 5 %).

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `UAE VAT INVOICE`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [gids voor de Verenigde Arabische Emiraten](united-arab-emirates.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: de regellijst bevat voor dit formaat geen aparte creditnotavermelding. Een transformatie kan een creditnota classificeren via de factuurtoewijzing; test daarom een representatieve creditnota voordat u erop vertrouwt.
* Voor deze vermelding is alleen het XML-pad gedocumenteerd. JSON-gegevens worden niet als ondersteund beschreven.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Voorvertoning van een UAE VAT Invoice in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een UAE VAT Invoice</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Gids voor de Verenigde Arabische Emiraten](united-arab-emirates.md)

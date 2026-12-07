---
description: Ondersteuning voor TEAPPSXML elektronisch document in DocBits
---

# 🇫🇮 TEAPPSXML

Gebruik deze pagina wanneer Finse leveranciers facturen als TEAPPSXML versturen. DocBits leest de XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
De TEAPPSXML-vermelding noemt geen versie. Controleer de versie van het bronbestand voordat u op de toewijzing vertrouwt.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Finland |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | XML |
| **Standaard** | TEAPPSXML |

TEAPPSXML is een Fins XML-factuurformaat. Het staat vermeld naast de Finvoice-versies 1.3, 2.0, 2.01 en 3.0, die eigen vermeldingen hebben; zie de Finland-gids.

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `TEAPPSXML`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Finland-gids](finland.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: de regellijst bevat voor dit formaat geen aparte creditnotavermelding. Een transformatie kan een creditnota classificeren via de factuurtoewijzing; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Voorvertoning van een TEAPPSXML-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Finse TEAPPSXML-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Finland-gids](finland.md)

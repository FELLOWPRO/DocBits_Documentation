---
description: Ondersteuning voor TAIWAN EGUI elektronisch document in DocBits
---

# 🇹🇼 TAIWAN EGUI

Gebruik deze pagina wanneer u Taiwanese Government Uniform Invoices (eGUI) als XML ontvangt. DocBits leest de XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
De vermelding dekt eGUI als één familie zonder versienummer. Controleer het werkelijke XML-schema van uw bestand en test representatieve elektronische facturen.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Taiwan |
| **Documenttypen** | Factuur (Uniform Invoice), Creditnota |
| **Formaat** | XML |
| **Standaard** | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI is het elektronische Government Uniform Invoice-systeem dat wordt beheerd door het ministerie van Financiën. Het is een verplichte e-factuurstandaard voor alle zakelijke transacties in Taiwan, waarbij facturen op het overheidsplatform worden opgeslagen en worden geïdentificeerd aan de hand van een uniek factuurnummerformaat.

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `TAIWAN EGUI`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Taiwan-gids](taiwan.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: de regellijst bevat voor dit formaat geen aparte creditnotavermelding. Een transformatie kan een creditnota classificeren via de factuurtoewijzing; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Voorvertoning van een Taiwan eGUI-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Taiwan eGUI-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Taiwan-gids](taiwan.md)

---
description: Ondersteuning voor elektronisch document ZUGFERD 2.3 in DocBits
---

# 🇩🇪 ZUGFERD 2.3

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land: [Duitsland](germany.md). Syntaxis, publicatieversie en profiel zijn verschillende keuzes; een catalogusvermelding alleen bewijst niet dat elk bestand of profiel wordt verwerkt.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Duitsland |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | CII (PDF/A-3 ingebed) |
| **Standaard** | ZUGFeRD 2.3 |
| **Gebaseerd op** | EN 16931 |

ZUGFeRD 2.3, uitgebracht in september 2024, is gelijkwaardig aan Factur-X 1.0.07. Het werkt de CII-XML bij naar de D22B-specificatie, voegt verbeterde validatieregels toe en introduceert ondersteuning voor het XRechnung-referentieprofiel om aan de Duitse B2G-vereisten te voldoen.

## Configuratie

DocBits biedt vermeldingen voor voorvertoning, veldextractie en transformatie voor ZUGFeRD 2.3 onder **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc**. Zie [ZUGFeRD-configuratie](../zugferd/configuration.md) voor het controleren of wijzigen ervan. Deze vermeldingen bevestigen dat configuratie beschikbaar is, niet dat elk bestand of profiel met succes wordt verwerkt. Test representatieve facturen en creditnota's, verplichte velden en de ERP-export vóór productief gebruik.

## Gerelateerd

* [ZUGFeRD 2.3-veldtoewijzing](../zugferd/README.md)
* [ZUGFeRD-configuratie](../zugferd/configuration.md)
* [Ondersteunde elektronische documenten](./)

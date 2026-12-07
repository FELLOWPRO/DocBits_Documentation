---
description: Ondersteuning voor elektronisch document ZUGFeRD 1.0 (Basic, Comfort, Extended) in DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land: [Duitsland](germany.md). Syntaxis, publicatieversie en profiel zijn verschillende keuzes; een catalogusvermelding alleen bewijst niet dat elk bestand of profiel wordt verwerkt.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Duitsland |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | CII (PDF/A-3 ingebed) |
| **Standaard** | ZUGFeRD 1.0 |
| **Profielen** | Basic, Comfort, Extended |
| **Gebaseerd op** | ZUGFeRD 1.0-specificatie |

ZUGFeRD 1.0 was de oorspronkelijke Duitse hybride factuurstandaard, uitgebracht in 2014. Het sluit een CII-XML-bestand (ZUGFeRD-invoice.xml) in een PDF/A-3-document in. Deze versie is ouder dan de Europese norm EN 16931 en gebruikt een eigen profielsysteem. DocBits gebruikt één ZUGFeRD-1.0-configuratie voor alle drie de profielen.

## Profielen

| Profiel | Wat het toevoegt |
| --- | --- |
| Basic | Essentiële factuurgegevens: factuurnummer, datum, verkoper en koper, factuurregels en belastingtotalen. |
| Comfort | Breidt Basic uit met extra velden zoals betalingsvoorwaarden, leveringsinformatie en gedetailleerde belastingopsplitsingen. |
| Extended | Het uitgebreidste profiel; voegt branchespecifieke uitbreidingen toe aan Basic en Comfort. |

Hoe completer het profiel, hoe meer velden DocBits automatisch kan invullen. Velden die een profiel niet bevat, blijven leeg en moeten handmatig of met regels worden aangevuld.

## Configuratie

DocBits biedt vermeldingen voor voorvertoning, veldextractie en transformatie voor ZUGFeRD 1.0 onder **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc**. Zie [ZUGFeRD-configuratie](../zugferd/configuration.md) voor het controleren of wijzigen ervan. Deze vermeldingen bevestigen dat configuratie beschikbaar is, niet dat elk bestand met succes wordt verwerkt. Test representatieve facturen en creditnota's, verplichte velden en de ERP-export vóór productief gebruik.

## Gerelateerd

* [ZUGFeRD 1.0-veldtoewijzing](../zugferd/README.md)
* [ZUGFeRD-configuratie](../zugferd/configuration.md)
* [Ondersteunde elektronische documenten](./)

---
description: Ondersteuning voor elektronisch document ZUGFERD 1.0 in DocBits
---

# 🇩🇪 ZUGFERD 1.0

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Duitsland](germany.md). Syntaxis, publicatieversie en profiel zijn verschillende keuzes. Leid geen Factur-X-publicatie af uit de gedeelde 1p0-markering.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Duitsland |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | CII (PDF/A-3 ingebed) |
| **Standaard** | ZUGFeRD 1.0 |
| **Gebaseerd op** | ZUGFeRD 1.0-specificatie |

ZUGFeRD 1.0 was de oorspronkelijke Duitse hybride factuurstandaard, uitgebracht in 2014. Het sluit een CII-XML-bestand (ZUGFeRD-invoice.xml) in een PDF/A-3-document in. Deze versie is ouder dan de Europese norm EN 16931 en gebruikt een eigen profielsysteem.

## Profielen

ZUGFeRD 1.0 was de oorspronkelijke Duitse hybride factuurstandaard, uitgebracht in 2014. Ze sluit een CII-XML-bestand (ZUGFeRD-invoice.xml) in een PDF/A-3-document in. Deze versie is ouder dan de Europese norm EN 16931 en gebruikt een eigen profielsysteem. DocBits gebruikt één ZUGFeRD-1.0-configuratie voor alle drie de profielen.

| Profiel | Wat het toevoegt |
| --- | --- |
| Basic | Essentiële factuurgegevens: factuurnummer, datum, verkoper en koper, factuurregels en belastingtotalen. |
| Comfort | Breidt Basic uit met extra velden zoals betalingsvoorwaarden, leveringsinformatie en gedetailleerde belastingopsplitsingen. |
| Extended | Het uitgebreidste profiel; voegt branchespecifieke uitbreidingen toe aan Basic en Comfort. |

Hoe completer het profiel, hoe meer velden DocBits automatisch kan invullen. Velden die een profiel niet bevat, blijven leeg en moeten handmatig of met regels worden aangevuld.

## Ondersteuningsstatus

| Component | Status |
| --------- | ------ |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaardvoorvertoning

<figure><img src="../../../../../../.gitbook/assets/zugferd-preview.png" alt="Voorvertoning van ZUGFeRD 1.0-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een ZUGFeRD 1.0-factuur uit Duitsland</p></figcaption></figure>

## Gerelateerd

* [ZUGFeRD-configuratie](../zugferd/)
* [ZUGFeRD-veldtoewijzing](../zugferd/README.md)
* [Ondersteunde elektronische documenten](./)

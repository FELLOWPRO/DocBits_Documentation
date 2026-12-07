---
description: Ondersteuning voor VIETNAM E-INVOICE elektronisch document in DocBits
---

# 🇻🇳 VIETNAM E-INVOICE

{% hint style="info" %}
Vietnamese e-facturen komen van verschillende factureringsaanbieders en belastingplatforms, en hun XML-structuur kan verschillen. Het label noemt geen versie; controleer daarom de naamruimte en het schema van het bestand dat u ontvangt. Voor configuratiecontroles, zie de landengids: [Vietnam](vietnam.md).
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Vietnam |
| **Documenttypen** | Factuur |
| **Formaat** | XML |
| **Standaard** | Vietnamese E-Invoice (Decree 123/2020, Circular 78/2021) |

Vietnam E-Invoice is de elektronische factuurstandaard die door het General Department of Taxation verplicht is gesteld op grond van Decree 123/2020 en Circular 78/2021. Bedrijven in Vietnam geven e-facturen uit die worden verzonden naar en gevalideerd door het systeem van de belastingautoriteit, en elke factuur draagt een unieke verificatiecode. Gebruik deze vermelding voor XML-e-facturen die u van Vietnamese leveranciers ontvangt. DocBits leest de factuurgegevens uit het XML-bestand.

## Ondersteuningsstatus

| Component | Status |
| --------- | ------ |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/vietnam-e-invoice-preview.png" alt="Voorvertoning van een Vietnam E-Invoice in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Vietnam E-Invoice</p></figcaption></figure>

## Gerelateerd

* [Vietnam-landengids](vietnam.md)
* [Ondersteunde elektronische documenten](./)

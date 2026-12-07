---
description: Ondersteuning voor TURKEY E-ARSIV elektronisch document in DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Gebruik deze pagina wanneer u e-Arşiv-facturen uit Turkije ontvangt. DocBits leest de UBL-TR-XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
De vermelding identificeert geen specifieke UBL-TR-versie; controleer daarom het profiel en de documentstructuur van uw bestand. Het lezen van een bestand dient niets in bij de GİB, en een succesvol gelezen bestand is geen bewijs dat de GİB het heeft geaccepteerd.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Turkije |
| **Documenttypen** | Archieffactuur |
| **Formaat** | UBL-TR XML |
| **Standaard** | e-Arşiv Fatura (GİB - Belastingdienst) |
| **Ontvanger** | Niet geregistreerd in het e-Fatura-systeem |

Turkey e-Arşiv (e-Archive) wordt gebruikt voor facturen die worden uitgegeven aan ontvangers die niet zijn geregistreerd in het Turkse e-Fatura-systeem. e-Arşiv-facturen worden opgeslagen op het platform van de GİB (Gelir İdaresi Başkanlığı) en kunnen als PDF of op papier aan ontvangers worden geleverd. DocBits verwerkt het UBL-TR XML-formaat.

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `TURKEY E-ARSIV`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Turkije-gids](turkey.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Voorvertoning van een Turkse E-Arsiv-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Turkse E-Arsiv-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Turkije-gids](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)

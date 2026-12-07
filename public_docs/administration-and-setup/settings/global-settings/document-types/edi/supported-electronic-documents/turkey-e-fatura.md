---
description: Ondersteuning voor TURKEY E-FATURA elektronisch document in DocBits
---

# 🇹🇷 TURKEY E-FATURA

Gebruik deze pagina wanneer u e-Fatura-facturen van geregistreerde Turkse belastingplichtigen ontvangt. DocBits leest de UBL-TR-XML en gebruikt die voor de voorvertoning en de factuurvelden.

{% hint style="info" %}
De vermelding identificeert geen specifieke UBL-TR-versie; controleer daarom het profiel en de documentstructuur van uw bestand. Het lezen van een bestand dient niets in bij de GİB, en een succesvol gelezen bestand is geen bewijs dat de GİB het heeft geaccepteerd.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Turkije |
| **Documenttypen** | Factuur, Creditnota |
| **Formaat** | UBL-TR XML |
| **Standaard** | e-Fatura (GİB - Belastingdienst) |
| **Ontvanger** | Geregistreerde e-Fatura-belastingplichtige |

Turkey e-Fatura is de primaire elektronische factuurstandaard die door de GİB (Belastingdienst) verplicht is gesteld voor B2B-transacties tussen geregistreerde belastingplichtigen. Facturen worden uitgewisseld via geregistreerde integrators en het GİB-platform. Het formaat gebruikt UBL-TR, de gelokaliseerde Turkse versie van UBL, met Turkse specifieke velden voor TCKN/VKN-belastingidentificatie.

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `TURKEY E-FATURA`). Voor facturen zijn classificatie, transformatie, voorvertoning en extractiepaden beschikbaar. De [Turkije-gids](turkey.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: de regellijst bevat voor dit formaat geen aparte creditnotavermelding. Een transformatie kan een creditnota classificeren via de factuurtoewijzing; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Voorvertoning van een Turkse E-Fatura-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Turkse E-Fatura-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Turkije-gids](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)

---
description: Ondersteuning voor SPS COMMERCE RSX 7.7.4 elektronische documenten in DocBits
---

# SPS COMMERCE RSX 7.7.4

Gebruik deze pagina wanneer handelspartners retailtransacties versturen als SPS Commerce RSX-bestanden (Retail Standard XML). DocBits leest de XML en gebruikt die voor de voorvertoning en de documentvelden.

{% hint style="info" %}
SPS Commerce RSX is een XML-formaat voor de retail en geen Peppol-formaat. Bestandsverwerking biedt op zichzelf geen verbinding met handelspartners.
{% endhint %}

| Eigenschap | Waarde |
|----------|-------|
| **Land / Regio** | Internationaal (voornamelijk Noord-Amerika) |
| **Documenttypen** | Factuur (810), Inkooporder (850), ASN (856) |
| **Formaat** | XML |
| **Standaard** | SPS Commerce RSX 7.7.4 (Retail Standard XML) |

SPS Commerce RSX (Retail Standard XML) 7.7.4 is een EDI-naar-XML-vertaalstandaard die wordt gebruikt in de retailtoeleveringsketen. Het biedt XML-weergaven van veelvoorkomende EDI-transacties, waaronder facturen (810), inkooporders (850) en verzendberichten (856, Advance Ship Notice).

## Hoe DocBits dit verwerkt

DocBits heeft voor deze standaard een eigen formaatvermelding (exact label: `SPS COMMERCE RSX 7.7.4`). Factuur, inkooporder, verzendbericht (advance ship notice), orderbevestiging en orderwijziging hebben elk een eigen regelvermelding met classificatie, transformatie, voorvertoning en extractiepaden. De [Internationale gids](international.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
* [Internationale gids](international.md)

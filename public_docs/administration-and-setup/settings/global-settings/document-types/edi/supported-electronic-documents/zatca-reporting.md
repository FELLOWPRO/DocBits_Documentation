---
description: Ondersteuning voor ZATCA REPORTING elektronisch document in DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
ZATCA is de belastingautoriteit van Saoedi-Arabië (Zakat, Tax and Customs Authority). DocBits leest ZATCA UBL 2.1-XML-bestanden, toont er een voorvertoning van en wijst de velden toe. DocBits ondertekent facturen niet, laat ze niet door ZATCA goedkeuren en rapporteert ze niet aan ZATCA; die stappen blijven bij het systeem van de uitgever. Voor de vier ZATCA-labels en de configuratiecontrole, zie de landengids: [Saoedi-Arabië](saudi-arabia.md).
{% endhint %}

| Eigenschap           | Waarde                                |
| -------------------- | ------------------------------------- |
| **Land / Regio**     | Saoedi-Arabië                         |
| **Documenttypen**    | Gerapporteerde factuur                |
| **Formaat**          | UBL 2.1 XML                           |
| **Standaard**        | ZATCA Reporting (Phase 2 Integration) |

ZATCA Reporting is het label voor facturen die in het proces van fase 2 (integratie) worden afgehandeld, waarin facturen aan het ZATCA-platform worden voorgelegd. "Gerapporteerde factuur" beschrijft de verwerkingsstatus van een factuur, geen aparte factuursoort.

## Wat verschilt van de andere varianten

* Vereenvoudigde facturen (business-to-consumer, zie [ZATCA SIMPLIFIED](zatca-simplified.md)) worden na uitgifte binnen 24 uur aan ZATCA gerapporteerd.
* Standaardfacturen (business-to-business, zie [ZATCA TAX INVOICE](zatca-tax-invoice.md)) worden via het ZATCA-platform goedgekeurd voordat ze met de koper worden gedeeld.

DocBits leest de XML van een gerapporteerde factuur en haalt de velden eruit. Of een factuur daadwerkelijk is goedgekeurd of gerapporteerd, controleert DocBits niet.

## Ondersteuningsstatus

| Component        | Status       |
| ---------------- | ------------ |
| Voorvertoning    | ✅ Ondersteund |
| Veldextractie    | ✅ Ondersteund |
| Transformatie    | ✅ Ondersteund |

## Standaardvoorvertoning

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Voorvertoning van ZATCA Reporting-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Saoedi-Arabische ZATCA Reporting-factuur</p></figcaption></figure>

## Gerelateerd

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Landengids Saoedi-Arabië](saudi-arabia.md)
* [Ondersteunde elektronische documenten](./)

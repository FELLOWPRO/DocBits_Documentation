---
description: Ondersteuning voor elektronisch document ZATCA TAX INVOICE in DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
ZATCA is de belastingautoriteit van Saoedi-Arabië (Zakat, Tax and Customs Authority). DocBits leest ZATCA UBL 2.1-XML-bestanden, toont er een voorvertoning van en wijst de velden toe. DocBits ondertekent facturen niet, laat ze niet door ZATCA goedkeuren en rapporteert ze niet aan ZATCA; die stappen blijven bij het systeem van de uitgever. Voor de vier ZATCA-labels en de configuratiecontrole, zie de landengids: [Saoedi-Arabië](saudi-arabia.md).
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Saudi-Arabië |
| **Documenttypen** | Standaard btw-factuur |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice is de standaard business-to-business-btw-factuur (B2B) in het Saoedische e-factureringssysteem. Het vereist volledige identificatie van koper en verkoper (inclusief btw-registratienummers) en gedetailleerde factuurregels met btw-berekeningen. De uitgever moet de factuur via het ZATCA-platform laten goedkeuren voordat die met de koper wordt gedeeld.

Vereenvoudigde business-to-consumer-facturen gebruiken in plaats daarvan [ZATCA SIMPLIFIED](zatca-simplified.md).

## Ondersteuningsstatus

| Component | Status |
| --------- | ------ |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Gerelateerd

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Landengids Saoedi-Arabië](saudi-arabia.md)
* [Ondersteunde elektronische documenten](./)

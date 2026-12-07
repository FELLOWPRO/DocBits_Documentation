---
description: Ondersteuning voor elektronisch document ZATCA SIMPLIFIED in DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
ZATCA is de belastingautoriteit van Saoedi-Arabië (Zakat, Tax and Customs Authority). DocBits leest ZATCA UBL 2.1-XML-bestanden, toont er een voorvertoning van en wijst de velden toe. DocBits ondertekent facturen niet, laat ze niet door ZATCA goedkeuren en rapporteert ze niet aan ZATCA; die stappen blijven bij het systeem van de uitgever. Voor de vier ZATCA-labels en de configuratiecontrole, zie de landengids: [Saoedi-Arabië](saudi-arabia.md).
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Saudi-Arabië |
| **Documenttypen** | Vereenvoudigde btw-factuur |
| **Formaat** | UBL 2.1 XML |
| **Standaard** | ZATCA Simplified Tax Invoice |

ZATCA Simplified Tax Invoice wordt gebruikt voor B2C-transacties in Saudi-Arabië waarbij het totaalbedrag (inclusief btw) niet hoger is dan SAR 1.000. In tegenstelling tot standaard btw-facturen vereisen vereenvoudigde facturen geen identificatie van de koper, maar moeten ze een QR-code bevatten met de TLV-gecodeerde verkopersgegevens, het btw-bedrag en het tijdstempel. Vereenvoudigde facturen worden na uitgifte binnen 24 uur aan ZATCA gerapporteerd; standaardfacturen worden goedgekeurd voordat ze worden gedeeld (zie [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Ondersteuningsstatus

| Component | Status |
| --------- | ------ |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaardvoorvertoning

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Voorvertoning van ZATCA Simplified-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een ZATCA Simplified-factuur uit Saudi-Arabië</p></figcaption></figure>

## Gerelateerd

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Landengids Saoedi-Arabië](saudi-arabia.md)
* [Ondersteunde elektronische documenten](./)

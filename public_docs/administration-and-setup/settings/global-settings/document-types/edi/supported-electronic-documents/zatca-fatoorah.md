---
description: Ondersteuning voor ZATCA FATOORAH elektronisch document in DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
ZATCA is de belastingautoriteit van Saoedi-Arabië (Zakat, Tax and Customs Authority). DocBits leest ZATCA UBL 2.1-XML-bestanden, toont er een voorvertoning van en wijst de velden toe. DocBits ondertekent facturen niet, laat ze niet door ZATCA goedkeuren en rapporteert ze niet aan ZATCA; die stappen blijven bij het systeem van de uitgever. Voor de vier ZATCA-labels en de configuratiecontrole, zie de landengids: [Saoedi-Arabië](saudi-arabia.md).
{% endhint %}

| Eigenschap           | Waarde                                                    |
| -------------------- | --------------------------------------------------------- |
| **Land / Regio**     | Saoedi-Arabië                                             |
| **Documenttypen**    | Factuur (Fatoorah)                                        |
| **Formaat**          | UBL 2.1 XML                                               |
| **Standaard**        | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

"Fatoorah" is de naam van het e-factureringsplatform en -programma van ZATCA in Saoedi-Arabië, geen aparte factuursoort. Fase 1 (het genereren van e-facturen) werd in december 2022 verplicht; fase 2 (integratie) vereist realtime rapportage aan het ZATCA-platform.

## Wanneer gebruikt u deze vermelding

Gebruik `ZATCA FATOORAH` voor UBL 2.1-facturen van Saoedische leveranciers die DocBits onder dit label herkent. Welke soort factuur een bestand is, hangt af van de variant: gebruik [ZATCA TAX INVOICE](zatca-tax-invoice.md) voor standaardfacturen (business-to-business), [ZATCA SIMPLIFIED](zatca-simplified.md) voor vereenvoudigde facturen (business-to-consumer) en [ZATCA REPORTING](zatca-reporting.md) voor de variant met gerapporteerde facturen. Weet u niet zeker welk label voor uw bestanden geldt, test dan een representatief bestand en controleer het resultaat onder Instellingen → Documenttypen → E-Doc.

## Ondersteuningsstatus

| Component        | Status       |
| ---------------- | ------------ |
| Voorvertoning    | ✅ Ondersteund |
| Veldextractie    | ✅ Ondersteund |
| Transformatie    | ✅ Ondersteund |

## Gerelateerd

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Landengids Saoedi-Arabië](saudi-arabia.md)
* [Ondersteunde elektronische documenten](./)

---
description: Ondersteuning voor Finvoice (1.3, 2.0, 2.01 en 3.0) elektronische documenten in DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Controleer de bronversie voordat u een toewijzing kiest. Het TEAPPSXML-label vermeldt geen versie. Landenoverzicht: [Finland](finland.md).
{% endhint %}

| Eigenschap | Waarde |
| --- | --- |
| **Land / Regio** | Finland |
| **Documenttypen** | Factuur, Creditnota (zie versies) |
| **Formaat** | XML (SOAP-envelop tot en met versie 2.01) |
| **Standaard** | Finvoice 1.3, 2.0, 2.01, 3.0 |

Finvoice is de Finse standaard voor elektronisch factureren, beheerd door Finance Finland. Ze definieert een gestructureerd XML-formaat voor facturering tussen Finse banken en hun zakelijke klanten. DocBits ondersteunt vier versies. Ze delen één voorvertoning en dezelfde componenten en worden daarom op deze pagina beschreven.

## Versies

| Versie | Wat het is | Documenttypen | Formaat |
| --- | --- | --- | --- |
| Finvoice 1.3 | Een eerdere versie. Gebruikt een SOAP-berichtenvelop. | Factuur | XML (SOAP-envelop) |
| Finvoice 2.0 | Betere ondersteuning voor betalingsvoorwaarden, leveringsgegevens en btw-rapportage in de EU. Behoudt het op SOAP gebaseerde transportmodel van de Finse banknetwerken. | Factuur, Creditnota | XML (SOAP-envelop) |
| Finvoice 2.01 | Een onderhoudsrelease die schemaproblemen in 2.0 corrigeerde en verwijzingen naar bijlagen en scenario's voor door de koper geïnitieerde facturering toevoegde. | Factuur, Creditnota | XML (SOAP-envelop) |
| Finvoice 3.0 | Sluit aan op de Europese norm EN 16931 en blijft achterwaarts compatibel met de Finse bankinfrastructuur. Ondersteunt binnenlandse en grensoverschrijdende facturering. | Factuur, Creditnota | XML |

Controleer de versie die in uw bestand is vermeld voordat u een toewijzing kiest.

## Waar vindt u het

Open **Settings → Document Processing → Document Types**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformatie, Extractiepaden, Voorvertoning). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

| Component | Status |
| --- | --- |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

Dit zijn de stappen die DocBits voor dit formaat biedt. Ze certificeren geen digitale handtekening en geen acceptatie door een belastingautoriteit of netwerk. Test representatieve bestanden van uw eigen handelspartners vóór de ingebruikname.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Voorvertoning van een Finvoice-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Finse Finvoice-factuur</p></figcaption></figure>

## Gerelateerd

* [Finland](finland.md)
* [Ondersteunde elektronische documenten](./)

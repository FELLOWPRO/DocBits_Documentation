---
description: Ondersteuning voor PERU CPE elektronische documenten in DocBits
---

# 🇵🇪 PERU CPE

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Peru](peru.md). Selecteer de werkelijke UBL-versie en documentstructuur. Het verwerken van een bestand bewijst geen acceptatie door SUNAT.
{% endhint %}

| Eigenschap           | Waarde                                |
| -------------------- | ------------------------------------- |
| **Land / Regio**     | Peru                                  |
| **Documenttypen**    | Factuur, Creditnota, Debetnota        |
| **Formaat**          | UBL XML                               |
| **Standaard**        | CPE (Comprobante de Pago Electrónico) |

CPE (Comprobante de Pago Electrónico) is de Peruaanse standaard voor elektronische betalingsbewijzen, gereguleerd door de SUNAT. DocBits ondersteunt zowel de UBL 2.0- als de UBL 2.1-versie die voor elektronische facturering in Peru worden gebruikt.

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `PERU CPE` | Generieke vermelding. CPE is de Peruaanse standaard voor elektronische betaalbewijzen, gereguleerd door SUNAT; DocBits ondersteunt de UBL-versies 2.0 en 2.1 die in Peru voor elektronisch factureren worden gebruikt. | Factuur, Creditnota, Debetnota |
| `PERU CPE UBL 2.0` | Het eerdere UBL-formaat. SUNAT is overgestapt op UBL 2.1, maar veel bestaande documenten gebruiken deze versie nog. | Factuur, Creditnota, Debetnota |
| `PERU CPE UBL 2.1` | Het huidige formaat. Gebruikt OASIS UBL 2.1 met Peruaanse uitbreidingen voor RUC-identificatie, IGV-berekening (btw) en inhouding (detracción/retención). | Factuur, Creditnota, Debetnota |
| `PERU FACTURA ELECTRONICA` | Het documenttype elektronische factuur binnen het SUNAT-CPE-systeem (documenttypecode 01, Factura), met serie, correlatief nummer en elektronische handtekening. | Factuur |

Lees de namespace, het schema of de customization identifier en de aangegeven versie in het bestand om te bepalen welke vermelding van toepassing is. Het inlezen van een bestand dient niets in bij SUNAT. Creditnota's en debetnota's staan als documenttypen bij de CPE-vermeldingen, maar de regellijst bevat alleen factuurvermeldingen; test dus representatieve creditnota's en debetnota's voordat u erop vertrouwt.

## Ondersteuningsstatus

| Component     | Status         |
| ------------- | -------------- |
| Voorbeeld     | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Voorbeeld van een Peru CPE-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Peru CPE-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

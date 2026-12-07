---
description: PERU CPE ondersteuning voor elektronische documenten in DocBits (UBL 2.0, UBL 2.1 en Factura Electrónica)
---

# 🇵🇪 PERU CPE

Gebruik deze pagina wanneer Peruaanse leveranciers elektronische betalingsbewijzen (CPE) als UBL-XML sturen. DocBits leest de XML en gebruikt die voor het voorbeeld en de factuurvelden. Deze pagina behandelt de vermeldingen CPE, CPE UBL 2.0, CPE UBL 2.1 en Factura Electrónica.

{% hint style="info" %}
Controleer welke UBL-versie en documentstructuur uw bestand aangeeft en vergelijk die met de onderstaande vermeldingen. Het inlezen van een bestand dient niets in bij de SUNAT en een met succes ingelezen bestand is geen bewijs dat de SUNAT het heeft geaccepteerd.
{% endhint %}

| Eigenschap           | Waarde                                |
| -------------------- | ------------------------------------- |
| **Land / Regio**     | Peru                                  |
| **Documenttypen**    | Factuur, Creditnota, Debetnota        |
| **Formaat**          | UBL XML (2.0 en 2.1)                  |
| **Standaard**        | CPE (Comprobante de Pago Electrónico) |

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `PERU CPE` | Generieke vermelding. CPE is de Peruaanse standaard voor elektronische betaalbewijzen, gereguleerd door SUNAT; DocBits ondersteunt de UBL-versies 2.0 en 2.1 die in Peru voor elektronisch factureren worden gebruikt. | Factuur, Creditnota, Debetnota |
| `PERU CPE UBL 2.0` | Het eerdere UBL-formaat. SUNAT is overgestapt op UBL 2.1, maar veel bestaande documenten gebruiken deze versie nog. | Factuur, Creditnota, Debetnota |
| `PERU CPE UBL 2.1` | Het huidige formaat. Gebruikt OASIS UBL 2.1 met Peruaanse uitbreidingen voor RUC-identificatie, IGV-berekening (btw) en inhouding (detracción/retención). | Factuur, Creditnota, Debetnota |
| `PERU FACTURA ELECTRONICA` | Het documenttype elektronische factuur binnen het SUNAT-CPE-systeem (documenttypecode 01, Factura), met serie, correlatief nummer en elektronische handtekening. | Factuur |

## Hoe DocBits dit verwerkt

Voor facturen heeft elke vermelding classificatie, Transformation, Preview en Extraction Paths. De [gids voor Peru](peru.md) vermeldt de exacte configuratiecomponenten. Om te bepalen welke vermelding van toepassing is, leest u de naamruimte, het schema of de customization identifier en de aangegeven versie in het bestand. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan vóór de standaardwaarden.

## Beperkingen

* Creditnota’s en debetnota’s staan als documenttypen bij de CPE-vermeldingen. De regellijst bevat alleen factuurvermeldingen; test dus representatieve creditnota’s en debetnota’s voordat u erop vertrouwt.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Voorbeeld van een Peru CPE-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Peru CPE-factuur</p></figcaption></figure>

## Gerelateerd

- [Ondersteunde elektronische documenten](./)
- [Gids voor Peru](peru.md)

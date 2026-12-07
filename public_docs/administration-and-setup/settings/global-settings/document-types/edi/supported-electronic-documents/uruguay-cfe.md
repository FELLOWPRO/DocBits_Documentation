---
description: Ondersteuning voor URUGUAY CFE elektronisch document in DocBits
---

# 🇺🇾 URUGUAY CFE

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Uruguay](uruguay.md). Creditnotavermeldingen hebben in de onderzochte status geen eigen extractiebundels. Bevestig de CFE-versie en de daadwerkelijk gebruikte toewijzing voor facturen of creditnota’s.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Uruguay |
| **Documenttypen** | e-Factuur, e-Ticket, Creditnota, Debetnota |
| **Formaat** | XML |
| **Standaard** | CFE (Comprobante Fiscal Electrónico) |

CFE (Comprobante Fiscal Electrónico) is de Uruguayaanse standaard voor elektronische belastingdocumenten, gereguleerd door de DGI (Dirección General Impositiva). De standaard omvat meerdere documenttypen, waaronder e-Factura (111), e-Ticket (101) en de bijbehorende credit- en debetnotavarianten.

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `URUGUAY CFE` | Generieke vermelding. CFE is de Uruguayaanse standaard voor elektronische belastingdocumenten, gereguleerd door de DGI (Dirección General Impositiva). Ze omvat e-Factura (type 111), e-Ticket (type 101) en de bijbehorende credit- en debetnotavarianten. | e-Factuur, e-Ticket, Creditnota, Debetnota |
| `URUGUAY CFE 24` | Schemaversie 24. Wordt door veel bestaande documenten gebruikt en bevat de door de DGI vereiste velden, zoals het CAE (Código de Autorización Electrónico). | e-Factuur, Creditnota |
| `URUGUAY CFE 25` | Schemaversie 25, met bijgewerkte validatieregels en veldeisen voor documenten die bij de DGI worden ingediend. | e-Factuur, Creditnota |
| `URUGUAY E-FACTURA` | Het documenttype elektronische factuur binnen CFE (type 111), gebruikt voor formele B2B-transacties tussen bij het RUT geregistreerde entiteiten. | e-Factuur |

Bevestig de CFE-schemaversie van uw bestand en gebruik de bijbehorende vermelding. Het inlezen van een bestand dient niets in bij de DGI en een met succes ingelezen bestand is geen bewijs dat de DGI het heeft geaccepteerd. Voor creditnota's bevat de regellijst van `URUGUAY E-FACTURA` en `URUGUAY E-NOTA CREDITO` alleen een classificatievermelding; er is geen eigen transformatie-, voorvertonings- of extractiecomponent gemeld. Test een representatieve creditnota voordat u erop vertrouwt.

## Ondersteuningsstatus

| Component | Status |
| --------- | ------ |
| Voorvertoning | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Voorvertoning van een Uruguayaanse CFE-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Uruguayaanse CFE-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

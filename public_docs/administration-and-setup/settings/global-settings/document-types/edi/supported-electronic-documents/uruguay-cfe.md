---
description: Ondersteuning voor URUGUAY CFE elektronisch document in DocBits (generiek, CFE 24, CFE 25 en e-Factura)
---

# 🇺🇾 URUGUAY CFE

Gebruik deze pagina wanneer Uruguayaanse leveranciers elektronische belastingdocumenten (CFE) als XML versturen. DocBits leest de XML en gebruikt die voor de voorvertoning en de factuurvelden. Deze pagina behandelt de generieke CFE-vermelding, de schemaversies 24 en 25 en e-Factura.

{% hint style="info" %}
Bevestig de CFE-schemaversie van uw bestand en gebruik de bijbehorende vermelding. Het lezen van een bestand dient niets in bij de DGI, en een succesvol gelezen bestand is geen bewijs dat de DGI het heeft geaccepteerd.
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Uruguay |
| **Documenttypen** | e-Factuur, e-Ticket, Creditnota, Debetnota |
| **Formaat** | XML |
| **Standaard** | CFE (Comprobante Fiscal Electrónico) |

Het documenttype creditnota heeft een eigen pagina: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `URUGUAY CFE` | Generieke vermelding. CFE is de Uruguayaanse standaard voor elektronische belastingdocumenten, gereguleerd door de DGI (Dirección General Impositiva). Ze omvat e-Factura (type 111), e-Ticket (type 101) en de bijbehorende credit- en debetnotavarianten. | e-Factuur, e-Ticket, Creditnota, Debetnota |
| `URUGUAY CFE 24` | Schemaversie 24. Wordt door veel bestaande documenten gebruikt en bevat de door de DGI vereiste velden, zoals het CAE (Código de Autorización Electrónico). | e-Factuur, Creditnota |
| `URUGUAY CFE 25` | Schemaversie 25, met bijgewerkte validatieregels en veldeisen voor documenten die bij de DGI worden ingediend. | e-Factuur, Creditnota |
| `URUGUAY E-FACTURA` | Het documenttype elektronische factuur binnen CFE (type 111), gebruikt voor formele B2B-transacties tussen bij het RUT geregistreerde entiteiten. | e-Factuur |

## Hoe DocBits dit verwerkt

Voor facturen heeft elke vermelding classificatie, transformatie, voorvertoning en extractiepaden. De [Uruguay-gids](uruguay.md) toont de exacte configuratiecomponenten. U kunt de toewijzing controleren of overschrijven onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**; de instellingen van uw organisatie gaan voor op de standaardwaarden.

## Beperkingen

* Creditnota's: voor `URUGUAY E-FACTURA` en `URUGUAY E-NOTA CREDITO` bevat de regellijst voor creditnota's alleen een classificatievermelding. Voor creditnota's is geen eigen transformatie-, voorvertonings- of extractiecomponent gemeld. Een gedeelde of terugvaltoewijzing kan van toepassing zijn; test daarom een representatieve creditnota voordat u erop vertrouwt.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Voorvertoning van een Uruguayaanse CFE-factuur in DocBits"><figcaption><p>Standaard DocBits-voorvertoning van een Uruguayaanse CFE-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)
* [Uruguay-gids](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)

---
description: Ondersteuning voor PARAGUAY SIFEN elektronische documenten in DocBits
---

# 🇵🇾 PARAGUAY SIFEN

<!-- edocs-country-scope -->

{% hint style="info" %}
Raadpleeg de landengids voor versiebeperkingen, de daadwerkelijk gebruikte configuratie en de uitlegvideo voor het land. [Paraguay](paraguay.md). Classificatievermeldingen voor creditnota’s hebben in de onderzochte status geen eigen extractiebundels. Controleer de daadwerkelijk gebruikte toewijzing en beschouw de labels niet als onderling uitwisselbaar.
{% endhint %}

| Eigenschap           | Waarde                                                        |
| -------------------- | ------------------------------------------------------------- |
| **Land / Regio**     | Paraguay                                                      |
| **Documenttypen**    | Factuur, Creditnota, Debetnota, Bronheffing                   |
| **Formaat**          | XML                                                           |
| **Standaard**        | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) |

SIFEN is het nationale geïntegreerde e-factureringssysteem van Paraguay, beheerd door de SET. Alle elektronische documenten moeten ter validatie bij SIFEN worden ingediend en ontvangen een unieke CDC-identificatie (Código de Control Digital).

## Vermeldingen en versies

| Exact formaatlabel | Betekenis | Documenttypen |
| --- | --- | --- |
| `PARAGUAY DTE` | Paraguayaans elektronisch belastingdocument (DTE), gereguleerd door de Subsecretaría de Estado de Tributación (SET). Omvat elektronische facturen en creditnota's met RUC-identificatie en belastingcategorieën. | Factuur, Creditnota |
| `PARAGUAY SIFEN` | SIFEN is het nationale geïntegreerde systeem voor elektronisch factureren, beheerd door SET. Elektronische documenten worden ter validatie bij SIFEN ingediend en krijgen een unieke controlecode (CDC). | Factuur, Creditnota, Debetnota, Inhouding |
| `PARAGUAY SIFEN 150` | Schemaversie 150 van SIFEN, met bijgewerkte validatieregels en veldeisen. | Factuur, Creditnota |

De drie vermeldingen zijn niet uitwisselbaar. Controleer daarom welke bij uw bestand past. Het inlezen van een bestand dient niets in bij SIFEN en een met succes ingelezen bestand is geen bewijs dat SIFEN het heeft geaccepteerd. Voor creditnota's bevat de regellijst van `PARAGUAY DTE` en `PARAGUAY SIFEN` alleen een classificatievermelding en `PARAGUAY SIFEN 150` geen enkele; er is geen eigen transformatie-, voorvertonings- of extractiecomponent gemeld. Een gedeelde of terugvaltoewijzing kan van toepassing zijn, dus test een representatieve creditnota voordat u erop vertrouwt.

## Ondersteuningsstatus

| Component     | Status         |
| ------------- | -------------- |
| Voorbeeld     | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Voorbeeld van een Paraguay SIFEN-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een Paraguay SIFEN-factuur</p></figcaption></figure>

## Gerelateerd

* [Ondersteunde elektronische documenten](./)

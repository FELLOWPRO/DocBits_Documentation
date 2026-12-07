---
description: Ondersteuning voor URUGUAY E-NOTA CREDITO elektronisch document in DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Gebruik deze vermelding voor creditnota's die in het CFE-systeem van Uruguay zijn uitgegeven. Voor de volledige lijst met Uruguayaanse formaten, versies en de configuratiecontrole, zie de landengids: [Uruguay](uruguay.md).
{% endhint %}

| Eigenschap | Waarde |
| ---------- | ------ |
| **Land / Regio** | Uruguay |
| **Documenttypen** | Creditnota (e-Nota de Crédito) |
| **Formaat** | XML |
| **Standaard** | e-Nota de Crédito (CFE-type 112) |

Uruguay e-Nota de Crédito is de elektronische creditnota binnen het CFE-systeem, geïdentificeerd door typecode 112. Het wordt gebruikt om eerder uitgegeven e-Facturas te corrigeren of te annuleren en moet verwijzen naar het oorspronkelijke document.

## Wat DocBits ermee doet

DocBits herkent het document als creditnota (eigen classificatie). Veldextractie, transformatie en voorvertoning gebruiken de gedeelde factuurpaden; voor dit label bestaat geen apart creditnotapakket. Controleer voordat u erop vertrouwt met een representatief bestand of de effectief gebruikte factuur- of creditnotatoewijzing in uw organisatie de juiste waarden oplevert (bedragen, belasting, verwijzing naar de oorspronkelijke e-Factura). De gerelateerde vermelding [URUGUAY CFE](uruguay-cfe.md) behandelt de factuur zelf.

## Standaard voorvertoning

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Voorvertoning van een Uruguayaanse e-Nota de Crédito (creditnota) in DocBits"><figcaption><p>Standaard DocBits-voorvertoning voor een Uruguayaanse e-Nota de Crédito</p></figcaption></figure>

## Gerelateerd

* [Uruguay-landengids](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Ondersteunde elektronische documenten](./)

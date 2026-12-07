---
description: BRAZIL CT-E ondersteuning voor elektronische documenten in DocBits
---

# 🇧🇷 BRAZIL CT-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Voordat u op dit formaat vertrouwt.** Brazilië heeft meerdere documentfamilies met verschillende schema's: NF-e (goederen, model 55), NFC-e (retail, model 65), CT-e (transport, model 57) en NFS-e (diensten). Kies de pagina die past bij de modelcode of de naamruimte van uw bestand. Landenoverzicht: [Brazilië](brazil.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Brazilië |
| **Documenttypen** | Transportfactuur (Conhecimento de Transporte Eletrônico) |
| **Formaat** | XML |
| **Standaard** | CT-e 3.0 (elektronisch vracht-/transportvrachtbrief) |
| **Taal** | `pt_BR` |

CT-e (Conhecimento de Transporte Eletrônico, `<mod>57</mod>`) is het Braziliaanse elektronische transportdocument dat wordt uitgegeven door logistieke bedrijven en vrachtvervoerders. Het documenteert de transportdienst, de vrachtkostenwaarde, herkomst- en bestemmingsgemeenten (`cMunIni` / `cMunFim`), en de vrachtprijs (`vTPrest`). In tegenstelling tot NF-e gebruikt CT-e `cteProc` als rootelement en verwijst het naar gekoppelde NF-e-documenten.

## Waar vindt u het

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformation, Extraction paths, Preview). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

| Component | Status |
|-----------|--------|
| Voorbeeld | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

Dit zijn de stappen die DocBits voor dit formaat biedt. Ze certificeren geen digitale handtekening of acceptatie door een belastingautoriteit of netwerk. Test representatieve bestanden van uw eigen handelspartners vóór de ingebruikname.

## Standaard Voorbeeld

<figure><img src="../../../../../../.gitbook/assets/brazil-cte-preview.png" alt="Brazil CT-e voorbeeld in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een BRAZIL CT-E document</p></figcaption></figure>

## Veldmapping

De tabellen tonen waar DocBits elke waarde in het XML-bestand leest (de kolom XPath). De meeste lezers hebben alleen de eerste en de laatste kolom nodig: het DocBits-veld en de opmerking.

### Kopvelden

| DocBits Veld | Bron XPath | Opmerkingen |
|---|---|---|
| `invoice_id` | `//*[local-name()='ide']/*[local-name()='nCT']` | CT-e-nummer |
| `invoice_date` | `//*[local-name()='ide']/*[local-name()='dhEmi']` | ISO 8601 met BRT-offset |
| `currency` | Vast: `BRL` | Altijd Braziliaanse Real |
| `total_amount` | `//*[local-name()='vPrest']/*[local-name()='vTPrest']` | Totale waarde van de transportdienst |
| `net_amount` | `//*[local-name()='vPrest']/*[local-name()='vRec']` | Te ontvangen bedrag |
| `tax_amount` | `//*[local-name()='ICMS']//*[local-name()='vICMS']` | ICMS op transportdienst |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']` | Naam van de vervoerder (transportadora) |
| `supplier_id` | `//*[local-name()='emit']/*[local-name()='CNPJ']` | CNPJ van de vervoerder |
| `buyer_name` | `//*[local-name()='dest']/*[local-name()='xNome']` | Naam van de geadresseerde (destinatário) |
| `buyer_id` | `//*[local-name()='dest']/*[local-name()='CNPJ']` | CNPJ van de geadresseerde |

> CT-e bevat geen regelitemtabel — de transportdienst is een enkelvoudige kosten op documentniveau.

## Classificatieregel

DocBits detecteert BRAZIL CT-E documenten via:

```
http://www.portalfiscal.inf.br/cte
```

in de XML-naamruimte (rootelement `<cteProc>`).

## Gerelateerd

- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL NFC-E](brazil-nfce.md)
- [BRAZIL NFS-E](brazil-nfse.md)
- [Ondersteunde elektronische documenten](./)

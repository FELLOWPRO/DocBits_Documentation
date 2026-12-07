---
description: BRAZIL NFC-E ondersteuning voor elektronische documenten in DocBits
---

# 🇧🇷 BRAZIL NFC-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Voordat u op dit formaat vertrouwt.** Brazilië heeft meerdere documentfamilies met verschillende schema's: NF-e (goederen, model 55), NFC-e (retail, model 65), CT-e (transport, model 57) en NFS-e (diensten). Kies de pagina die past bij de modelcode of de naamruimte van uw bestand. Landenoverzicht: [Brazilië](brazil.md).
{% endhint %}

| Eigenschap | Waarde |
|------------|--------|
| **Land / Regio** | Brazilië |
| **Documenttypen** | Consumentenfactuur (Nota Fiscal de Consumidor Eletrônica) |
| **Formaat** | XML |
| **Standaard** | NFC-e 4.0 (retail / kassafactuur voor eindconsumenten) |
| **Taal** | `pt_BR` |

NFC-e (Nota Fiscal de Consumidor Eletrônica, `<mod>65</mod>`) is de Braziliaanse elektronische factuur voor retailverkopen aan eindconsumenten. Het deelt het NF-e XML-schema (naamruimte `nfeProc`) maar gebruikt modelcode 65. NFC-e documenten bevatten doorgaans een CPF (persoonlijk belastingnummer) voor de koper in plaats van een CNPJ, en bevatten geen PIS/COFINS per regel voor eenvoudige retailtransacties.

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

<figure><img src="../../../../../../.gitbook/assets/brazil-nfe-preview.png" alt="Voorbeeld van een Braziliaanse NF-e in DocBits"><figcaption><p>Voorbeeld van een Braziliaanse NF-e. NFC-e gebruikt hetzelfde XML-schema als NF-e, dus DocBits rendert het met dezelfde soort lay-out.</p></figcaption></figure>

## Veldmapping

De tabellen tonen waar DocBits elke waarde in het XML-bestand leest (de kolom XPath). De meeste lezers hebben alleen de eerste en de laatste kolom nodig: het DocBits-veld en de opmerking.

### Kopvelden

| DocBits Veld | Bron XPath | Opmerkingen |
|---|---|---|
| `invoice_id` | `//*[local-name()='ide']/*[local-name()='nNF']` | Nota Fiscal-nummer |
| `invoice_date` | `//*[local-name()='ide']/*[local-name()='dhEmi']` | ISO 8601 met BRT-offset |
| `currency` | Vast: `BRL` | Altijd Braziliaanse Real |
| `total_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vNF']` | Totale NFC-e-waarde |
| `net_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vProd']` | Subtotaal producten |
| `tax_amount` | `//*[local-name()='ICMSTot']/*[local-name()='vICMS']` | ICMS-belastingtotaal |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']` | Naam van de retailer |
| `supplier_id` | `//*[local-name()='emit']/*[local-name()='CNPJ']` of `CPF` | CNPJ of CPF |
| `buyer_name` | `//*[local-name()='dest']/*[local-name()='xNome']` | Naam van de consument |
| `buyer_id` | `//*[local-name()='dest']/*[local-name()='CPF']` of `CNPJ` | CPF (particulier) of CNPJ |

### Regelitemtabel (`INVOICE_TABLE`)

Rijpad: `//*[local-name()='det']`

| Kolom | Relatief XPath | Opmerkingen |
|---|---|---|
| `POSITION` | `@nItem` | Volgnummer van het item |
| `ITEM_CODE` | `*[local-name()='prod']/*[local-name()='cProd']` | Productcode |
| `DESCRIPTION` | `*[local-name()='prod']/*[local-name()='xProd']` | Productomschrijving |
| `NCM_CODE` | `*[local-name()='prod']/*[local-name()='NCM']` | NCM douaneclassificatie |
| `CFOP_CODE` | `*[local-name()='prod']/*[local-name()='CFOP']` | Fiscale operatiecode |
| `UNIT` | `*[local-name()='prod']/*[local-name()='uCom']` | Meeteenheid |
| `QUANTITY` | `*[local-name()='prod']/*[local-name()='qCom']` | Commerciële hoeveelheid |
| `UNIT_PRICE` | `*[local-name()='prod']/*[local-name()='vUnCom']` | Eenheidsprijs |
| `TOTAL_AMOUNT` | `*[local-name()='prod']/*[local-name()='vProd']` | Regeltotaal |
| `ICMS_AMOUNT` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='vICMS']` | ICMS-belasting per regel |
| `VAT_RATE` | `*[local-name()='imposto']/*[local-name()='ICMS']//*[local-name()='pICMS']` | ICMS-tarief (%) |

## Classificatieregel

DocBits detecteert BRAZIL NFC-E documenten via het patroon `<mod>65</mod>` binnen de XML met naamruimte `http://www.portalfiscal.inf.br/nfe`.

## Gerelateerd

- [BRAZIL NF-E](brazil-nfe.md)
- [BRAZIL CT-E](brazil-cte.md)
- [BRAZIL NFS-E](brazil-nfse.md)
- [Ondersteunde elektronische documenten](./)

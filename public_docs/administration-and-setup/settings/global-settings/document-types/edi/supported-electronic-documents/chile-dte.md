---
description: Ondersteuning voor CHILE DTE elektronische documenten in DocBits
---

# 🇨🇱 CHILE DTE

{% hint style="info" %}
**Controleer dit voordat u op dit formaat vertrouwt.** Selecteer het bedrijfsdocumenttype voordat u de velden controleert. Facturen, creditnota’s en leveringsinformatie gebruiken verschillende toewijzingen. Landenoverzicht: [Chili](chile.md).
{% endhint %}

| Eigenschap | Waarde |
|----------|-------|
| **Land / Regio** | Chili |
| **Documenttypen** | Factuur, Creditnota, Debetnota, Afleveringsbon |
| **Formaat** | XML |
| **Standaard** | DTE (Documento Tributario Electrónico), SII |
| **Locale** | `es_CL` |

DTE (Documento Tributario Electrónico) is de Chileense standaard voor elektronische fiscale documenten, gereguleerd door de Servicio de Impuestos Internos (SII). Alle DTE-documenten delen de namespace `http://www.sii.cl/SiiDte`. DocBits detecteert automatisch het DTE-typecode (`TipoDTE`) en routeert naar de juiste extractieregels:

| Typecode | Documenttype |
|-----------|--------------|
| 33 | Factura Electrónica (Factuur) |
| 34 | Factura No Afecta o Exenta (Vrijgestelde factuur) |
| 52 | Guía de Despacho (Afleveringsbon) |
| 56 | Nota de Débito (Debetnota) |
| 61 | Nota de Crédito (Creditnota) |

## Waar u het vindt

Open **Instellingen → Documentverwerking → Documenttypen**, selecteer het documenttype en open **E-Doc**. Daar ziet u de drie stappen die DocBits voor dit formaat uitvoert (Transformation, Extraction Paths, Preview). Zie [Elektronische documenten en EDI-configuratie](../README.md).

## Wat DocBits biedt

| Component | Status |
| --- | --- |
| Voorbeeld | ✅ Ondersteund |
| Veldextractie | ✅ Ondersteund |
| Transformatie | ✅ Ondersteund |

Dit zijn de stappen die DocBits voor dit formaat biedt. Ze certificeren geen digitale handtekening en geen acceptatie door een belastingautoriteit of netwerk. Test vóór de livegang representatieve bestanden van uw eigen handelspartners.

## Standaardvoorbeeld

<figure><img src="../../../../../../.gitbook/assets/chile-dte-preview.png" alt="Voorbeeld van Chile DTE-factuur in DocBits"><figcaption><p>Standaard DocBits-voorbeeld voor een CHILE DTE FACTURA (type 33)</p></figcaption></figure>

## Veldtoewijzing

De tabellen laten zien waar DocBits elke waarde in het XML-bestand leest (kolom XPath). De meeste lezers hebben alleen de eerste en de laatste kolom nodig: het DocBits-veld en de bijbehorende opmerking.

### Kopvelden

| DocBits-veld | Bron-XML-element | Opmerkingen |
|---|---|---|
| `invoice_id` | `Folio` | Folionummer van het document |
| `invoice_date` | `FchEmis` | Emissiedatum ISO 8601 |
| `due_date` | `FchVenc` | Vervaldatum |
| `currency` | Vast: `CLP` | Altijd Chileense peso |
| `total_amount` | `MntTotal` | Totaalbedrag inclusief btw |
| `net_amount` | `MntNeto` | Netto belastbaar bedrag |
| `tax_amount` | `IVA` | BTW-bedrag (standaardtarief 19%) |
| `supplier_name` | `RznSoc` (Emisor) | Bedrijfsnaam afzender |
| `supplier_id` | `RUTEmisor` | RUT van de afzender (bijv. `76123456-7`) |
| `supplier_address` | `DirOrigen` | Adres van de afzender |
| `supplier_city` | `CiudadOrigen` | Stad van de afzender |
| `supplier_country` | Vast: `CL` | Altijd Chili |
| `buyer_name` | `RznSocRecep` | Bedrijfsnaam ontvanger |
| `buyer_id` | `RUTRecep` | RUT van de ontvanger |
| `buyer_address` | `DirRecep` | Adres van de ontvanger |
| `buyer_city` | `CiudadRecep` | Stad van de ontvanger |
| `buyer_country` | Vast: `CL` | Altijd Chili |

### Regeltabel (`INVOICE_TABLE`)

Regelpad: `Detalle`

| Kolom | Bron-XML-element | Opmerkingen |
|---|---|---|
| `POSITION` | `NroLinDet` | Regelnummer |
| `DESCRIPTION` | `NmbItem` | Omschrijving van het artikel |
| `QUANTITY` | `QtyItem` | Hoeveelheid |
| `UNIT` | `UnmdItem` | Maateenheid |
| `UNIT_PRICE` | `PrcItem` | Eenheidsprijs exclusief btw |
| `VAT_RATE` | `TasaIVA` (uit de kop) | BTW-tarief in % (meestal 19%) |
| `VAT` | Berekend | BTW per regel |
| `NET_AMOUNT` | `MontoItem` | Regeltotaal |

## Classificatieregels

DocBits detecteert Chile DTE-documenten door de XML-namespace en `TipoDTE` te vergelijken:

| Elektronisch documenttype | Patroon |
|--------------------------|---------|
| CHILE DTE FACTURA | `http://www.sii.cl/SiiDte` + `<TipoDTE>33</TipoDTE>` |
| CHILE DTE FACTURA ELECTRONICA | `http://www.sii.cl/SiiDte` + `<TipoDTE>34</TipoDTE>` |
| CHILE DTE GUIA DESPACHO | `http://www.sii.cl/SiiDte` + `<TipoDTE>52</TipoDTE>` |
| CHILE DTE NOTA CREDITO | `http://www.sii.cl/SiiDte` + `<TipoDTE>61</TipoDTE>` |

Het envelop-element is `<EnvioDTE>` en elke DTE is verpakt in `<DTE><Documento>`.

## Zie ook

- [eDocs-formaten, versies en landengidsen](README.md)
- [Ondersteunde elektronische documenten](./)

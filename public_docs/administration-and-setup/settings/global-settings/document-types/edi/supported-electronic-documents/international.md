---
description: "Internationale vermeldingen omvatten Peppol BIS 3.0, UBL 2.1, zuivere CII, EDI, INVOIC02, cXML, OCI, BOD en SPS Commerce RSX 7.7.4."
---

# Internationaal

Deze pagina toont de e-documentformaten van Internationaal die DocBits heeft geconfigureerd, de exacte formaatlabels waarop u in de instellingen kunt zoeken en welke configuratiecomponenten er voor elk formaat bestaan. Hoe u een formaat controleert en test, staat beschreven in het [overzicht](README.md#een-formaat-in-uw-organisatie-controleren).

[Alle landen en ondersteuningsomvang](README.md)

## Uitlegvideo per land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/nl.mp4" %}

[Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/nl.vtt)

## Varianten en versiebeperkingen

Internationale vermeldingen omvatten Peppol BIS 3.0, UBL 2.1, zuivere CII, EDI, INVOIC02, cXML, OCI, BOD en SPS Commerce RSX 7.7.4.

**Syntaxis:** UBL / CII / EDI / cXML

Toewijzingen voor facturen, orders, antwoorden en verzendberichten staan los van elkaar. Bestandsverwerking biedt op zichzelf geen Peppol-toegangspunt of verbinding met handelspartners.

De tabellen weerspiegelen een configuratiecontrole van oktober 2026. Ze tonen de beschikbare regels en configuratiecomponenten; ze vormen geen certificering van elk bestand, elke wettelijke vereiste of een productie-uitrol. Zie [hoe u de componentenmatrix leest](README.md#de-componentenmatrix-in-de-landengidsen-lezen).

## Wat de formaatfamilies zijn

- **Peppol BIS 3.0 en de overige Peppol-vermeldingen:** documenten volgens de zakelijke Peppol-specificaties (factuur, order, orderbevestiging, verzendbericht), gebaseerd op UBL XML.
- **UBL 2.1 en zuivere CII:** twee XML-syntaxen voor elektronische facturen en creditnota’s. De zuivere CII-vermeldingen staan per release (D16B tot en met D24B) en voor EU- en niet-EU-varianten in de lijst.
- **EDI en INVOIC02:** klassieke EDI-berichten voor inkooporders, orderbevestigingen en facturen.
- **cXML en OCI:** formaten voor inkooporders en orderbevestigingen die worden gebruikt door inkoopsystemen en punch-out-catalogi.
- **BOD:** Business Object Documents (inkooporder). De vermelding `BOD` heeft alleen classificatie; `PURCHASE ORDER BOD` heeft alle componenten.
- **SPS Commerce RSX 7.7.4:** een XML-formaat voor handelspartners; de documenttypen staan in de matrix.

## Onderzochte regels en componenten

| Exact formaatlabel | Documenttype | Beschikbare componenten (C / T / P / E) |
| --- | --- | --- |
| `BOD` | `PURCHASE_ORDER` | C / — / — / — |
| `CXML ORDER CONFIRMATION` | `ORDER_CONFIRMATION` | C / T / P / E |
| `CXML PURCHASE ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `EDI` | `PURCHASE_ORDER` | C / T / P / E |
| `EDI` | `ORDER_CONFIRMATION` | C / T / P / E |
| `EDI` | `INVOICE` | C / T / P / E |
| `INVOIC02` | `INVOICE` | C / T / P / E |
| `OCI CATALOG ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `PEPPOL BIS 3.0` | `INVOICE` | C / T / P / E |
| `PEPPOL DESPATCH ADVICE 3.0` | `DELIVERY_NOTE` | C / T / P / E |
| `PEPPOL ORDER 3.0` | `PURCHASE_ORDER` | C / T / P / E |
| `PEPPOL ORDER RESPONSE 3.0` | `ORDER_CONFIRMATION` | C / T / P / E |
| `PURCHASE ORDER BOD` | `PURCHASE_ORDER` | C / T / P / E |
| `PURE CII D16B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D16B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D16B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D16B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D22B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D22B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D22B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D22B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D23B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D23B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D23B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D23B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D24B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D24B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D24B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D24B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII V1 EU` | `INVOICE` | C / T / P / E |
| `PURE CII V1 EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII V1 NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII V1 NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER_ACKNOWLEDGMENT` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `ADVANCE_SHIP_NOTICE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `INVOICE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER_CHANGE` | C / T / P / E |
| `UBL 2.1` | `INVOICE` | C / T / P / E |
| `UBL 2.1 CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `UBL 2.1 DESPATCH ADVICE` | `DELIVERY_NOTE` | C / T / P / E |
| `UBL 2.1 ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `UBL 2.1 ORDER RESPONSE` | `ORDER_CONFIRMATION` | C / T / P / E |

C = classificatie, T = Transformation, P = Preview, E = Extraction Paths. Een streepje betekent dat voor dit formaat en documenttype geen eigen component is gemeld. Details: [de componentenmatrix lezen](README.md#de-componentenmatrix-in-de-landengidsen-lezen).

## Zoek de toewijzing in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-international-nl.png" alt="E-Doc-lijst in Instellingen met UBL 2.1 en de bijbehorende configuratiecomponenten"><figcaption><p>Het representatieve formaat in de E-Doc-lijst met de bijbehorende configuratiecomponenten. Andere versies staan in de matrix.</p></figcaption></figure>

## Test vóór de uitrol

Test een representatief bronbestand voordat u op een formaat vertrouwt, zoals beschreven in [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren).

## Gerelateerde formaatreferentie

- [INVOIC02](invoic02.md)
- [🇪🇺 PEPPOL BIS 3.0](peppol-bis-3-0.md)
- [SPS COMMERCE RSX 7.7.4](sps-commerce-rsx-7-7-4.md)
- [UBL 2.1](ubl-2-1.md)

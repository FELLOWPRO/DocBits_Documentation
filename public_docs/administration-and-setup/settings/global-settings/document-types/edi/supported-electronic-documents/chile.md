---
description: "Chile DTE heeft vermeldingen voor facturen, creditnota’s en verzenddocumenten."
---

# Chili

Deze pagina toont de e-documentformaten van Chili die DocBits heeft geconfigureerd, de exacte formaatlabels waarop u in de instellingen kunt zoeken en welke configuratiecomponenten er voor elk formaat bestaan. Hoe u een formaat controleert en test, staat beschreven in het [overzicht](README.md#een-formaat-in-uw-organisatie-controleren).

[Alle landen en ondersteuningsomvang](README.md)

## Uitlegvideo per land

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/nl.mp4" %}

[Ondertitels (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/nl.vtt)

## Varianten en versiebeperkingen

Chile DTE heeft vermeldingen voor facturen, creditnota’s en verzenddocumenten.

**Syntaxis:** XML

Selecteer het bedrijfsdocumenttype voordat u de velden controleert. Facturen, creditnota’s en leveringsinformatie gebruiken verschillende toewijzingen.

De tabellen weerspiegelen een configuratiecontrole van oktober 2026. Ze tonen de beschikbare regels en configuratiecomponenten; ze vormen geen certificering van elk bestand, elke wettelijke vereiste of een productie-uitrol. Zie [hoe u de componentenmatrix leest](README.md#de-componentenmatrix-in-de-landengidsen-lezen).

## Onderzochte regels en componenten

| Exact formaatlabel | Documenttype | Beschikbare componenten (C / T / P / E) |
| --- | --- | --- |
| `CHILE DTE FACTURA` | `INVOICE` | C / T / P / E |
| `CHILE DTE GUIA DESPACHO` | `DELIVERY_NOTE` | C / T / P / E |
| `CHILE DTE NOTA CREDITO` | `CREDIT_NOTE` | C / T / P / E |

C = classificatie, T = Transformation, P = Preview, E = Extraction Paths. Een streepje betekent dat voor dit formaat en documenttype geen eigen component is gemeld. Details: [de componentenmatrix lezen](README.md#de-componentenmatrix-in-de-landengidsen-lezen).

### Aanvullende configuratielabels

Deze labels hebben configuratievermeldingen, maar geen zelfstandige classificatieregel in de onderzochte catalogus. Een algemene familie of een verfijning van de formaatidentiteit kan een compatibele route selecteren. Alleen hun aanwezigheid bewijst niet dat deze publicatie of dit profiel automatisch wordt gedetecteerd.

- `CHILE DTE`
- `CHILE FACTURA ELECTRONICA`

## Zoek de toewijzing in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-chile-nl.png" alt="E-Doc-lijst in Instellingen met CHILE DTE FACTURA en de bijbehorende configuratiecomponenten"><figcaption><p>Het representatieve formaat in de E-Doc-lijst met de bijbehorende configuratiecomponenten. Andere versies staan in de matrix.</p></figcaption></figure>

## Test vóór de uitrol

Test een representatief bronbestand voordat u op een formaat vertrouwt, zoals beschreven in [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren).

## Gerelateerde formaatreferentie

- [🇨🇱 CHILE DTE](chile-dte.md)

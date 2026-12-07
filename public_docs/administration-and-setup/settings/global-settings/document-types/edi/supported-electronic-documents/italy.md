---
description: "FatturaPA is de geconfigureerde Italiaanse familie."
---

# Italië

Met deze gids ziet u welke e-factuurformaten DocBits voor Italië heeft geconfigureerd, welke versies en syntaxen de vermeldingen omvatten en waar u ze in de instellingen vindt. Ook leest u wat u moet controleren voordat u een binnenkomende e-factuur uit Italië test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

FatturaPA is de geconfigureerde Italiaanse familie.

**Syntaxis:** XML

Het familielabel certificeert niet elke FatturaPA-versie of verzending via SDI. Controleer het bronschema en de vereisten van de ontvanger.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds classificeren via een factuurtoewijzing; test dus een creditnota en controleer het opgeslagen documenttype.

| Formaat | Documenttype |
| --- | --- |
| `FATTURAPA` | Factuur |

## Videorondleiding

Deze korte video laat de formaatkeuze en de configuratie voor Italië zien.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_italy/v2/nl.mp4" %}

## Een formaat in uw organisatie controleren

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daaruit de opgegeven versie of het profiel af. Open vervolgens **Instellingen → Documentverwerking → Documenttypen → Factuur → E-Doc** en zoek naar het exacte formaatlabel uit de bovenstaande tabel. De algemene werkwijze, inclusief testen en veilig activeren, staat beschreven in [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, wordt uitgelegd onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

- [🇮🇹 FATTURAPA](fatturapa.md)
- [FatturaPA: een attribuut op factuurregels tonen](../faktura.md)

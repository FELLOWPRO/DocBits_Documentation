---
description: "Facturae heeft algemene vermeldingen en vermeldingen voor 3.2, 3.2.1 en 3.2.2."
---

# Spanje

Gebruik deze gids om te zien welke e-factuurformaten DocBits voor Spanje heeft geconfigureerd, welke versies en syntaxis de vermeldingen omvatten en waar u ze in de instellingen vindt. De gids vertelt u wat u moet controleren voordat u een binnenkomende e-factuur uit Spanje test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

Facturae heeft algemene vermeldingen en vermeldingen voor 3.2, 3.2.1 en 3.2.2.

**Syntaxis:** XML

Controleer de naamruimte en schemaversie. Gegevensextractie uit een ondertekend XML-bestand verifieert op zichzelf niet de handtekening of acceptatie door FACe.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier de componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds classificeren via een factuurtoewijzing; test daarom een creditnota en controleer het opgeslagen documenttype.

| Formaat | Documenttype |
| --- | --- |
| `FACTURAE` | Factuur |
| `FACTURAE 3.2` | Factuur |
| `FACTURAE 3.2.1` | Factuur |
| `FACTURAE 3.2.2` | Factuur |

## Videorondleiding

Deze korte video loopt door de formaatselectie en de configuratie voor Spanje.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/nl.mp4" %}

## Controleer een formaat in uw organisatie

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daarin de gedeclareerde versie of het profiel. Open daarna **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc** en zoek naar het exacte formaatlabel uit de tabel hierboven. De algemene werkwijze, inclusief testen en veilig activeren, staat onder [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, wordt uitgelegd onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

- [🇪🇸 FACTURAE](facturae.md)

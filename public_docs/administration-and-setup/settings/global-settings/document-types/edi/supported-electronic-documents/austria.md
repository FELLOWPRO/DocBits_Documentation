---
description: "ebInterface 4.3, 5.0, 6.0 en 6.1 hebben afzonderlijke vermeldingen."
---

# Oostenrijk

Gebruik deze gids om te zien welke e-factuurformaten DocBits voor Oostenrijk heeft geconfigureerd, welke versies en syntaxen de vermeldingen dekken en waar u ze in de instellingen vindt. Ze vertelt u wat u moet controleren voordat u een inkomende e-factuur uit Oostenrijk test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

ebInterface 4.3, 5.0, 6.0 en 6.1 hebben afzonderlijke vermeldingen.

**Syntaxis:** XML

Stem de XML-naamruimte af op de geconfigureerde versie. Een andere naamruimte kan een andere toewijzing vereisen.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier de componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds via een Invoice-mapping classificeren; test dus een creditnota en controleer het opgeslagen documenttype.

| Formaat | Documenttype |
| --- | --- |
| `EBINTERFACE 4.3` | Factuur |
| `EBINTERFACE 5.0` | Factuur |
| `EBINTERFACE 6.0` | Factuur |
| `EBINTERFACE 6.1` | Factuur |

## Videowalkthrough

Deze korte video loopt de formaatselectie en de configuratie voor Oostenrijk door.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/nl.mp4" %}

## Een formaat in uw organisatie controleren

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daaruit de gedeclareerde versie of het profiel af. Open daarna **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc** en zoek het exacte formaatlabel uit de bovenstaande tabel. De algemene werkwijze, inclusief testen en veilig activeren, staat beschreven onder [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, staat onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

- [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)

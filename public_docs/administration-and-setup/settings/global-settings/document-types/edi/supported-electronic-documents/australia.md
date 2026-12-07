---
description: "PINT A-NZ heeft regelvermeldingen voor facturen en creditnota’s die met Nieuw-Zeeland worden gedeeld."
---

# Australië

Gebruik deze gids om te zien welke e-factuurformaten DocBits voor Australië heeft geconfigureerd, welke versies en syntaxen de vermeldingen dekken en waar u ze in de instellingen vindt. Ze vertelt u wat u moet controleren voordat u een inkomende e-factuur uit Australië test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

PINT A-NZ heeft regelvermeldingen voor facturen en creditnota’s die met Nieuw-Zeeland worden gedeeld.

**Syntaxis:** UBL XML

Het actieve familielabel heeft geen vast PINT-versienummer. Controleer de aanpassings- en profielidentificaties; aflevering via een netwerk is een afzonderlijke integratie.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier de componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds via een Invoice-mapping classificeren; test dus een creditnota en controleer het opgeslagen documenttype.

| Formaat | Documenttype |
| --- | --- |
| `PINT A-NZ` | Creditnota |
| `PINT A-NZ` | Factuur |

## Videowalkthrough

Deze korte video loopt de formaatselectie en de configuratie voor Australië door.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/nl.mp4" %}

## Een formaat in uw organisatie controleren

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daaruit de gedeclareerde versie of het profiel af. Open daarna **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc** en zoek het exacte formaatlabel uit de bovenstaande tabel. De algemene werkwijze, inclusief testen en veilig activeren, staat beschreven onder [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, staat onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

- [🇦🇺 AUNZ PINT](aunz-pint.md)
- [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
- [🇦🇺 PINT A-NZ](pint-a-nz.md)

---
description: "EHF Invoice 3.0 staat vermeld naast EHF Order, Order Response en Despatch Advice."
---

# Noorwegen

Met deze gids ziet u welke e-factuurformaten DocBits voor Noorwegen heeft geconfigureerd, welke versies en syntaxen de vermeldingen omvatten en waar u ze in de instellingen vindt. Ook leest u wat u moet controleren voordat u een binnenkomende e-factuur uit Noorwegen test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

EHF Invoice 3.0 staat vermeld naast EHF Order, Order Response en Despatch Advice.

**Syntaxis:** UBL XML

Kies de toewijzing voor het werkelijke bedrijfsdocument. Een order of verzendbericht is geen factuur.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds classificeren via een factuurtoewijzing; test dus een creditnota en controleer het opgeslagen documenttype.

| Formaat | Documenttype |
| --- | --- |
| `EHF DESPATCH ADVICE` | Leveringsbon |
| `EHF INVOICE 3.0` | Factuur |
| `EHF ORDER` | Inkooporder |
| `EHF ORDER RESPONSE` | Orderbevestiging |

## Videorondleiding

Deze korte video laat de formaatkeuze en de configuratie voor Noorwegen zien.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_norway/v2/nl.mp4" %}

## Een formaat in uw organisatie controleren

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daaruit de opgegeven versie of het profiel af. Open vervolgens **Instellingen → Documentverwerking → Documenttypen → Factuur → E-Doc** en zoek naar het exacte formaatlabel uit de bovenstaande tabel. De algemene werkwijze, inclusief testen en veilig activeren, staat beschreven in [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, wordt uitgelegd onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

- [🇳🇴 EHF INVOICE 3.0](ehf-invoice-3-0.md)

---
description: "XRechnung heeft dertien versies van 1.0 tot 3.0.2, elk in CII en UBL (26 versie- en syntaxislabels), plus afzonderlijke CII-creditnota's voor de laatste drie versies. ZUGFeRD omvat oudere profielen en 2.5-vermeldingen voor CII en UBL."
---

# Duitsland

Met deze gids ziet u welke e-factuurformaten DocBits voor Duitsland heeft geconfigureerd, welke versies en syntaxen de vermeldingen omvatten en waar u ze in de instellingen vindt. Ook leest u wat u moet controleren voordat u een binnenkomende e-factuur uit Duitsland test.

[Alle landen en ondersteuningsomvang](README.md)

## Varianten en versiebeperkingen

XRechnung heeft dertien versielabels van 1.0 tot 3.0.2, elk in CII en UBL. ZUGFeRD omvat oudere profielen en 2.5-vermeldingen voor CII en UBL.

**Syntaxis:** CII / UBL / PDF + XML

Syntaxis, publicatieversie en profiel zijn verschillende keuzes. Leid geen Factur-X-publicatie af uit de gedeelde 1p0-markering.

## Formaten en componenten

Elk formaat in de tabel heeft alle vier componenten (herkenning, Transformation, Preview en Extraction Paths) geconfigureerd. Het documenttype is het type waaronder de configuratie wordt opgezocht. Een Transformation kan een creditnota nog steeds classificeren via een factuurtoewijzing; test dus een creditnota en controleer het opgeslagen documenttype.

### XRechnung

XRechnung is de Duitse standaard voor elektronische facturen aan overheidsinstanties en hun leveranciers. De standaard is gebaseerd op EN 16931 en bestaat in twee syntaxen: **CII** en **UBL**. DocBits heeft voor elke onderstaande versie in beide syntaxen een formaatlabel (26 labels). Voor de versies 3.0, 3.0.1 en 3.0.2 heeft het CII-formaat ook een afzonderlijke vermelding voor creditnota's, waarmee het totaal op 29 labels komt.

| Versie | Wat het is | CII | UBL | CII-creditnota | Praktische opmerking |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Vroege release | Ja | Ja | - | Bewaard voor oudere documenten. |
| 1.1 | Vroege release | Ja | Ja | - | Bewaard voor oudere documenten. |
| 1.2 | Vroege release | Ja | Ja | - | Bewaard voor oudere documenten. |
| 1.2.1 | Vroege release | Ja | Ja | - | Bewaard voor oudere documenten. |
| 1.2.2 | Vroege release | Ja | Ja | - | Bewaard voor oudere documenten. |
| 2.0 | Ingrijpende herstructurering met bijgewerkte validatieregels | Ja | Ja | - | Vorige generatie. |
| 2.0.1 | Foutenherstel voor 2.0 | Ja | Ja | - | Vorige generatie. |
| 2.1 | Uitgebreidere Schematron-validatieregels | Ja | Ja | - | Vorige generatie. |
| 2.2 | Aanvullende bedrijfsregels | Ja | Ja | - | Vorige generatie. |
| 2.3 | Afstemming op Peppol | Ja | Ja | - | Vorige generatie. |
| 3.0 | Huidige generatie, afgestemd op de nieuwste updates van EN 16931 | Ja | Ja | Ja | Gebruik voor nieuwe documenten, tenzij uw leverancier een eerdere versie stuurt. |
| 3.0.1 | Onderhoudsrelease van 3.0 (correcties, bijgewerkte bedrijfsregels en Schematron-validatie) | Ja | Ja | Ja | Zelfde familie als 3.0. |
| 3.0.2 | Onderhoudsrelease van 3.0 (correcties, bijgewerkte bedrijfsregels en Schematron-validatie) | Ja | Ja | Ja | Zelfde familie als 3.0. |

De versie die een leverancier heeft gebruikt, staat in de XML (customization identifier). Gebruik de versie uit het bestand, niet de versie die u verwacht, wanneer u het bijbehorende formaatlabel zoekt. Het formaatlabel waarop u in Settings zoekt, heeft de vorm `XRECHNUNG <versie> <CII of UBL>`, bijvoorbeeld `XRECHNUNG 3.0.2 UBL`.

Veldtoewijzing en configuratie worden beschreven in het [XRechnung-overzicht](../xrechnung/README.md) en in [XRechnung-veldtoewijzing](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Standaardvoorbeelden

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Standaardvoorbeeld in DocBits van een XRechnung-factuur in CII-syntaxis"><figcaption><p>Standaardvoorbeeld in DocBits van een XRechnung-CII-factuur (de opmaak van het voorbeeld is voor alle versies gelijk).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Standaardvoorbeeld in DocBits van een XRechnung-factuur in UBL-syntaxis"><figcaption><p>Standaardvoorbeeld in DocBits van een XRechnung-UBL-factuur (de opmaak van het voorbeeld is voor alle versies gelijk).</p></figcaption></figure>

### XRechnung-orderdocumenten

| Formaat | Documenttype |
| --- | --- |
| `XRECHNUNG ORDER` | Inkooporder |
| `XRECHNUNG ORDER RESPONSE` | Orderbevestiging |

### ZUGFeRD en overige

| Formaat | Documenttype |
| --- | --- |
| `EDNA UTILITY CII` | Factuur |
| `ZUGFERD 1.0 BASIC` | Factuur |
| `ZUGFERD 1.0 COMFORT` | Factuur |
| `ZUGFERD 1.0 EXTENDED` | Factuur |
| `ZUGFERD 2.2` | Factuur |
| `ZUGFERD 2.3.2` | Factuur |
| `ZUGFERD 2.4` | Factuur |
| `ZUGFERD 2.5 CII` | Factuur |
| `ZUGFERD 2.5 UBL` | Factuur |

<details>

<summary>Aanvullende configuratielabels</summary>

Deze labels hebben configuratievermeldingen, maar geen zelfstandige herkenningsregel. Een algemene familie of identiteitsverfijning kan een compatibele route selecteren. Alleen hun aanwezigheid bewijst niet dat deze publicatie of dit profiel automatisch wordt gedetecteerd.

- `ZUGFERD 1.0`
- `ZUGFERD 2.1 BASIC`
- `ZUGFERD 2.1 BASIC WL`
- `ZUGFERD 2.1 EN16931`
- `ZUGFERD 2.1 EXTENDED`
- `ZUGFERD 2.1 MINIMUM`
- `ZUGFERD 2.2 BASIC`
- `ZUGFERD 2.2 BASIC WL`
- `ZUGFERD 2.2 EN16931`
- `ZUGFERD 2.2 EXTENDED`
- `ZUGFERD 2.2 MINIMUM`
- `ZUGFERD 2.3`
- `ZUGFERD 2.3 BASIC`
- `ZUGFERD 2.3 BASIC WL`
- `ZUGFERD 2.3 EN16931`
- `ZUGFERD 2.3 EXTENDED`
- `ZUGFERD 2.3 MINIMUM`
- `ZUGFERD 2.3.2 BASIC`
- `ZUGFERD 2.3.2 BASIC WL`
- `ZUGFERD 2.3.2 EN16931`
- `ZUGFERD 2.3.2 EXTENDED`
- `ZUGFERD 2.3.2 MINIMUM`
- `ZUGFERD 2.4 BASIC`
- `ZUGFERD 2.4 BASIC WL`
- `ZUGFERD 2.4 EN16931`
- `ZUGFERD 2.4 EXTENDED`
- `ZUGFERD 2.4 MINIMUM`
- `ZUGFERD 2.5 CII BASIC`
- `ZUGFERD 2.5 CII BASIC WL`
- `ZUGFERD 2.5 CII EN16931`
- `ZUGFERD 2.5 CII EXTENDED`
- `ZUGFERD 2.5 CII MINIMUM`
- `ZUGFERD 2.5 UBL BASIC`
- `ZUGFERD 2.5 UBL BASIC WL`
- `ZUGFERD 2.5 UBL EN16931`
- `ZUGFERD 2.5 UBL EXTENDED`
- `ZUGFERD 2.5 UBL MINIMUM`

</details>

Voor de regels over Factur-X- en ZUGFeRD-versienummers, zie [Factur-X / ZUGFeRD: verzin geen publicatieversie](README.md#factur-x--zugferd-verzin-geen-publicatieversie).

## Videorondleiding

Deze korte video laat de formaatkeuze en de configuratie voor Duitsland zien.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/nl.mp4" %}

## Een formaat in uw organisatie controleren

Bewaar de oorspronkelijke XML (of de PDF met ingesloten XML) en lees daaruit de opgegeven versie of het profiel af. Open vervolgens **Instellingen → Documentverwerking → Documenttypen → Factuur → E-Doc** en zoek naar het exacte formaatlabel uit de bovenstaande tabel. De algemene werkwijze, inclusief testen en veilig activeren, staat beschreven in [Een formaat in uw organisatie controleren](README.md#een-formaat-in-uw-organisatie-controleren). Wat de componenten betekenen, wordt uitgelegd onder [De ondersteuningsmatrix correct lezen](README.md#de-ondersteuningsmatrix-correct-lezen).

## Gerelateerde formaatreferentie

<details>

<summary>Detailpagina’s per formaat</summary>

- [🇩🇪 XRECHNUNG, alle versies 1.0 tot 3.0.2 (CII en UBL)](germany.md#xrechnung)
- [ZUGFeRD-overzicht en configuratie](../zugferd/README.md)
- [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
- [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
- [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
- [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
- [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>

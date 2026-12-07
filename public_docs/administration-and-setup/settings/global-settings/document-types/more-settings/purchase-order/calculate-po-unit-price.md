# Bereken PO-eenheidsprijs

## **Overzicht**

Normaal vergelijkt DocBits de factuurprijs met de eenheidsprijs die bij de inkooporder hoort. Met deze instelling berekent DocBits in plaats daarvan de eenheidsprijs van elke inkooporderregel uit het nettobedrag en de hoeveelheid van de regel. Dit is handig wanneer de eenheidsprijs in de inkooporder (in Infor ERP / SAP) afwijkt van de prijs op de factuur, bijvoorbeeld doordat in de inkooporder een korting op de eenheidsprijs wordt toegepast terwijl de factuur de korting op het nettobedrag toepast.

## **Activeringsstappen**

1.  Navigeer naar **Instellingen → Documentverwerking → Documenttypen**.

2.  Selecteer het gewenste documenttype en klik op **Meer Instellingen**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-nl.png" alt="Toegang tot de aanvullende instellingen van het documenttype Factuur."><figcaption><p>Toegang tot de aanvullende instellingen van het documenttype Factuur.</p></figcaption></figure>
3.  Schakel in de sectie **Inkooporder** de optie **Calculate PO Unit Price** in.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-nl.png" alt="Sectie Inkooporder in Meer Instellingen met de optie Calculate PO Unit Price"><figcaption><p>De optie <strong>Calculate PO Unit Price</strong> in de sectie Inkooporder.</p></figcaption></figure>

## Hoe de prijs wordt berekend

Zodra de instelling is geactiveerd, wordt de eenheidsprijs van een inkooporderregel als volgt berekend:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

waarbij het **regelbedrag** als volgt wordt gekozen:

| De inkooporderregel bevat                                                                      | Gebruikt regelbedrag                   |
| ---------------------------------------------------------------------------------------------- | -------------------------------------- |
| een **nettobedrag** (`extended_amount`) dat groter is dan 0 en niet boven het regeltotaal ligt  | het nettobedrag                        |
| geen nettobedrag, of een nettobedrag boven het regeltotaal                                      | het **totaal** van de regel (`total_amount`) |
| geen positief bedrag, of geen positieve hoeveelheid                                             | er wordt niets berekend, de PO-prijs blijft |

Waarom het nettobedrag voorrang heeft: het ERP stuurt het netto regelbedrag en neemt **belastingen en kosten er bovenop** mee in het regeltotaal. Een belast totaal door de hoeveelheid delen geeft een bruto eenheidsprijs, en elke factuur die netto is geprijsd zou dan als _eenheidsprijs te laag gematcht_ verschijnen terwijl hij correct is. Het rekenvoorbeeld hieronder toont het verschil.

Een nettobedrag dat **groter** is dan het regeltotaal kan geen nettobedrag zijn, dus in dat geval wordt het totaal gebruikt.

**Unit Price Per** is de hoeveelheid waarop de prijs betrekking heeft, bijvoorbeeld 100 wanneer een prijs per 100 stuks wordt opgegeven. Een waarde van 0 of een lege waarde telt als 1.

{% hint style="info" %}
De berekende prijs wordt opgeslagen bij de inkoopordergegevens op het document, en hij wordt **opnieuw berekend telkens wanneer het document wordt gematcht** (Auto PO Match, handmatige match, matchen bij opslaan). Een document dat is gematcht voordat de instelling werd gewijzigd, neemt de nieuwe prijs dus over bij de volgende match — de inkooporder hoeft niet opnieuw te worden geladen.
{% endhint %}

## Rekenvoorbeeld

Een inkooporderregel met hoeveelheid 9, nettobedrag 879,84 en een regeltotaal van 954,63 (inclusief 8,5 % belasting), met Unit Price Per = 1:

| Basis van het bedrag | Berekening | Eenheidsprijs |
| --- | --- | --- |
| Netto regelbedrag | 879,84 ÷ 9 × 1 | 97,76 |
| Totaal inclusief 8,5 % belasting | 954,63 ÷ 9 × 1 | 106,07 |

Voor de vergelijking met een netto geprijsde factuur is in dit voorbeeld de netto eenheidsprijs van 97,76 nodig.

## Gerelateerde instellingen

* [Regels voor het matchen van inkooporders](purchase-order-matching-rules.md) — de regels vergelijken de **effectieve** eenheidsprijs, wat deze berekende prijs is wanneer de instelling aan staat.
* [Instellingen voor inkoopordertolerantie](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — hoeveel de factuurprijs mag afwijken van de berekende prijs.

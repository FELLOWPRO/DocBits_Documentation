# Geval 4, 5: Hoeveelheid binnen tolerantie, Eenheidsprijs buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur valt binnen de tolerantie, maar de eenheidsprijs ligt buiten het aanvaardbare tolerantiebereik. Dit verschil in de eenheidsprijs is echter beoordeeld en goedgekeurd door de bevoegde autoriteiten.

## Actie:

De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de inkooporder en past eventuele noodzakelijke regelkosten toe om het verschil te compenseren.

## Voorbeeld:

**Purchase Order (PO):**

Quantity: 100 units

Eenheidsprijs: $10.00 per eenheid

Total Amount: $1,000.00

**Invoice Received:**

Aantal: 100 eenheden (binnen tolerantie)

Eenheidsprijs: $11.00 per eenheid (buiten tolerantie van ±5%)

Total Amount: $1,100.00

**Tolerance Levels:**

Quantity Tolerance: ±2%

Tolerantie per eenheidsprijs: ±5% (verwacht bereik: $9.50 tot $10.50)

**Approval:**

* De eenheidsprijs van $11.00 valt buiten het tolerantiebereik, maar is handmatig goedgekeurd door de betreffende afdeling.

Aangezien de hoeveelheid binnen de tolerantie valt, maar de eenheidsprijs buiten de tolerantie valt (toch goedgekeurd), doet de voorbeeldmapping het volgende:

1. **Pas de eenheidsprijs aan**: De voorbeeldmapping past de eenheidsprijs terug aan de eenheidsprijs van PO aan, omdat de afwijking is goedgekeurd:

* **Aangepaste eenheidsprijs = $10.00 per eenheid**

* **Aangepast totaalbedrag = 100 eenheden × $10.00 per eenheid = $1,000.00**

2. **Pas regeltoeslagen toe voor het verschil**: Omdat de goedgekeurde eenheidsprijs van $11.00 hoger is dan de PO eenheidsprijs van $10.00, past de voorbeeldmapping regeltoeslagen toe om rekening te houden met dit verschil:

* **Bedrag regelkosten = (goedgekeurde eenheidsprijs factuur - PO eenheidsprijs) × hoeveelheid**

* **Bedrag regeltoeslagen = ($11.00 - $10.00) × 100 eenheden = $100.00**

3. **De factuur verwerken**: De voorbeeldmapping verwerkt de factuur met:

* **Base Amount:** $1,000.00

* **Line Charge:** $100.00

* **Totaal verwerkt bedrag:** $1,100.00

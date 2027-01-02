# Geval 4, 5: Hoeveelheid binnen tolerantie, Eenheidsprijs buiten tolerantie (Goedgekeurd)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur valt binnen de tolerantie, maar de eenheidsprijs ligt buiten het aanvaardbare tolerantiebereik. Dit verschil in de eenheidsprijs is echter beoordeeld en goedgekeurd door de bevoegde autoriteiten.

## Actie:

De voorbeeldmapping past de eenheidsprijs aan zodat deze overeenkomt met de inkooporder en past eventuele noodzakelijke regelkosten toe om het verschil te compenseren.

## Voorbeeld:

**Inkooporder:**

Hoeveelheid: 100 eenheden

Eenheidsprijs: 10,00 USD per eenheid

Totaalbedrag: 1.000,00 USD

**Ontvangen factuur:**

Hoeveelheid: 100 eenheden (binnen tolerantie)

Eenheidsprijs: 11,00 USD per eenheid (buiten tolerantie van ±5%)

Totaalbedrag: 1.100,00 USD

**Tolerantiegrenzen:**

Tolerantie voor de hoeveelheid: ±2%

Tolerantie voor de eenheidsprijs: ±5% (verwacht bereik: 9,50 USD tot 10,50 USD)

**Goedkeuring:**

* De eenheidsprijs van 11,00 USD valt buiten het tolerantiebereik, maar is handmatig goedgekeurd door de betreffende afdeling.

Aangezien de hoeveelheid binnen de tolerantie valt, maar de eenheidsprijs buiten de tolerantie valt (toch goedgekeurd), doet de voorbeeldmapping het volgende:

1. **Pas de eenheidsprijs aan**: De voorbeeldmapping gebruikt de eenheidsprijs van de inkooporder, omdat de afwijking is goedgekeurd:

* **Aangepaste eenheidsprijs = 10,00 USD per eenheid**

* **Aangepast totaalbedrag = 100 eenheden × 10,00 USD per eenheid = 1.000,00 USD**

2. **Pas regeltoeslagen toe voor het verschil**: Omdat de goedgekeurde eenheidsprijs van 11,00 USD hoger is dan de eenheidsprijs op de inkooporder van 10,00 USD, past de voorbeeldmapping regeltoeslagen toe om rekening te houden met dit verschil:

* **Regeltoeslag = (goedgekeurde eenheidsprijs factuur - eenheidsprijs op de inkooporder) × hoeveelheid**

* **Regeltoeslag = (11,00 USD - 10,00 USD) × 100 eenheden = 100,00 USD**

3. **De factuur verwerken**: De voorbeeldmapping verwerkt de factuur met:

* **Basisbedrag:** 1.000,00 USD

* **Regeltoeslag:** 100,00 USD

* **Totaal verwerkt bedrag:** 1.100,00 USD

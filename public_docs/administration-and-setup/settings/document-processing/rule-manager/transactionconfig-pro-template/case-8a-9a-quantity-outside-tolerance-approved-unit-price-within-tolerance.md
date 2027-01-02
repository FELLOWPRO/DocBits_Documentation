# Geval 8a, 9a: Hoeveelheid buiten tolerantie (Goedgekeurd), Eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur valt buiten de aanvaardbare tolerantie maar is goedgekeurd, terwijl de eenheidsprijs binnen de tolerantie blijft.

## Actie:

De voorbeeldmapping accepteert de goedgekeurde hoeveelheid en de eenheidsprijs volgens de factuur en verwerkt de transactie dienovereenkomstig.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 150 eenheden
  * Eenheidsprijs: 12,00 USD per eenheid
  * Totaalbedrag: 1.800,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 160 eenheden — 6,67% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is goedgekeurd.
  * Eenheidsprijs: 12,00 USD per eenheid (binnen de tolerantie)
  * Totaalbedrag: 1.920,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien de hoeveelheid (160 eenheden) de aanvaardbare tolerantielimiet overschrijdt, maar is goedgekeurd, en de eenheidsprijs (12,00 USD) binnen het aanvaardbare bereik ligt, doet de voorbeeldmapping het volgende:

1. **Accepteer de goedgekeurde hoeveelheid:** De voorbeeldmapping bevestigt dat de hoeveelheid is goedgekeurd ondanks dat deze buiten het normale tolerantiebereik ligt.
2. **Accepteer de eenheidsprijs:** De eenheidsprijs van 12,00 USD per eenheid valt binnen de aanvaardbare tolerantie en wordt daarom geaccepteerd als gefactureerd.
3. **Verwerk de transactie:** De voorbeeldmapping berekent het totaalbedrag met behulp van de goedgekeurde hoeveelheid en eenheidsprijs:
   * **Totaalbedrag = Hoeveelheid × Eenheidsprijs**
   * **Totaalbedrag = 160 eenheden × 12,00 USD per eenheid = 1.920,00 USD**
4. **De factuur voltooien:** De voorbeeldmapping verwerkt de factuur met een totaalbedrag van 1.920,00 USD, wat de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs weergeeft.

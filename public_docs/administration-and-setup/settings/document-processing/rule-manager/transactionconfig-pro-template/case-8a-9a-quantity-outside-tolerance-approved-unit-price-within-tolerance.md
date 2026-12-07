# Geval 8a, 9a: Hoeveelheid buiten tolerantie (Goedgekeurd), Eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Het aantal op de factuur valt buiten de aanvaardbare tolerantie maar is goedgekeurd, terwijl de eenheidsprijs binnen de tolerantie blijft.

## Actie:

De voorbeeldmapping accepteert de goedgekeurde hoeveelheid en de eenheidsprijs volgens de factuur en verwerkt de transactie dienovereenkomstig.

## Voorbeeld:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $12.00 per unit
  * Total Amount: $1,800.00
* **Invoice Received:**
  * Quantity: 160 units — 6.67% above the PO value, outside the configured ±5% tolerance; approved.
  * Unit Price: $12.00 per unit (within tolerance)
  * Total Amount: $1,920.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Aangezien de hoeveelheid (160 eenheden) de aanvaardbare tolerantielimiet overschrijdt, maar is goedgekeurd, en de eenheidsprijs ($12.00) binnen het aanvaardbare bereik ligt, doet de voorbeeldmapping het volgende:

1. **Accepteer de goedgekeurde hoeveelheid:** De voorbeeldmapping bevestigt dat de hoeveelheid is goedgekeurd ondanks dat deze buiten het normale tolerantiebereik ligt.
2. **Accepteer de eenheidsprijs:** De eenheidsprijs van $12.00 per eenheid valt binnen de aanvaardbare tolerantie en wordt daarom geaccepteerd als gefactureerd.
3. **Verwerk de transactie:** De voorbeeldmapping berekent het totaalbedrag met behulp van de goedgekeurde hoeveelheid en eenheidsprijs:
   * **Total Amount = Quantity × Unit Price**
   * **Total Amount = 160 units × $12.00 per unit = $1,920.00**
4. **De factuur voltooien:** De voorbeeldmapping verwerkt de factuur met een totaalbedrag van $1,920.00, wat de goedgekeurde hoeveelheid en de geaccepteerde eenheidsprijs weergeeft.

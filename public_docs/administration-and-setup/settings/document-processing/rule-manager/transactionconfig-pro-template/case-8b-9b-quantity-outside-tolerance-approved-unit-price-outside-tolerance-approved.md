# Geval 8b, 9b: Hoeveelheid en eenheidsprijs buiten tolerantie, beide goedgekeurd

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Zowel de hoeveelheid als de eenheidsprijs vallen buiten het tolerantiebereik, maar zijn goedgekeurd.

## Actie:

De voorbeeldmapping verwerkt de transactie met behulp van de factuurwaarden voor zowel de hoeveelheid als de eenheidsprijs, waarbij eventuele noodzakelijke aanpassingen of regelkosten worden toegepast.

## Voorbeeld:

* **Inkooporder:**
  * Hoeveelheid: 200 eenheden
  * Eenheidsprijs: 25,00 USD per eenheid
  * Totaalbedrag: 5.000,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 220 eenheden — 10% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±5%. De afwijking is goedgekeurd.
  * Eenheidsprijs: 27,00 USD per eenheid — 8% boven de waarde op de inkooporder, buiten de ingestelde tolerantie van ±2%. De afwijking is goedgekeurd.
  * Totaalbedrag: 5.940,00 USD
* **Tolerantiegrenzen:**
  * Tolerantie voor de hoeveelheid: ±5%
  * Tolerantie voor de eenheidsprijs: ±2%

Aangezien zowel de hoeveelheid (220 eenheden) als de eenheidsprijs (27,00 USD) buiten de aanvaardbare tolerantiegrenzen vallen, maar wel zijn goedgekeurd, doet de voorbeeldmapping het volgende:

1. **Accepteer de goedgekeurde hoeveelheid:** De voorbeeldmapping accepteert de gefactureerde hoeveelheid van 220 eenheden zoals deze is goedgekeurd, ondanks dat deze buiten het tolerantiebereik ligt.
2. **Accepteer de goedgekeurde eenheidsprijs:** De voorbeeldmapping accepteert de gefactureerde eenheidsprijs van 27,00 USD per eenheid zoals deze is goedgekeurd, ondanks dat deze buiten het tolerantiebereik ligt.
3. **Bereken het totaalbedrag:** De voorbeeldmapping berekent het totaalbedrag op basis van de goedgekeurde factuurwaarden:
   * **Totaalbedrag = Hoeveelheid × Eenheidsprijs**
   * **Totaalbedrag = 220 eenheden × 27,00 USD per eenheid = 5.940,00 USD**
4. **Pas noodzakelijke aanpassingen of regeltoeslagen toe:** Indien van toepassing kan de voorbeeldmapping eventuele extra regeltoeslagen of aanpassingen toepassen op basis van het beleid van de organisatie voor het verwerken van goedgekeurde afwijkingen.
5. **De factuur verwerken:** De voorbeeldmapping verwerkt de factuur met behulp van de goedgekeurde waarden voor zowel de hoeveelheid als de eenheidsprijs, en voltooit de transactie voor een totaalbedrag van 5.940,00 USD.

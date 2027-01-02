# Geval 6: Hoeveelheid binnen tolerantie, prijs onder de grens (afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario

De hoeveelheid ligt binnen de tolerantie, maar de gefactureerde eenheidsprijs ligt onder het toegestane bereik en de prijsafwijking is niet goedgekeurd.

## Voorbeeldactie

Een mapping die na afwijzing de PO-prijs gebruikt, zou de hoeveelheid behouden en de gefactureerde eenheidsprijs vervangen door de PO-prijs. Of het verschil leidt tot een correctie, debetnota, creditnota of geen afzonderlijk document, hangt af van de actieve mapping en goedkeuringsbesluiten. Extra kosten op kopniveau gelden alleen als deze expliciet zijn geconfigureerd.

## Voorbeeld

* **Inkooporder (PO):**
  * Hoeveelheid: 100 eenheden
  * Eenheidsprijs: 10,00 USD per eenheid
  * Totaal: 1.000,00 USD
* **Ontvangen factuur:**
  * Hoeveelheid: 100 eenheden — werkelijke afwijking 0%, binnen de geconfigureerde tolerantie van ±2%.
  * Eenheidsprijs: 9,00 USD — werkelijke prijsafwijking -10%, buiten de geconfigureerde tolerantie van ±1%; afgewezen.
  * Totaal: 900,00 USD
* **Geconfigureerde toleranties:**
  * Hoeveelheid: ±2%
  * Eenheidsprijs: ±1%

Voor deze voorbeeldmapping:

1. Wijs de gefactureerde eenheidsprijs van 9,00 USD af, omdat de afwijking buiten de tolerantie valt en niet is goedgekeurd.
2. Gebruik de PO-eenheidsprijs van 10,00 USD.
3. Bereken het voorbeeldtotaal opnieuw: **100 eenheden × 10,00 USD = 1.000,00 USD**.
4. Bereken het verschil met teken als factuurtotaal min herberekend totaal: **900,00 USD - 1.000,00 USD = -100,00 USD**.
5. Pas de geconfigureerde exportmapping en het goedkeuringsbesluit toe. De waarde -100,00 USD is een verschil met teken en geen onvoorwaardelijke opdracht om een creditnota uit te geven. De mapping bepaalt bedrag, teken en documenttype van een eventuele correctie.

Dit voorbeeld betekent niet dat een creditnota automatisch een te laag gefactureerd bedrag herstelt. Controleer vóór gebruik van de regel de gewenste boekhoudkundige verwerking in de actieve exportmapping.

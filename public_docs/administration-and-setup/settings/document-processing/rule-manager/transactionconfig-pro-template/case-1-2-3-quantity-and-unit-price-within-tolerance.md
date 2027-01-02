# Geval 1, 2, 3: Hoeveelheid en eenheidsprijs binnen tolerantie

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, exportmapping en goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario:

Zowel de hoeveelheid als de eenheidsprijs op de factuur liggen binnen een acceptabel tolerantiebereik vergeleken met de inkooporder.

## Actie:

De voorbeeldmapping accepteert de factuurwaarden en berekent het totaalbedrag op basis van de opgegeven hoeveelheid en eenheidsprijs.

## Voorbeeld:

**Inkooporder:**

Hoeveelheid: 100 eenheden

Eenheidsprijs: 10,00 USD per eenheid

Totaalbedrag: 1.000,00 USD

**Ontvangen factuur:**

Hoeveelheid: 101 eenheden — 1% boven de waarde op de inkooporder, binnen de ingestelde tolerantie van ±2%.

Eenheidsprijs: 10,05 USD per eenheid — 0,5% boven de waarde op de inkooporder, binnen de ingestelde tolerantie van ±1%.

Totaalbedrag: 1.015,05 USD

**Tolerantiegrenzen:**

Tolerantie voor de hoeveelheid: ±2%

Tolerantie voor de eenheidsprijs: ±1%


Omdat de hoeveelheid (101 eenheden) en de eenheidsprijs (10,05 USD) beide binnen de aanvaardbare tolerantieniveaus vallen in vergelijking met de inkooporder, doet de voorbeeldmapping het volgende:


1. **Accepteer de factuurwaarden:** De hoeveelheid en eenheidsprijs op de factuur worden als geldig geaccepteerd omdat ze binnen de gedefinieerde tolerantiegrenzen vallen.

2. **Bereken het totale bedrag:** Het totale bedrag wordt berekend met behulp van de geaccepteerde waarden:

* Totaalbedrag = Hoeveelheid × Eenheidsprijs

* Totaalbedrag = 101 eenheden × 10,05 USD per eenheid = 1.015,05 USD

3. **De factuur verwerken:** De factuur wordt verwerkt met een totaalbedrag van 1.015,05 USD en de financiële gegevens worden dienovereenkomstig bijgewerkt.

# Geval 15: Regelkosten per eenheid buiten tolerantie (afgewezen)

{% hint style="info" %}
Dit is een illustratief voorbeeld van een geconfigureerde mapping, geen standaardgedrag. De werkelijke resultaten hangen af van uw actieve regels, de exportmapping en de goedkeuringsbesluiten. Zie het [overzicht](README.md).
{% endhint %}

## Scenario

De kosten per eenheid op een kostenregel vallen buiten de tolerantie en de afwijking is niet goedgekeurd. Dit geval betreft regelkosten, geen kosten op kopniveau.

## Voorbeeldactie

Een mapping die na afwijzing de PO-kosten gebruikt, zou de gefactureerde kosten per eenheid vervangen door de PO-waarde. Elke afzonderlijke correctie, debetnota of creditnota hangt af van de exportmapping en goedkeuringsbesluiten.

## Voorbeeld

* **Inkooporder (PO):**
  * Regelkosten per eenheid: 4,00 USD
  * Hoeveelheid: 1.500 eenheden
  * Totale regelkosten: 6.000,00 USD
* **Ontvangen factuur:**
  * Regelkosten per eenheid: 5,00 USD — 25% boven de PO-waarde, buiten de geconfigureerde tolerantie van ±5%; afgewezen.
  * Hoeveelheid: 1.500 eenheden
  * Totale regelkosten: 7.500,00 USD
* **Geconfigureerde tolerantie:** Kosten per eenheid ±5%.

Voor deze voorbeeldmapping:

1. Wijs de gefactureerde kosten van 5,00 USD per eenheid af, omdat de afwijking van 25% de tolerantie van ±5% overschrijdt en niet is goedgekeurd.
2. Gebruik de PO-kosten van 4,00 USD per eenheid.
3. Bereken de totale regelkosten opnieuw: **1.500 eenheden × 4,00 USD = 6.000,00 USD**.
4. Bereken het te veel gefactureerde bedrag: **7.500,00 USD - 6.000,00 USD = 1.500,00 USD**.
5. Pas de geconfigureerde verwerking van het verschil toe. Een creditnota van 1.500,00 USD is een mogelijke uitkomst van de mapping en geen gegarandeerde systeemactie. Bedrag, teken, documenttype en uitgifte hangen af van de actieve regels, exportmapping en goedkeuringen.

Valideer de mapping voor regelkosten en de resulterende boekhoudkundige documenten voordat u dit scenario in productie gebruikt.

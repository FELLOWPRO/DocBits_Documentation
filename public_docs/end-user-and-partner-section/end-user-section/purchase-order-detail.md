# Details van een inkooporder

Is de hele bestelling binnen? Vergelijk per regel de bestelde hoeveelheid met de ontvangen hoeveelheid. Zie je een verschil, controleer dan de gegevens in de voorvertoning van het oorspronkelijke document.

## Een inkooporder openen

1. Open het overzicht van de inkooporders via het hoofdmenu.
2. Zoek op inkoopordernummer of gebruik de filters om de lijst te beperken.
3. Kies in de juiste regel de actie om de inkooporder te bekijken. Zoek naar het oogpictogram of de kolom met acties.

Controleer het inkoopordernummer in de titel voordat je de regels vergelijkt.

<figure><img src="../../.gitbook/assets/purchase-order-detail-nl.png" alt="Nederlandse inkooporder met acht velden en kolommen voor de bestelde en ontvangen hoeveelheid en de prijzen"><figcaption><p>Bovenaan staan de ordergegevens, daaronder de kolomkoppen. De waarden zijn afgeschermd. De afzonderlijke regels en het oorspronkelijke document vallen buiten beeld.</p></figcaption></figure>

## Ordergegevens

| Veld | Betekenis |
| --- | --- |
| **Bestelstatus** | Huidige status, bijvoorbeeld OPEN voor een openstaande inkooporder. |
| **Inkoopordernummer** | Uniek nummer van de inkooporder. |
| **Besteldatum** | Datum waarop de bestelling is geplaatst. |
| **Gewenste leverdatum** | Leverdatum die in de inkooporder is gevraagd. |
| **Totaalbedrag** | Waarde van de hele inkooporder. |
| **Naam van de verzendpartij** | Dit veld toont de naam van de ontvanger van de levering. De huidige veldnaam kan verwarrend zijn. |
| **Magazijn** | Magazijn waarvoor de goederen zijn besteld. |
| **Geocoderen** | Locatiecode van het magazijn. |

## Orderregels controleren

Elke regel staat voor één onderdeel van de bestelling. Een groen vinkje naast de ontvangen hoeveelheid geeft aan dat de volledige hoeveelheid voor die regel binnen is.

| Kolom | Betekenis |
| --- | --- |
| **Status** | Status van de regel, bijvoorbeeld OPEN. |
| **Regelnummer** | Nummer van de regel in de inkooporder. |
| **Artikel-ID** | Intern artikelnummer. |
| **Leveranciersartikel-ID** | Artikelnummer dat de leverancier gebruikt. |
| **Beschrijving** | Naam van het product of de dienst. |
| **Hoeveelheid** | Aantal bestelde eenheden. |
| **Ontvangen hoeveelheid** | Aantal eenheden dat al binnen is. |
| **Eenheidsprijs** | Prijs per eenheid. |
| **Totaalbedrag** | Waarde van deze regel. |

### Kosten per regel

Als een deel van de vracht- of verwerkingskosten aan een regel is toegewezen, staat er een kostenpictogram in de eerste kolom. Selecteer het om de tabel met de kosten-ID, het bedrag, de kostensoort en het bijbehorende inkoopordernummer te tonen of te verbergen. Zonder toegewezen kosten verschijnt er geen pictogram.

DocBits leest de kosten uit de inkooporder. Hoe je deze bedragen met de factuur vergelijkt, lees je in [Hulpmiddelen voor het afstemmen van inkooporders](purchase-order-matching/purchase-order-matching-tools.md) en [Totale kosten vergelijken](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Voorvertoning van het document

Vergelijk de uitgelezen waarden met de PDF van de oorspronkelijke inkooporder. Zie je de voorvertoning niet naast de ordergegevens, scrol dan verder tot onder de orderregels.

## Inkooporder niet gevonden

Als het nummer in het webadres niet bij een inkooporder van je organisatie hoort, meldt DocBits dat er geen gegevens zijn gevonden. Ga terug naar het [overzicht van de inkooporders](purchase-order-dashboard.md) en open de order vanuit de lijst.

## Meer informatie

- [Overzicht van de inkooporders](purchase-order-dashboard.md) om orders te zoeken en te filteren
- [Inkooporders afstemmen](purchase-order-matching/README.md) om een factuur met een inkooporder te vergelijken

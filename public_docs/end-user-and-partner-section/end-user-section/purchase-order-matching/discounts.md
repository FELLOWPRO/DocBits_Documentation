# Korting

## **Overzicht**

Als uw geëxtraheerde tabel de **Korting** of **Kortingspercentage** kolom bevat, zal **DocBits** automatisch de bijbehorende korting toepassen op de eenheidsprijs tijdens de verwerking in het [**Inkooporder Matching scherm**.](.)

## Uitzonderingen

Kortingen worden niet automatisch toegepast wanneer de Meerdere Matches functie wordt gebruikt. Meer informatie over de Meerdere Matches functie is [hier](.#meerdere-matches) te vinden.

## Korting Berekening

De **Korting** is een bedrag voor de hele regel. DocBits deelt het door de hoeveelheid en trekt het resultaat van de eenheidsprijs af:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Voorbeeld: hoeveelheid 10, eenheidsprijs 100, korting 100. De verlaagde eenheidsprijs is 100 - 100 / 10 = 90.

## Kortingspercentage Berekening

Wanneer er een **Kortingspercentage** aanwezig is, wordt de verlaagde eenheidsprijs berekend met behulp van de volgende formule:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Berekening van de Korting per eenheid

Wanneer er een **Korting per eenheid** aanwezig is, trekt DocBits deze rechtstreeks van de eenheidsprijs af:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

De voorbeelden op deze pagina gaan uit van prijseenheid 1. De korting per eenheid heeft betrekking op dezelfde prijseenheid als de eenheidsprijs.

## Afronding

Alle verlaagde eenheidsprijsresultaten worden afgerond op vier decimalen voor consistentie in downstream verwerking.

# Korting

## **Overzicht**

Als uw geëxtraheerde tabel de **Discount** of **Discount Percentage** kolom bevat, zal **DocBits** automatisch de bijbehorende korting toepassen op de Unit Price tijdens de verwerking in het [**Purchase Order Matching scherm**](../purchase-order-matching/README.md).

## Uitzonderingen

Kortingen worden niet automatisch toegepast wanneer de multi-matchfunctie wordt gebruikt. Meer informatie over de multi-matchfunctie vindt u in [Purchase Order Matching](../purchase-order-matching/README.md#meer-dan-één-regel-per-match).

## Korting berekenen

De **Discount** is een bedrag voor de hele regel. DocBits deelt het door de hoeveelheid en trekt het resultaat van de eenheidsprijs af:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Voorbeeld: hoeveelheid 10, eenheidsprijs 100, korting 100. De verlaagde eenheidsprijs is 100 - 100 / 10 = 90.

## Kortingspercentage berekenen

Wanneer er een **Discount Percentage** aanwezig is, wordt de verlaagde eenheidsprijs berekend met behulp van de volgende formule:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Korting per eenheid berekenen

Wanneer er een **Discount per Unit** aanwezig is, trekt DocBits deze rechtstreeks van de eenheidsprijs af:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

De voorbeelden op deze pagina gaan uit van prijseenheid 1. De korting per eenheid heeft betrekking op dezelfde prijseenheid als de eenheidsprijs.

## Afronding

Alle verlaagde eenheidsprijsresultaten worden afgerond op vier decimalen voor consistentie in downstream verwerking.

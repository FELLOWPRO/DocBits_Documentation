# Rabatte

## **Übersicht**

Wenn Ihre extrahierte Tabelle die Spalte **Discount** oder **Discount Percentage** enthält, wendet **DocBits** während der Verarbeitung im [**Purchase Order Matching-Bildschirm**](../purchase-order-matching/README.md) automatisch den entsprechenden Rabatt auf den Unit Price an.

## Ausnahmen

Rabatte werden nicht automatisch angewendet, wenn die Multi-Match-Funktion verwendet wird. Weitere Informationen zur Multi-Match-Funktion finden Sie in [Purchase Order Matching](../purchase-order-matching/README.md#mehr-als-eine-position-pro-abgleich).

## Rabattberechnung

Der **Discount** ist ein Betrag für die ganze Zeile. DocBits teilt ihn durch die Menge und zieht das Ergebnis vom Unit Price ab:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Beispiel: Menge 10, Unit Price 100, Rabatt 100. Der rabattierte Unit Price ist 100 - 100 / 10 = 90.

## Rabattprozentsatzberechnung

Wenn ein **Discount Percentage** vorhanden ist, wird der rabattierte Unit Price mit der folgenden Formel berechnet:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Berechnung des Rabatts pro Einheit

Wenn ein **Discount per Unit** vorhanden ist, zieht DocBits ihn direkt vom Unit Price ab:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Die Beispiele auf dieser Seite gehen von der Preiseinheit 1 aus. Der Discount per Unit bezieht sich auf dieselbe Preiseinheit wie der Unit Price.

## Rundung

Alle rabattierten Ergebnisse für den Unit Price werden auf vier Dezimalstellen gerundet, um Konsistenz in der nachgelagerten Verarbeitung zu gewährleisten.

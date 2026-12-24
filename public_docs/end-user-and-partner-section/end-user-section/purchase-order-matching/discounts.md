# Rabatte

## **Übersicht**

Wenn Ihre extrahierte Tabelle die **Rabatt**- oder **Rabattprozentsatz**-Spalte enthält, wird **DocBits** automatisch den entsprechenden Rabatt auf den Einzelpreis während der Verarbeitung im [**Bestellnummer-Abgleichsbildschirm**](README.md) anwenden.

## Ausnahmen

Rabatte werden nicht automatisch angewendet, wenn die Mehrfachabgleiche-Funktion verwendet wird. Weitere Informationen zur Mehrfachabgleiche-Funktion finden Sie [hier](README.md#mehrfachabgleiche).

## Rabattberechnung

Der **Rabatt** ist ein Betrag für die ganze Zeile. DocBits teilt ihn durch die Menge und zieht das Ergebnis vom Einzelpreis ab:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Beispiel: Menge 10, Einzelpreis 100, Rabatt 100. Der rabattierte Einzelpreis ist 100 - 100 / 10 = 90.

## Rabattprozentsatzberechnung

Wenn ein **Rabattprozentsatz** vorhanden ist, wird der rabattierte Einzelpreis mit der folgenden Formel berechnet:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Berechnung des Rabatts pro Einheit

Wenn ein **Rabatt pro Einheit** vorhanden ist, zieht DocBits ihn direkt vom Einzelpreis ab:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Die Beispiele auf dieser Seite gehen von der Preiseinheit 1 aus. Der Rabatt pro Einheit bezieht sich auf dieselbe Preiseinheit wie der Einzelpreis.

## Rundung

Alle rabattierten Einzelpreise werden auf vier Dezimalstellen gerundet, um Konsistenz in der nachgelagerten Verarbeitung zu gewährleisten.

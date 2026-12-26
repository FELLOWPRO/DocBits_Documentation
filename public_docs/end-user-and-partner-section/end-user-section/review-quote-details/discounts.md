# Sconti

## **Panoramica**

Se la tua tabella estratta contiene la colonna **Discount** o **Discount Percentage**, **DocBits** applicherà automaticamente lo sconto corrispondente al Unit Price durante l'elaborazione nella [**schermata Purchase Order Matching**](../purchase-order-matching/README.md).

## Eccezioni

Gli sconti non verranno applicati automaticamente quando viene utilizzata la funzione di abbinamenti multipli. Maggiori informazioni sulla funzione di abbinamenti multipli sono disponibili in [Purchase Order Matching](../purchase-order-matching/README.md#piu-righe-per-un-singolo-abbinamento).

## Calcolo dello sconto

Il **Discount** è un importo per l'intera riga. DocBits lo divide per la quantità e sottrae il risultato dal prezzo unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Esempio: quantità 10, prezzo unitario 100, sconto 100. Il prezzo unitario scontato è 100 - 100 / 10 = 90.

## Calcolo della percentuale di sconto

Quando è presente una **Discount Percentage**, il prezzo unitario scontato viene calcolato utilizzando la seguente formula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Calcolo dello sconto per unità

Quando è presente un **Discount per Unit**, DocBits lo sottrae direttamente dal prezzo unitario:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Gli esempi in questa pagina presuppongono un'unità di prezzo pari a 1. Lo sconto per unità si riferisce alla stessa unità di prezzo del prezzo unitario.

## Arrotondamento

Tutti i risultati del prezzo unitario scontato sono arrotondati a quattro decimali per coerenza nell'elaborazione successiva.

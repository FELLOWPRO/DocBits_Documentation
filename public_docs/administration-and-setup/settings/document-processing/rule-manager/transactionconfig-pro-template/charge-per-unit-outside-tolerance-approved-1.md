# Caso 14: Riga di addebito - Addebito per unità fuori tolleranza (approvato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito per unitàà è fuori tolleranza ma è stato approvato.

## Azione:

La mappatura di esempio accetta l'addebito per unitàà e applica gli addebiti approvati, elaborando la transazione di conseguenza.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito per unitàà: 4,50 USD
  * Quantità: 1.000 unità
  * Importo totale dell'addebito: 4.500,00 USD
* **Fattura ricevuta:**
  * Addebito per unitàà: 5,00 USD — 11,11% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; approvato.
  * Quantità: 1.000 unità
  * Importo totale dell'addebito: 5.000,00 USD
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito per unitàà: ±5%

Poiché l'addebito per unitàà (5,00 USD) è fuori dall'intervallo di tolleranza accettabile del 5% ma è stato approvato, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare l'addebito per unitàà approvato:** la mappatura di esempio accetta l'addebito fatturato per unitàà di 5,00 USD, perché è stato approvato nonostante superi il limite di tolleranza.
2. **Elaborare la transazione:** la mappatura di esempio elabora la fattura utilizzando l'addebito per unitàà approvato e la quantità:
   * **Importo totale dell'addebito = Quantità × Addebito per unitàà approvato**
   * **Importo totale dell'addebito = 1.000 unità × 5,00 USD = 5.000,00 USD**
3. **Finalizzare la fattura:** la mappatura di esempio elabora la transazione con gli addebiti approvati, che riflettono l'importo totale di 5.000,00 USD.

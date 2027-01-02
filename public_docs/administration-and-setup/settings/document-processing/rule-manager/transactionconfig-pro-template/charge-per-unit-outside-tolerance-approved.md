# Caso 14: Addebito di testata - Addebito per unità fuori tolleranza (approvato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito di testata per unitàà è fuori tolleranza ma è stato approvato.

## Azione:

La mappatura di esempio elabora l'addebito per unitàà approvato, applicandolo alla transazione.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito di testata per unitàà: 2,50 USD
  * Quantità: 2.000 unità
  * Importo totale dell'addebito di testata: 5.000,00 USD
* **Fattura ricevuta:**
  * Addebito di testata per unitàà: 3,00 USD — 20% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; approvato.
  * Quantità: 2.000 unità
  * Importo totale dell'addebito di testata: 6.000,00 USD
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito di testata per unitàà: ±5%

Poiché l'addebito di testata per unitàà (3,00 USD) supera l'intervallo di tolleranza accettabile del 5% ma è stato approvato, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare l'addebito di testata per unitàà approvato:** la mappatura di esempio accetta l'addebito di testata fatturato per unitàà di 3,00 USD, perché è stato approvato nonostante superi il limite di tolleranza.
2. **Elaborare l'addebito di testata:** la mappatura di esempio elabora la fattura utilizzando l'addebito per unitàà approvato e la quantità:
   * **Importo totale dell'addebito di testata = Quantità × Addebito di testata per unitàà approvato**
   * **Importo totale dell'addebito di testata = 2.000 unità × 3,00 USD = 6.000,00 USD**
3. **Finalizzare la fattura:** la mappatura di esempio elabora la transazione con gli addebiti approvati, che riflettono l'importo totale di 6.000,00 USD.

# Caso 14: Riga di addebito - Addebito per unità fuori tolleranza (approvato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito per unità è fuori tolleranza ma è stato approvato.

## Azione:

La mappatura di esempio accetta l'addebito per unità e applica gli addebiti approvati, elaborando la transazione di conseguenza.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito per unità: $4.50
  * Quantità: 1,000 unità
  * Importo totale dell'addebito: $4,500.00
* **Fattura ricevuta:**
  * Addebito per unità: $5.00 — 11,11% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; approvato.
  * Quantità: 1,000 unità
  * Importo totale dell'addebito: $5,000.00
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito per unità: ±5%

Poiché l'addebito per unità ($5.00) è fuori dall'intervallo di tolleranza accettabile del 5% ma è stato approvato, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare l'addebito per unità approvato:** la mappatura di esempio accetta l'addebito fatturato per unità di $5.00, perché è stato approvato nonostante superi il limite di tolleranza.
2. **Elaborare la transazione:** la mappatura di esempio elabora la fattura utilizzando l'addebito per unità approvato e la quantità:
   * **Importo totale dell'addebito = Quantità × Addebito per unità approvato**
   * **Importo totale dell'addebito = 1,000 unità × $5.00 = $5,000.00**
3. **Finalizzare la fattura:** la mappatura di esempio elabora la transazione con gli addebiti approvati, che riflettono l'importo totale di $5,000.00.

# Casi 12, 13: Riga di addebito - Addebito per unità entro la tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito per unitàà sulla fattura rientra nell'intervallo di tolleranza accettabile rispetto all'ordine di acquisto.

## Azione:

La mappatura di esempio accetta l'addebito per unitàà come fatturato ed elabora la transazione senza rettifiche.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito per unitàà: 5,00 USD
  * Quantità: 500 unità
  * Importo totale dell'addebito: 2.500,00 USD
* **Fattura ricevuta:**
  * Addebito per unitàà: 5,10 USD — 2% sopra il valore del PO, entro la tolleranza configurata di ±3%.
  * Quantità: 500 unità
  * Importo totale dell'addebito: 2.550,00 USD
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito per unitàà: ±3%

Poiché l'addebito per unitàà (5,10 USD) rientra nell'intervallo di tolleranza accettabile del 3% rispetto all'ordine di acquisto, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare l'addebito per unitàà:** la mappatura di esempio accetta l'addebito fatturato per unitàà di 5,10 USD, poiché rientra nel limite di tolleranza definito.
2. **Elaborare la transazione:** la mappatura di esempio elabora la fattura con l'importo totale dell'addebito calcolato in base all'addebito fatturato per unitàà e alla quantità:
   * **Importo totale dell'addebito = Quantità × Addebito per unitàà**
   * **Importo totale dell'addebito = 500 unità × 5,10 USD = 2.550,00 USD**
3. **Finalizzare la fattura:** la mappatura di esempio elabora la transazione senza alcuna rettifica, accettando la fattura così com'è.

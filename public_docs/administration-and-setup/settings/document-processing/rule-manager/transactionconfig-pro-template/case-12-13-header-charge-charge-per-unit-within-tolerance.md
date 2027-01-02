# Casi 12, 13: Addebito di testata - Addebito per unità entro la tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito di testata per unitàà rientra nell'intervallo di tolleranza accettabile rispetto all'ordine di acquisto.

## Azione:

La mappatura di esempio elabora l'addebito di testata come fatturato, applicandolo senza rettifiche.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito di testata per unitàà: 3,50 USD
  * Quantità: 1.200 unità
  * Importo totale dell'addebito di testata: 4.200,00 USD
* **Fattura ricevuta:**
  * Addebito di testata per unitàà: 3,55 USD — 1,43% sopra il valore del PO, entro la tolleranza configurata di ±2%.
  * Quantità: 1.200 unità
  * Importo totale dell'addebito di testata: 4.260,00 USD
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito di testata per unitàà: ±2%

Poiché l'addebito di testata per unitàà (3,55 USD) rientra nell'intervallo di tolleranza accettabile del 2% rispetto all'ordine di acquisto, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare l'addebito di testata per unitàà:** la mappatura di esempio accetta l'addebito di testata fatturato per unitàà di 3,55 USD, poiché rientra nel limite di tolleranza definito.
2. **Elaborare l'addebito di testata:** la mappatura di esempio elabora la fattura con l'importo totale dell'addebito di testata calcolato in base all'addebito fatturato per unitàà e alla quantità:
   * **Importo totale dell'addebito di testata = Quantità × Addebito di testata per unitàà**
   * **Importo totale dell'addebito di testata = 1.200 unità × 3,55 USD = 4.260,00 USD**
3. **Finalizzare la fattura:** la mappatura di esempio elabora la transazione senza alcuna rettifica, accettando la fattura così com'è.

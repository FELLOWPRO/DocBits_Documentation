# Caso 15: Addebito di testata - Addebito per unità fuori tolleranza (rifiutato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

L'addebito di testata per unitàà è fuori tolleranza e non è stato approvato.

## Azione:

La mappatura di esempio rettifica l'addebito di testata in modo che corrisponda all'ordine di acquisto, elabora la transazione di conseguenza e, se la mappatura di esportazione lo prevede, mappa la differenza su una nota di debito o di credito.

## Esempio:

* **Ordine di acquisto (PO):**
  * Addebito di testata per unitàà: 4,00 USD
  * Quantità: 1.500 unità
  * Importo totale dell'addebito di testata: 6.000,00 USD
* **Fattura ricevuta:**
  * Addebito di testata per unitàà: 5,00 USD — 25% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; rifiutato.
  * Quantità: 1.500 unità
  * Importo totale dell'addebito di testata: 7.500,00 USD
* **Livelli di tolleranza:**
  * Tolleranza dell'addebito di testata per unitàà: ±5%

Poiché l'addebito di testata per unitàà (5,00 USD) supera l'intervallo di tolleranza accettabile del 5% e non è stato approvato, la mappatura di esempio esegue le operazioni seguenti:

1. **Rifiutare l'addebito di testata fatturato per unitàà:** la mappatura di esempio non accetta l'addebito di testata fatturato per unitàà di 5,00 USD, perché lo scostamento supera il limite di tolleranza.
2. **Rettificare l'addebito di testata per unitàà:** la mappatura di esempio rettifica l'addebito per unitàà in modo che corrisponda all'ordine di acquisto originale o all'addebito per unitàà approvato:
   * Addebito di testata per unitàà rettificato = 4,00 USD (dal PO)
3. **Ricalcolare l'importo totale dell'addebito di testata:** la mappatura di esempio ricalcola l'importo totale dell'addebito in base all'addebito per unitàà rettificato:
   * **Importo totale corretto dell'addebito di testata = Quantità × Addebito di testata per unitàà rettificato**
   * **Importo totale corretto dell'addebito di testata = 1.500 unità × 4,00 USD = 6.000,00 USD**
4. **Mappare la differenza:** poiché il totale della fattura originale era superiore al totale corretto, l'importo addebitato in eccesso può essere mappato su una nota di debito o di credito, se la mappatura di esportazione lo prevede:
   * **Importo addebitato in eccesso = Totale della fattura originale - Importo totale corretto dell'addebito di testata**
   * **Importo addebitato in eccesso = 7.500,00 USD - 6.000,00 USD = 1.500,00 USD**
5. **Elaborare la fattura:** la mappatura di esempio elabora la fattura con l'importo totale corretto dell'addebito di 6.000,00 USD e, se mappato, tratta l'addebito in eccesso di 1.500,00 USD come nota di debito o di credito.

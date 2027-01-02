# Caso 7: Quantità entro la tolleranza, prezzo unitario fuori tolleranza (positivo, rifiutato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità rientra nella tolleranza, ma il prezzo unitario supera l'intervallo accettabile (tolleranza positiva) e non è approvato.

## Azione:

La mappatura di esempio rifiuta il prezzo unitario della fattura, lo rettifica in modo che corrisponda all'ordine di acquisto e, se la mappatura di esportazione lo prevede, mappa l'importo addebitato in eccesso su una nota di debito o di credito.

## Esempio:

* **Ordine di acquisto (PO):**
  * Quantità: 200 unità
  * Prezzo unitario: 15,00 USD per unitàà
  * Importo totale: 3.000,00 USD
* **Fattura ricevuta:**
  * Quantità: 198 unità — 1% sotto il valore del PO, entro la tolleranza configurata di ±2%.
  * Prezzo unitario: 17,00 USD per unitàà — 13,33% sopra il valore del PO, fuori dalla tolleranza configurata di ±1%; rifiutato.
  * Importo totale: 3.366,00 USD
* **Livelli di tolleranza:**
  * Tolleranza della quantità: ±2%
  * Tolleranza del prezzo unitario: ±1%

Poiché la quantità (198 unità) rientra nell'intervallo di tolleranza accettabile, ma il prezzo unitario (17,00 USD) supera la tolleranza accettabile e non è approvato, la mappatura di esempio esegue le operazioni seguenti:

1. **Rifiutare il prezzo unitario della fattura:** la mappatura di esempio non accetta il prezzo unitario fatturato di 17,00 USD.
2. **Rettificare il prezzo unitario:** la mappatura di esempio rettifica il prezzo unitario in modo che corrisponda al prezzo unitario dell'ordine di acquisto originale.
   * Prezzo unitario rettificato = 15,00 USD (dal PO)
3. **Calcolare l'importo totale corretto:** usando il prezzo unitario rettificato, la mappatura di esempio ricalcola l'importo totale.
   * **Importo totale corretto = Quantità × Prezzo unitario rettificato**
   * **Importo totale corretto = 198 unità × 15,00 USD per unitàà = 2.970,00 USD**
4. **Mappare la differenza:** se la mappatura di esportazione lo prevede, l'importo addebitato in eccesso può essere mappato su una nota di debito o di credito.
   * **Importo addebitato in eccesso = Totale della fattura originale - Importo totale corretto**
   * **Importo addebitato in eccesso = 3.366,00 USD - 2.970,00 USD = 396,00 USD**
5. **Elaborare la fattura:** la mappatura di esempio elabora la fattura con l'importo totale corretto di 2.970,00 USD e, se mappato, tratta l'addebito in eccesso di 396,00 USD come nota di debito o di credito.

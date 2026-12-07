# Caso 11b: Eccesso di quantità e prezzo oltre tolleranza, entrambi rifiutati

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità supera l'intervallo accettabile (positivo) e viene rifiutata, anche il prezzo unitario è fuori tolleranza e viene rifiutato.

## Azione:

La mappatura di esempio adegua la quantità e il prezzo unitario in modo che corrispondano ai livelli approvati dall'ordine d'acquisto, rifiutando eventuali eccedenze ed elabora la transazione.

## Esempio:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $50.00 per unit
  * Total Amount: $10,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $55.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $12,100.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Poiché sia la quantità (220 unità) che il prezzo unitario ($55.00) superano i limiti di tolleranza accettabili e nessuno dei due è stato approvato, la mappatura di esempio esegue quanto segue:

1. **Rifiutare la quantità in eccesso:** La mappatura di esempio non accetta la quantità fatturata di 220 unità e la rettifica in modo che corrisponda all'ordine d'acquisto originale.
   * Adjusted Quantity = 200 units (from PO)
2. **Rifiutare il prezzo unitario della fattura:** La mappatura di esempio non accetta il prezzo unitario fatturato di $55.00 e lo rettifica in modo che corrisponda all'ordine di acquisto originale.
   * Adjusted Unit Price = $50.00 per unit (from PO)
3. **Ricalcola l'importo totale:** La mappatura di esempio calcola l'importo totale utilizzando la quantità rettificata e il prezzo unitario:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 200 units × $50.00 per unit = $10,000.00**
4. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale corretto di $10,000.00, rifiutando la quantità in eccesso e il prezzo unitario più elevato.

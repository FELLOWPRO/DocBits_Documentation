# Caso 10b: Difetto di quantità e prezzo oltre tolleranza, entrambi rifiutati

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

Sia la quantità che il prezzo unitario sono fuori tolleranza e nessuno dei due è stato approvato.

## Azione:

La mappatura di esempio rifiuta i dati della fattura, rettifica i valori in modo che corrispondano all'ordine d'acquisto e, se la mappatura di esportazione lo prevede, associa la differenza a una nota di addebito o di accredito.

## Esempio:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Poiché sia la quantità (140 unità) che il prezzo unitario ($33.00) non rientrano nei limiti di tolleranza accettabili e nessuno dei due è stato approvato, la mappatura di esempio esegue quanto segue:

1. **Rifiuta i dati della fattura:** La mappatura di esempio non accetta la quantità fatturata o il prezzo unitario a causa della loro deviazione dai limiti di tolleranza.
2. **Rettifica la quantità:** La mappatura di esempio rettifica la quantità in modo che corrisponda alla quantità dell'ordine d'acquisto originale.
   * Adjusted Quantity = 150 units (from PO)
3. **Rettifica il prezzo unitario:** La mappatura di esempio rettifica il prezzo unitario in modo che corrisponda al prezzo unitario dell'ordine di acquisto originale.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Ricalcola l'importo totale:** La mappatura di esempio ricalcola l'importo totale utilizzando la quantità rettificata e il prezzo unitario:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Associa la differenza:** Poiché il totale della fattura originale era superiore al totale corretto, l'importo addebitato in eccesso può essere associato a una nota di addebito o di accredito, se la mappatura di esportazione lo prevede.
   * **Importo addebitato in eccesso = Totale fattura originale - Totale corretto**
   * **Importo addebitato in eccesso = $4,620.00 - $4,500.00 = $120.00**
6. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale corretto di $4,500.00 e, dove associato, gestisce l'addebito in eccesso di $120.00 come nota di addebito o di accredito.

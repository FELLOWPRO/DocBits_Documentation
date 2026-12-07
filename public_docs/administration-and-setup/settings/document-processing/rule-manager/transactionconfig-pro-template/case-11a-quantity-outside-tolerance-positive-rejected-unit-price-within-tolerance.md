# Caso 11a: Eccesso di quantità rifiutato, prezzo unitario entro tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità sulla fattura supera l'intervallo accettabile (positivo) e viene rifiutata, ma il prezzo unitario rientra nella tolleranza.

## Azione:

La mappatura di esempio adegua la quantità al livello approvato, mantenendo il prezzo unitario ed elabora la transazione. Qualsiasi quantità in eccesso viene rifiutata e non fatturata.

## Esempio:

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit Price: $8.00 per unit
  * Total Amount: $800.00
* **Invoice Received:**
  * Quantity: 110 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $8.00 per unit (within tolerance)
  * Total Amount: $880.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Poiché la quantità (110 unità) supera il limite di tolleranza accettabile (variazione positiva del 10%) e non è approvata, ma il prezzo unitario ($8.00) rientra nella tolleranza, la mappatura di esempio esegue quanto segue:

1. **Rifiutare la quantità in eccesso:** La mappatura di esempio rifiuta la quantità che supera il livello di tolleranza approvato.
2. **Rettifica la quantità:** La mappatura di esempio rettifica la quantità in modo che corrisponda al livello approvato specificato nell'ordine d'acquisto.
   * Approved Quantity = 100 units (from PO)
3. **Mantenere il prezzo unitario:** Il prezzo unitario di $8.00 per unità rientra nella tolleranza e rimane invariato.
4. **Ricalcola l'importo totale:** La mappatura di esempio calcola l'importo totale utilizzando la quantità approvata e il prezzo unitario accettato:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 100 units × $8.00 per unit = $800.00**
5. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale rettificato di $800.00, riflettendo solo la quantità approvata e il prezzo unitario. La quantità in eccesso di 10 unità viene rifiutata e non fatturata.

# Caso 1, 2, 3: Quantità e prezzo unitario entro la tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

Sia la quantità che il prezzo unitario sulla fattura rientrano in un intervallo di tolleranza accettabile rispetto all'ordine di acquisto.

## Azione:

La mappatura di esempio accetta i valori della fattura e calcola l'importo totale in base alla quantità fornita e al prezzo unitario.

## Esempio:

**Purchase Order (PO):**

Quantity: 100 units

Unit Price: $10.00 per unit

Total Amount: $1,000.00

**Invoice Received:**

Quantity: 101 units — 1% above the PO value, within the configured ±2% tolerance.

Unit Price: $10.05 per unit — 0.5% above the PO value, within the configured ±1% tolerance.

Total Amount: $1,015.05

**Tolerance Levels:**

Quantity Tolerance: ±2%

Unit Price Tolerance: ±1%


Poiché la quantità (101 unità) e il prezzo unitario ($10.05) rientrano entrambi nei livelli di tolleranza accettabili rispetto all'ordine di acquisto, la mappatura di esempio esegue quanto segue:


1. **Accetta i valori della fattura:** La quantità e il prezzo unitario sulla fattura vengono accettati come validi perché rientrano nei limiti di tolleranza definiti.

2. **Calcola l'importo totale:** L'importo totale viene calcolato utilizzando i valori accettati:

* Total Amount = Quantity × Unit Price

* Total Amount = 101 units × $10.05 per unit = $1,015.05

3. **Elabora la fattura:** La fattura viene elaborata con l'importo totale di $1,015.05 e i record finanziari vengono aggiornati di conseguenza.

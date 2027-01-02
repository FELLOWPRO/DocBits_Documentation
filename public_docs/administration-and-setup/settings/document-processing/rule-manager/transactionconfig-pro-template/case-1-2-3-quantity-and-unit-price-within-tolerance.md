# Caso 1, 2, 3: Quantità e prezzo unitario entro la tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

Sia la quantità che il prezzo unitario sulla fattura rientrano in un intervallo di tolleranza accettabile rispetto all'ordine di acquisto.

## Azione:

La mappatura di esempio accetta i valori della fattura e calcola l'importo totale in base alla quantità fornita e al prezzo unitario.

## Esempio:

**Ordine di acquisto:**

Quantità: 100 unità

Prezzo unitario: 10,00 USD per unità

Importo totale: 1.000,00 USD

**Fattura ricevuta:**

Quantità: 101 unità — 1% in più rispetto all’ordine di acquisto, entro la tolleranza impostata di ±2%.

Prezzo unitario: 10,05 USD per unità — 0,5% in più rispetto all’ordine di acquisto, entro la tolleranza impostata di ±1%.

Importo totale: 1.015,05 USD

**Soglie di tolleranza:**

Tolleranza sulla quantità: ±2%

Tolleranza sul prezzo unitario: ±1%


Poiché la quantità (101 unità) e il prezzo unitario (10,05 USD) rientrano entrambi nei livelli di tolleranza accettabili rispetto all'ordine di acquisto, la mappatura di esempio esegue quanto segue:


1. **Accetta i valori della fattura:** La quantità e il prezzo unitario sulla fattura vengono accettati come validi perché rientrano nei limiti di tolleranza definiti.

2. **Calcola l'importo totale:** L'importo totale viene calcolato utilizzando i valori accettati:

* Importo totale = Quantità × Prezzo unitario

* Importo totale = 101 unità × 10,05 USD per unità = 1.015,05 USD

3. **Elabora la fattura:** La fattura viene elaborata con l'importo totale di 1.015,05 USD e i record finanziari vengono aggiornati di conseguenza.

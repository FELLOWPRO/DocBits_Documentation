# Caso 8a, 9a: Quantità fuori tolleranza (approvata), prezzo unitario entro la tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità sulla fattura non rientra nella tolleranza accettabile ma è stata approvata, mentre il prezzo unitario rimane entro la tolleranza.

## Azione:

La mappatura di esempio accetta la quantità approvata e il prezzo unitario come da fattura ed elabora la transazione di conseguenza.

## Esempio:

* **Ordine di acquisto (PO):**
  * Quantità: 150 unità
  * Prezzo unitario: 12,00 USD per unitàà
  * Importo totale: 1.800,00 USD
* **Fattura ricevuta:**
  * Quantità: 160 unità — 6,67% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; approvata.
  * Prezzo unitario: 12,00 USD per unitàà (entro la tolleranza)
  * Importo totale: 1.920,00 USD
* **Livelli di tolleranza:**
  * Tolleranza della quantità: ±5%
  * Tolleranza del prezzo unitario: ±2%

Poiché la quantità (160 unità) supera il limite di tolleranza accettabile ma è stata approvata e il prezzo unitario (12,00 USD) rientra nell'intervallo accettabile, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare la quantità approvata:** la mappatura di esempio riconosce che la quantità è stata approvata nonostante sia fuori dal normale intervallo di tolleranza.
2. **Accettare il prezzo unitario:** il prezzo unitario di 12,00 USD per unitàà rientra nella tolleranza accettabile, quindi viene accettato come fatturato.
3. **Elaborare la transazione:** la mappatura di esempio calcola l'importo totale utilizzando la quantità approvata e il prezzo unitario:
   * **Importo totale = Quantità × Prezzo unitario**
   * **Importo totale = 160 unità × 12,00 USD per unitàà = 1.920,00 USD**
4. **Finalizzare la fattura:** la mappatura di esempio elabora la fattura con l'importo totale di 1.920,00 USD, che riflette la quantità approvata e il prezzo unitario accettato.

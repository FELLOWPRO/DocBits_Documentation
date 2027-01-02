# Caso 11b: Eccesso di quantità e prezzo oltre tolleranza, entrambi rifiutati

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità supera l'intervallo accettabile (positivo) e viene rifiutata, anche il prezzo unitario è fuori tolleranza e viene rifiutato.

## Azione:

La mappatura di esempio adegua la quantità e il prezzo unitario in modo che corrispondano ai livelli approvati dall'ordine d'acquisto, rifiutando eventuali eccedenze ed elabora la transazione.

## Esempio:

* **Ordine di acquisto:**
  * Quantità: 200 unità
  * Prezzo unitario: 50,00 USD per unità
  * Importo totale: 10.000,00 USD
* **Fattura ricevuta:**
  * Quantità: 220 unità — 10% in più rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±5%. Scostamento rifiutato.
  * Prezzo unitario: 55,00 USD per unità — 10% in più rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±2%. Scostamento rifiutato.
  * Importo totale: 12.100,00 USD
* **Soglie di tolleranza:**
  * Tolleranza sulla quantità: ±5%
  * Tolleranza sul prezzo unitario: ±2%

Poiché sia la quantità (220 unità) che il prezzo unitario (55,00 USD) superano i limiti di tolleranza accettabili e nessuno dei due è stato approvato, la mappatura di esempio esegue quanto segue:

1. **Rifiutare la quantità in eccesso:** La mappatura di esempio non accetta la quantità fatturata di 220 unità e la rettifica in modo che corrisponda all'ordine d'acquisto originale.
   * Quantità rettificata = 200 unità (come da ordine di acquisto)
2. **Rifiutare il prezzo unitario della fattura:** La mappatura di esempio non accetta il prezzo unitario fatturato di 55,00 USD e lo rettifica in modo che corrisponda all'ordine di acquisto originale.
   * Prezzo unitario rettificato = 50,00 USD per unità (come da ordine di acquisto)
3. **Ricalcola l'importo totale:** La mappatura di esempio calcola l'importo totale utilizzando la quantità rettificata e il prezzo unitario:
   * **Importo totale corretto = Quantità rettificata × Prezzo unitario rettificato**
   * **Importo totale corretto = 200 unità × 50,00 USD per unità = 10.000,00 USD**
4. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale corretto di 10.000,00 USD, rifiutando la quantità in eccesso e il prezzo unitario più elevato.

# Caso 11a: Eccesso di quantità rifiutato, prezzo unitario entro tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità sulla fattura supera l'intervallo accettabile (positivo) e viene rifiutata, ma il prezzo unitario rientra nella tolleranza.

## Azione:

La mappatura di esempio adegua la quantità al livello approvato, mantenendo il prezzo unitario ed elabora la transazione. Qualsiasi quantità in eccesso viene rifiutata e non fatturata.

## Esempio:

* **Ordine di acquisto:**
  * Quantità: 100 unità
  * Prezzo unitario: 8,00 USD per unità
  * Importo totale: 800,00 USD
* **Fattura ricevuta:**
  * Quantità: 110 unità — 10% in più rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±5%. Scostamento rifiutato.
  * Prezzo unitario: 8,00 USD per unità (entro la tolleranza)
  * Importo totale: 880,00 USD
* **Soglie di tolleranza:**
  * Tolleranza sulla quantità: ±5%
  * Tolleranza sul prezzo unitario: ±2%

Poiché la quantità (110 unità) supera il limite di tolleranza accettabile (variazione positiva del 10%) e non è approvata, ma il prezzo unitario (8,00 USD) rientra nella tolleranza, la mappatura di esempio esegue quanto segue:

1. **Rifiutare la quantità in eccesso:** La mappatura di esempio rifiuta la quantità che supera il livello di tolleranza approvato.
2. **Rettifica la quantità:** La mappatura di esempio rettifica la quantità in modo che corrisponda al livello approvato specificato nell'ordine d'acquisto.
   * Quantità approvata = 100 unità (come da ordine di acquisto)
3. **Mantenere il prezzo unitario:** Il prezzo unitario di 8,00 USD per unitàà rientra nella tolleranza e rimane invariato.
4. **Ricalcola l'importo totale:** La mappatura di esempio calcola l'importo totale utilizzando la quantità approvata e il prezzo unitario accettato:
   * **Importo totale = Quantità approvata × Prezzo unitario**
   * **Importo totale = 100 unità × 8,00 USD per unità = 800,00 USD**
5. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale rettificato di 800,00 USD, riflettendo solo la quantità approvata e il prezzo unitario. La quantità in eccesso di 10 unità viene rifiutata e non fatturata.

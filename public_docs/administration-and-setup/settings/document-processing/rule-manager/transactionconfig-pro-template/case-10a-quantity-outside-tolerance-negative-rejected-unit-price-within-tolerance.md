# Caso 10a: Difetto di quantità rifiutato, prezzo unitario entro tolleranza

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità è inferiore all'intervallo accettabile (tolleranza negativa) e non è approvata, sebbene il prezzo unitario rientri nella tolleranza.

## Azione:

La mappatura di esempio adegua la quantità in modo che corrisponda al livello approvato, mantenendo coerente il prezzo unitario. La transazione viene elaborata di conseguenza.

## Esempio:

* **Ordine di acquisto:**
  * Quantità: 150 unità
  * Prezzo unitario: 20,00 USD per unità
  * Importo totale: 3.000,00 USD
* **Fattura ricevuta:**
  * Quantità: 140 unità — 6,67% in meno rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±5%. Scostamento rifiutato.
  * Prezzo unitario: 20,00 USD per unità (entro la tolleranza)
  * Importo totale: 2.800,00 USD
* **Soglie di tolleranza:**
  * Tolleranza sulla quantità: ±5%
  * Tolleranza sul prezzo unitario: ±2%

Poiché la quantità (140 unità) è inferiore al limite di tolleranza accettabile (varianza negativa di -6,67%) e non è approvata, ma il prezzo unitario (20,00 USD) rientra nella tolleranza, la mappatura di esempio esegue quanto segue:

1. **Rifiuta la quantità inferiore:** La mappatura di esempio non accetta la quantità inferiore poiché non rientra nell'intervallo di tolleranza approvato.
2. **Rettifica la quantità:** La mappatura di esempio rettifica la quantità in modo che corrisponda al livello approvato specificato nell'ordine d'acquisto.
   * Quantità approvata = 150 unità (come da ordine di acquisto)
3. **Mantenere il prezzo unitario:** Il prezzo unitario di 20,00 USD per unitàà rientra nella tolleranza e rimane invariato.
4. **Ricalcola l'importo totale:** La mappatura di esempio calcola l'importo totale utilizzando la quantità approvata e il prezzo unitario accettato:
   * **Importo totale = Quantità approvata × Prezzo unitario**
   * **Importo totale = 150 unità × 20,00 USD per unità = 3.000,00 USD**
5. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale rettificato di 3.000,00 USD, che riflette la quantità approvata e il prezzo unitario. Il fornitore è tenuto a fatturare l'intera quantità approvata.

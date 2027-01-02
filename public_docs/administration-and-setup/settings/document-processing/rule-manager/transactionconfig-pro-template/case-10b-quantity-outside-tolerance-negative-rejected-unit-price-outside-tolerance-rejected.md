# Caso 10b: Difetto di quantità e prezzo oltre tolleranza, entrambi rifiutati

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedi la [panoramica](README.md).
{% endhint %}

## Scenario:

Sia la quantità che il prezzo unitario sono fuori tolleranza e nessuno dei due è stato approvato.

## Azione:

La mappatura di esempio rifiuta i dati della fattura, rettifica i valori in modo che corrispondano all'ordine d'acquisto e, se la mappatura di esportazione lo prevede, associa la differenza a una nota di addebito o di accredito.

## Esempio:

* **Ordine di acquisto:**
  * Quantità: 150 unità
  * Prezzo unitario: 30,00 USD per unità
  * Importo totale: 4.500,00 USD
* **Fattura ricevuta:**
  * Quantità: 140 unità — 6,67% in meno rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±5%. Scostamento rifiutato.
  * Prezzo unitario: 33,00 USD per unità — 10% in più rispetto all’ordine di acquisto, oltre la tolleranza impostata di ±2%. Scostamento rifiutato.
  * Importo totale: 4.620,00 USD
* **Soglie di tolleranza:**
  * Tolleranza sulla quantità: ±5%
  * Tolleranza sul prezzo unitario: ±2%

Poiché sia la quantità (140 unità) che il prezzo unitario (33,00 USD) non rientrano nei limiti di tolleranza accettabili e nessuno dei due è stato approvato, la mappatura di esempio esegue quanto segue:

1. **Rifiuta i dati della fattura:** La mappatura di esempio non accetta la quantità fatturata o il prezzo unitario a causa della loro deviazione dai limiti di tolleranza.
2. **Rettifica la quantità:** La mappatura di esempio rettifica la quantità in modo che corrisponda alla quantità dell'ordine d'acquisto originale.
   * Quantità rettificata = 150 unità (come da ordine di acquisto)
3. **Rettifica il prezzo unitario:** La mappatura di esempio rettifica il prezzo unitario in modo che corrisponda al prezzo unitario dell'ordine di acquisto originale.
   * Prezzo unitario rettificato = 30,00 USD per unità (come da ordine di acquisto)
4. **Ricalcola l'importo totale:** La mappatura di esempio ricalcola l'importo totale utilizzando la quantità rettificata e il prezzo unitario:
   * **Importo totale corretto = Quantità rettificata × Prezzo unitario rettificato**
   * **Importo totale corretto = 150 unità × 30,00 USD per unità = 4.500,00 USD**
5. **Associa la differenza:** Poiché il totale della fattura originale era superiore al totale corretto, l'importo addebitato in eccesso può essere associato a una nota di addebito o di accredito, se la mappatura di esportazione lo prevede.
   * **Importo addebitato in eccesso = Totale fattura originale - Totale corretto**
   * **Importo addebitato in eccesso = 4.620,00 USD - 4.500,00 USD = 120,00 USD**
6. **Elabora la fattura:** La mappatura di esempio elabora la fattura con l'importo totale corretto di 4.500,00 USD e, dove associato, gestisce l'addebito in eccesso di 120,00 USD come nota di addebito o di accredito.

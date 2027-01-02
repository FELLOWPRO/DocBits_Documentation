# Caso 4, 5: Quantità entro la tolleranza, prezzo unitario fuori tolleranza (approvato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

La quantità sulla fattura rientra nella tolleranza, ma il prezzo unitario non rientra nell'intervallo di tolleranza accettabile. Tuttavia, questo scostamento del prezzo unitario è stato esaminato e approvato dalle autorità competenti.

## Azione:

La mappatura di esempio rettifica il prezzo unitario in modo che corrisponda all'ordine di acquisto e applica gli eventuali addebiti di riga necessari per tenere conto della differenza.

## Esempio:

**Ordine di acquisto (PO):**

Quantità: 100 unità

Prezzo unitario: 10,00 USD per unitàà

Importo totale: 1.000,00 USD

**Fattura ricevuta:**

Quantità: 100 unità (entro la tolleranza)

Prezzo unitario: 11,00 USD per unitàà (fuori dalla tolleranza di ±5%)

Importo totale: 1.100,00 USD

**Livelli di tolleranza:**

Tolleranza della quantità: ±2%

Tolleranza del prezzo unitario: ±5% (intervallo previsto: da 9,50 USD a 10,50 USD)

**Approvazione:**

* Il prezzo unitario di 11,00 USD non rientra nell'intervallo di tolleranza, ma è stato approvato manualmente dal reparto competente.

Poiché la quantità rientra nella tolleranza ma il prezzo unitario è fuori tolleranza (pur essendo approvato), la mappatura di esempio esegue le operazioni seguenti:

1. **Rettificare il prezzo unitario**: la mappatura di esempio riporta il prezzo unitario a quello del PO, perché lo scostamento è stato approvato:

* **Prezzo unitario rettificato = 10,00 USD per unitàà**

* **Importo totale rettificato = 100 unità × 10,00 USD per unitàà = 1.000,00 USD**

2. **Applicare un addebito di riga per la differenza**: poiché il prezzo unitario approvato di 11,00 USD è superiore al prezzo unitario del PO di 10,00 USD, la mappatura di esempio applica un addebito di riga per tenere conto di questa differenza:

* **Importo dell'addebito di riga = (Prezzo unitario approvato in fattura - Prezzo unitario del PO) × Quantità**

* **Importo dell'addebito di riga = (11,00 USD - 10,00 USD) × 100 unità = 100,00 USD**

3. **Elaborare la fattura**: la mappatura di esempio elabora la fattura con:

* **Importo base:** 1.000,00 USD

* **Addebito di riga:** 100,00 USD

* **Importo totale elaborato:** 1.100,00 USD

# Caso 15: Riga di addebito - Addebito per unità fuori tolleranza (rifiutato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario

L'addebito per unitàà su una riga di addebito è fuori tolleranza e lo scostamento non è stato approvato. Questo caso riguarda un addebito di riga, non un addebito di testata.

## Azione illustrativa

Una mappatura configurata per usare l'addebito del PO dopo il rifiuto sostituirebbe l'addebito per unitàà della fattura con il valore del PO. L'eventuale rettifica separata o nota di debito/credito dipende dalla mappatura di esportazione e dalle decisioni di approvazione.

## Esempio

* **Ordine di acquisto (PO):**
  * Addebito di riga per unitàà: 4,00 USD
  * Quantità: 1.500 unità
  * Addebito di riga totale: 6.000,00 USD
* **Fattura ricevuta:**
  * Addebito di riga per unitàà: 5,00 USD — 25% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; rifiutato.
  * Quantità: 1.500 unità
  * Addebito di riga totale: 7.500,00 USD
* **Tolleranza configurata:** addebito per unitàà ±5%.

Per questa mappatura illustrativa:

1. Rifiutare l'addebito fatturato per unitàà di 5,00 USD, perché lo scostamento del 25% supera la tolleranza di ±5% e non è stato approvato.
2. Utilizzare l'addebito per unitàà del PO di 4,00 USD.
3. Ricalcolare l'addebito di riga totale: **1.500 unità × 4,00 USD = 6.000,00 USD**.
4. Calcolare l'addebito fatturato in eccesso: **7.500,00 USD - 6.000,00 USD = 1.500,00 USD**.
5. Applicare la gestione configurata di tale differenza. Una nota di credito di 1.500,00 USD è uno dei possibili esiti mappati, non un'azione garantita del sistema. Importo, segno, tipo di documento ed emissione dipendono dalle regole attive, dalla mappatura di esportazione e dalle approvazioni.

Prima di utilizzare questo scenario in produzione, convalidare la mappatura dell'addebito di riga e i documenti contabili risultanti.

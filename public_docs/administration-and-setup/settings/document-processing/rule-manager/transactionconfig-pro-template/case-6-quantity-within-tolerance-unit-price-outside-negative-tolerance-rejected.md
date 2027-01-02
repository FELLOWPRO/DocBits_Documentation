# Caso 6: Quantità entro la tolleranza, prezzo unitario sotto la tolleranza (rifiutato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario

La quantità rientra nella tolleranza, ma il prezzo unitario della fattura è inferiore all'intervallo consentito e lo scostamento di prezzo non è stato approvato.

## Azione illustrativa

Una mappatura configurata per usare il prezzo del PO dopo il rifiuto manterrebbe la quantità e sostituirebbe il prezzo unitario fatturato con quello del PO. L'eventuale produzione di una rettifica, di una nota di debito, di una nota di credito o di nessun documento separato dipende dalla mappatura attiva e dalle decisioni di approvazione. Gli addebiti di testata aggiuntivi si applicano solo se espressamente configurati.

## Esempio

* **Ordine di acquisto (PO):**
  * Quantità: 100 unità
  * Prezzo unitario: 10,00 USD per unitàà
  * Totale: 1.000,00 USD
* **Fattura ricevuta:**
  * Quantità: 100 unità — scostamento effettivo 0%, entro la tolleranza configurata di ±2%.
  * Prezzo unitario: 9,00 USD — scostamento effettivo -10%, fuori dalla tolleranza configurata di ±1%; rifiutato.
  * Totale: 900,00 USD
* **Livelli di tolleranza configurati:**
  * Quantità: ±2%
  * Prezzo unitario: ±1%

Per questa mappatura illustrativa:

1. Rifiutare il prezzo unitario fatturato di 9,00 USD, perché lo scostamento di prezzo è fuori tolleranza e non è stato approvato.
2. Utilizzare il prezzo unitario del PO di 10,00 USD.
3. Ricalcolare il totale dell'esempio: **100 unità × 10,00 USD = 1.000,00 USD**.
4. Calcolare lo scostamento con segno come totale della fattura meno totale ricalcolato: **900,00 USD - 1.000,00 USD = -100,00 USD**.
5. Applicare la mappatura di esportazione configurata e l'esito dell'approvazione. Il valore -100,00 USD è uno scostamento con segno, non un'istruzione incondizionata a emettere una nota di credito. La mappatura determina importo, segno e tipo di documento di ogni rettifica.

Questo esempio non va interpretato come una nota di credito che storna automaticamente un importo fatturato in difetto. Prima di utilizzare la regola, verificare il trattamento contabile previsto nella mappatura di esportazione attiva.

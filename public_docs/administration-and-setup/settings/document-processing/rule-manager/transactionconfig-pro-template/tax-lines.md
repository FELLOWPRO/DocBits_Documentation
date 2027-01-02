# Righe d’imposta

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

Gestisce gli scostamenti degli importi fiscali tra la fattura e l'ordine di acquisto.

## Azione:

La mappatura di esempio rettifica le righe fiscali in base alle aliquote e agli importi fiscali approvati. Verificare il risultato rispetto ai requisiti fiscali applicabili.

## Esempio:

* **Ordine di acquisto (PO):**
  * Importo imponibile: 10.000,00 USD
  * Aliquota fiscale: 8%
  * Importo fiscale previsto: 800,00 USD
  * Importo totale con imposta: 10.800,00 USD
* **Fattura ricevuta:**
  * Importo imponibile: 10.000,00 USD
  * Aliquota fiscale: 10% (scostamento)
  * Importo fiscale fatturato: 1.000,00 USD
  * Importo totale con imposta: 11.000,00 USD

Poiché l'aliquota fiscale sulla fattura (10%) differisce dall'aliquota prevista (8%) e non è approvata, la mappatura di esempio esegue le operazioni seguenti:

1. **Rifiutare l'aliquota fiscale fatturata:** la mappatura di esempio non accetta l'aliquota del 10%, perché non corrisponde all'aliquota approvata nell'ordine di acquisto.
2. **Rettificare l'aliquota fiscale:** la mappatura di esempio rettifica l'aliquota in modo che corrisponda all'aliquota approvata dell'ordine di acquisto.
   * Aliquota fiscale rettificata = 8% (dal PO)
3. **Ricalcolare l'importo fiscale:** la mappatura di esempio ricalcola l'importo fiscale in base all'aliquota rettificata:
   * **Importo fiscale corretto = Importo imponibile × Aliquota fiscale rettificata**
   * **Importo fiscale corretto = 10.000,00 USD × 8% = 800,00 USD**
4. **Ricalcolare l'importo totale:** la mappatura di esempio ricalcola l'importo totale comprensivo di imposta:
   * **Importo totale corretto con imposta = Importo imponibile + Importo fiscale corretto**
   * **Importo totale corretto con imposta = 10.000,00 USD + 800,00 USD = 10.800,00 USD**
5. **Mappare la differenza:** se la mappatura di esportazione lo prevede, l'imposta addebitata in eccesso può essere mappata su una nota di credito o di debito:
   * **Imposta addebitata in eccesso = Importo fiscale della fattura originale - Importo fiscale corretto**
   * **Imposta addebitata in eccesso = 1.000,00 USD - 800,00 USD = 200,00 USD**
6. **Elaborare la fattura:** la mappatura di esempio elabora la fattura con l'importo fiscale corretto di 800,00 USD e l'importo totale di 10.800,00 USD e, se mappato, tratta lo scostamento fiscale di 200,00 USD come nota di credito o di debito.

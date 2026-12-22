# Confronta i valori nella tabella

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_v1-it-it.png" alt="Confronta i valori nella tabella, Versione 1" width="634"><figcaption><p>Versione 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_compare_table_column_entries_v2-it-it.png" alt="Confronta i valori nella tabella, Versione 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

## **Scopo:**

Questa scheda DocBits esegue un confronto tra i valori di due colonne specificate all'interno di una tabella, in base a una condizione scelta. È utile per gli scenari che richiedono la validazione delle relazioni tra punti dati, come il controllo qualità, le verifiche di coerenza dei dati o le verifiche di conformità.

## **Funzionalità:**

* **Confronto di colonne:** Questa scheda consente agli utenti di impostare condizioni per confrontare i valori tra due colonne nella stessa tabella.
* **Operatori:** Sono disponibili i seguenti operatori per definire il confronto:
  * **Uguale (=):** Verifica se i valori nelle due colonne sono esattamente uguali.
  * **Diverso (≠):** Garantisce che i valori nelle due colonne non siano uguali.
  * **Maggiore di (>):** Conferma che i valori nella prima colonna siano maggiori di quelli nella seconda colonna.
  * **Maggiore o uguale (≥):** Garantisce che i valori nella prima colonna siano maggiori o uguali a quelli nella seconda colonna.
  * **Minore di (<):** Verifica se i valori nella prima colonna sono minori di quelli nella seconda colonna.
  * **Minore o uguale (≤):** Garantisce che i valori nella prima colonna siano minori o uguali a quelli nella seconda colonna.
* **Selezione di tabella e colonne:** Gli utenti specificano la tabella e le due colonne che desiderano confrontare.

## **Utilizzo:**

Questa scheda è ideale per analisti di dati, team di controllo qualità o responsabili della conformità che devono garantire che i valori di una colonna siano in relazione con i valori di un'altra secondo regole specifiche, consentendo una validazione avanzata dei dati.

## **Scenario di esempio:**

* Un utente configura la scheda per verificare se i valori nella colonna "Current Stock" sono **maggiori o uguali (≥)** ai valori nella colonna "Minimum Stock Level" nella tabella "Inventory". Se tutti i valori soddisfano questa condizione, il workflow procede, confermando che i livelli di stock sono adeguati.

Utilizzando la scheda "Column Value Comparison", le organizzazioni possono garantire la coerenza dei dati, mantenere gli standard di qualità e validare le relazioni tra i dati all'interno delle tabelle.

**Guide correlate** · [P1: calcolare colonne e verificare dipendenze regex](../../../workflow-learning-path/table-calculations.md) · [scegliere Field is, Docfield is o Compare two Fields](../../../workflow-learning-path/field-conditions.md)

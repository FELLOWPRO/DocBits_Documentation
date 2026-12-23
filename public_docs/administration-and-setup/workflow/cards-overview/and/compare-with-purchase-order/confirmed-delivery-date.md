# Data di consegna confermata

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v2.png" alt="Workflow card Compare with Purchase Order: Confirmed delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 2" width="634"><figcaption><p>Versione 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_confirmed_delivery_accepted_date_in_calendar_master_data_v3.png" alt="Workflow card Compare with Purchase Order: Delivery Date Type delivery date Operator accepted delivery date in master data lookup table Master Data Table, version 3" width="634"><figcaption><p>Versione 3</p></figcaption></figure>

## **Scopo**

Questa scheda confronta le date di consegna confermate presenti su fatture o documenti di spedizione con le date di consegna accettate in una tabella di ricerca dei dati anagrafici.

## **Componenti della scheda**

1. **Operator**
   * **Description:** Definisce la condizione per confrontare la data di consegna confermata con la data di consegna accettata.
   * **Options:**
     * **Is:** Conferma che la data di consegna corrisponde alla data di consegna accettata nei dati anagrafici.
     * **Is Not:** Verifica che la data di consegna non corrisponda alla data di consegna accettata nei dati anagrafici.
2. **Master Data Table Lookup**
   * **Description:** Indica la tabella di riferimento che contiene le date di consegna accettate per il confronto.
   * **Detail:** La tabella è definita dal parametro **Master Data Table** e può includere metadati aggiuntivi, come numeri d'ordine o regioni di consegna.

## **Funzionamento**

* **Date Comparison:** Il sistema confronta la data di consegna confermata della fattura o del documento di spedizione con la data di consegna accettata nella tabella di ricerca dei dati anagrafici indicata.
* **Action Execution:** In base al risultato del confronto, la scheda può attivare azioni successive, come le notifiche.

## **Configurazione**

* Per configurare questa scheda, gli utenti selezionano il campo che rappresenta la data di consegna confermata nel documento e indicano la tabella di ricerca dei dati anagrafici che contiene le date di consegna accettate. Si sceglie poi un operatore che definisce come devono essere confrontate le due date (ad esempio **Is** o **Is Not**).

## **Scenario di esempio**

* Una fattura riporta una data di consegna confermata al 10 giugno, mentre la tabella di ricerca dei dati anagrafici indica una data di consegna accettata al 15 giugno. Con l'operatore **Is Not**, la scheda segnala la discrepanza per la verifica, consentendo al team logistico di indagarne la causa e di adeguare i piani di conseguenza.

**Guide correlate** · [Rendere espliciti la tolleranza e il riferimento all'ordine d'acquisto](../../../workflow-learning-path/tolerances-and-po.md) · [Schede di PO Matching: guida completa](../../po-matching-complete-guide.md)

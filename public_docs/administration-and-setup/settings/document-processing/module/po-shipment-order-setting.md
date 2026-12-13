# Impostazione dell'Ordine di Spedizione PO

## **Panoramica**

La sezione **Ordine di Spedizione PO** fornisce una panoramica dello stato di consegna e fatturazione degli elementi dell'Ordine di Acquisto corrispondenti. È utile quando un ordine di acquisto viene consegnato e fatturato in più parti: vedi per ogni riga quanto è stato spedito, quanto è stato fatturato e quanto resta ancora da fatturare. Questa sezione appare all'interno dello schermo di **Corrispondenza dell'Ordine di Acquisto** quando la funzionalità è abilitata.

## **Come Abilitare**

Per attivare questa funzionalità:

1. Vai su **Impostazioni** → **Modulo** → **Ordini e finanziamenti** (gruppo **Elaborazione documenti** della barra laterale). Solo gli amministratori possono aprire questa pagina.
2. Apri la scheda **Ordine di acquisto** (*Corrispondenza e convalida degli ordini di acquisto*); è aperta all'ingresso.
3.  Abilita l'interruttore **PO Ordine di spedizione**. Viene salvato subito e vale per l'intera organizzazione.

    <div align="left"><figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-it.png" alt="La pagina Ordini e finanziamenti con la scheda Ordine di acquisto aperta; PO Ordine di spedizione è il terzo interruttore, sotto Cruscotto PO." width="563"><figcaption><p>Impostazioni → Modulo → Ordini e finanziamenti → Ordine di acquisto</p></figcaption></figure></div>

L'interruttore aggiunge soltanto il pannello **PO Shipment Order** alla schermata di PO Matching; non modifica alcun dato e non ha effetto sull'esportazione. Il pannello richiede i dati di consegna del tuo ERP e senza di essi resta vuoto. La stessa scheda contiene due interruttori correlati che funzionano indipendentemente da questo: **Cruscotto PO** aggiunge al menu a sinistra un dashboard degli ordini di acquisto, mentre **Cruscotto dell'ordine di spedizione** aggiunge al menu a sinistra un dashboard degli ordini di spedizione.

## **Dove Appare**

Una volta abilitata, la sezione PO Ordine di spedizione diventa visibile nell'interfaccia di Corrispondenza dell'Ordine di Acquisto.

![](https://docs.docbits.com/~gitbook/image?url=https%3A%2F%2F578966019-files.gitbook.io%2F%7E%2Ffiles%2Fv0%2Fb%2Fgitbook-x-prod.appspot.com%2Fo%2Fspaces%252FT2n2w4uDCJvv7CJ5zrdk%252Fuploads%252F2R9tB3JySdIMk8meRSVZ%252FPO-Shipment-Order-1.jpg%3Falt%3Dmedia%26token%3D70aa50f4-84cd-4a55-b580-037b893d1f5b\&width=768\&dpr=4\&quality=100\&sign=e4619335\&sv=2)

### **PO Ordine di spedizione – Descrizioni dei Campi**

* **ID Articolo** Identifica l'articolo specifico nell'ordine di acquisto.
* **Numero di Consegna** Numero di riferimento per la spedizione o consegna.
* **Quantità Spedita** Quantità che è stata consegnata o ricevuta.
* **Quantità Fatturata** Quantità che è già stata fatturata.
* **Quantità Aperta in Fattura** Quantità ancora aperta per la fatturazione (calcolata come _Quantità Spedita - Quantità Fatturata_).
* **Barra di Avanzamento e Percentuale**
  * Mostra quanto della quantità spedita è stata abbinata alle fatture.
  * Parte dal 0% per i nuovi PO.
  * Si aggiorna cumulativamente attraverso più fatture.
  * Riflette il progresso totale degli articoli fatturati rispetto a quelli spediti.
* **Data di Consegna Promessa** La data di consegna prevista per l'articolo dell'ordine di acquisto.
*   **Indicatore di Ritardo**

    Mostra il numero di giorni di ritardo della consegna in base alla **Data di Consegna Promessa**.

**Guide correlate** · [Modulo](README.md)

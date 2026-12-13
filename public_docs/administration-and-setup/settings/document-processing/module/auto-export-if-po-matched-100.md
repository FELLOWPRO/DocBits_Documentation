# Esportazione automatica con corrispondenza PO al 100%

## Panoramica

L'interruttore **Esportazione automatica se l'ordine di acquisto corrisponde al 100%.** decide se l'**Auto Match** nella schermata di PO Matching può esportare anche la fattura. È un interruttore valido per tutta l'organizzazione ed è disattivato finché non lo attivi. L'ordine di acquisto è solo il riferimento di confronto; questa impostazione non esporta l'ordine di acquisto stesso.

## Funzionamento

Con l'interruttore **attivo**, l'apertura della schermata di PO Matching per una fattura (dal pulsante **PO** nella schermata di validazione o dal dashboard) avvia automaticamente l'abbinamento. Se il risultato è una corrispondenza completa (o lo stato «nessuna riga d'ordine abbinabile») e non c'è alcun importo in sospeso, DocBits esporta subito la fattura, senza un altro clic. Con l'interruttore **disattivato**, questa azione non esporta nulla; l'utente controlla l'abbinamento ed esporta manualmente. Il controllo viene applicato anche sul server: una richiesta di esportazione che si basa sull'Auto Match viene rifiutata finché l'interruttore è disattivato.

L'interruttore **non** cambia l'esportazione automatica durante l'importazione o in un workflow DocFlow. In quei casi decidono il risultato del PO Matching e le impostazioni del tipo di documento. Per un tipo di documento, il permesso **Auto Match and Export permission** (tipo di documento **More settings → Purchase Order**) è un secondo controllo per questa azione: controlla entrambi quando una fattura non viene esportata come previsto.

{% hint style="warning" %}
Quando questa opzione è attiva, le fatture che soddisfano le condizioni vengono esportate senza un ulteriore controllo manuale dell'abbinamento al PO. Assicurati che i tuoi criteri di abbinamento siano affidabili prima di attivarla. L'impostazione è disattivata finché non la attivi.
{% endhint %}

## Vantaggi

Meno passaggi manuali per le fatture che corrispondono completamente al proprio PO: abbinamento ed esportazione avvengono in un'unica azione.

## Utilizzo

1. **Attivare la funzione:**
   * Aprire **Impostazioni** → **Modulo** → **Ordini e finanziamenti** → **Ordine di acquisto** (gruppo **Elaborazione documenti** della barra laterale). Solo gli amministratori possono aprire questa pagina.
   * Attivare **Esportazione automatica se l'ordine di acquisto corrisponde al 100%.** con l'interruttore. Viene salvato subito; non c'è un pulsante **Salva**.

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-it.png" alt="La pagina Ordini e finanziamenti con la scheda Ordine di acquisto aperta; Esportazione automatica se l'ordine di acquisto corrisponde al 100%. è il primo interruttore."><figcaption><p><strong>Esportazione automatica se l'ordine di acquisto corrisponde al 100%.</strong> è il primo interruttore della scheda Ordine di acquisto.</p></figcaption></figure>

2. **Monitorare l'elaborazione:**
   * Aprire la schermata di PO Matching di una fattura e controllare lo stato di abbinamento ed esportazione.
   * Se non viene esportata nonostante una corrispondenza del 100%, verificare la configurazione di esportazione del tipo di documento, l'**Auto Match and Export permission** e le attività in sospeso.
3. **Verificare la configurazione:**
   * Assicurarsi che i criteri di abbinamento e le impostazioni di esportazione corrispondano al flusso previsto.
   * Esaminare regolarmente le fatture esportate e le eccezioni.

## Quando utilizzarla

Usala per volumi elevati di acquisti ricorrenti con quantità e prezzi coerenti, ad esempio consegne periodiche degli stessi fornitori, e quando le fatture completamente abbinate devono essere esportate senza un ulteriore controllo. L'interruttore è pensato per un amministratore finanziario che si fida delle regole di PO Matching.

**Guide correlate** · [Modulo](README.md)

# Esportazione automatica con corrispondenza PO al 100%

## Panoramica

L’opzione **Auto Export if PO matched 100%**, nel modulo degli ordini di acquisto (PO), consente a una corrispondenza completa con il PO di autorizzare l’avanzamento della fattura o del documento corrente verso l’esportazione automatica. L’ordine di acquisto è il riferimento di confronto; questa opzione non esporta l’ordine stesso.

## Funzionamento

Quando è attiva, viene verificato il risultato dell’abbinamento del documento corrente al PO. Una corrispondenza del 100% soddisfa questa condizione, ma non garantisce un’esportazione immediata. La convalida del documento, il flusso di esportazione configurato, le approvazioni necessarie e le attività in sospeso possono ancora bloccare o ritardare l’esportazione. Una corrispondenza incompleta blocca normalmente l’esportazione automatica in base a questa condizione. Un attributo separato del tipo di documento, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, può consentire lo stato `NO_MATCHABLE_PO_LINES`; non fa parte della pagina Modulo e non autorizza in generale gli altri stati di abbinamento incompleto.

{% hint style="warning" %}
Quando questa opzione è attiva, le fatture che soddisfano le condizioni vengono esportate senza un ulteriore controllo manuale dell’abbinamento al PO. Assicurati che i tuoi criteri di abbinamento siano affidabili prima di attivarla. L’opzione è disattivata finché non la attivi.
{% endhint %}

## Vantaggi

Meno passaggi manuali per le fatture completamente abbinate al PO che soddisfano anche gli altri requisiti. I tempi dipendono dalle altre condizioni del flusso.

## Utilizzo

1. **Attivare la funzione:**
   * Aprire **Impostazioni** → **Elaborazione documenti** → **Modulo** → **Ordine di acquisto** (gruppo **Elaborazione documenti** della barra laterale).
   * Attivare il selettore **Auto Export if PO matched 100%**.

<figure><img src="../../../../.gitbook/assets/po-match-100.png" alt=""><figcaption></figcaption></figure>

2. **Monitorare l’elaborazione:**
   * Controllare gli stati di abbinamento, convalida ed esportazione della fattura corrente.
   * Se non viene esportata nonostante una corrispondenza del 100%, verificare la configurazione di esportazione, le approvazioni e le attività in sospeso.
3. **Verificare la configurazione:**
   * Assicurarsi che i criteri di abbinamento e le impostazioni di esportazione corrispondano al flusso previsto.
   * Esaminare regolarmente le fatture esportate e le eccezioni.

## Quando utilizzarla

Usala per volumi elevati di acquisti ricorrenti con quantità e prezzi coerenti, ad esempio consegne periodiche degli stessi fornitori, e quando le fatture idonee devono avanzare automaticamente dopo il soddisfacimento di tutte le condizioni richieste.

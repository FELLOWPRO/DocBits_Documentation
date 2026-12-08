# Imposta segno negativo per le note di credito

### Panoramica

L'impostazione **Imposta segno negativo per le note di credito** (Set Negative Sign for Credit Notes) garantisce che le **note di credito** vengano memorizzate con **importi negativi**. Una nota di credito storna o rimborsa parte di una fattura, quindi in contabilità i suoi valori dovrebbero ridurre i totali, ovvero essere negativi. Quando questa impostazione è attiva, DocBits applica automaticamente tale segno negativo.

Se l'impostazione non è mai stata salvata per la tua organizzazione, l'elaborazione di DocBits la considera **attiva**. L'interruttore nella pagina può comunque essere mostrato come disattivato finché non lo imposti tu. Se la gestione del segno è rilevante per la tua contabilità, imposta l'interruttore esplicitamente.

### Cosa fa?

Quando un documento viene riconosciuto come **nota di credito**, DocBits converte automaticamente i suoi importi in valori negativi durante l'elaborazione. Ciò riguarda i campi monetari, inclusi gli importi netti, gli importi delle imposte e i totali (ad esempio importo netto, importo imposta, importo totale imposta, importo netto totale e importo totale).

* **Attivata** — Quando il tipo di fattura di un documento è **credit note** (nota di credito), i suoi importi diventano negativi (ad esempio, `150,00` diventa `-150,00`). Quando il tipo di fattura torna a **invoice** (fattura), DocBits ripristina gli importi positivi, così un documento classificato male non conserva segni negativi obsoleti.
* **Disattivata** — Gli importi vengono mantenuti esattamente come letti dal documento, senza alcun cambio di segno.

{% hint style="info" %}
La regola vale per i documenti del tipo di documento Fattura (Invoice) e dipende dal valore del campo del tipo di fattura (valore **credit note** o **invoice**). I documenti senza un tipo di fattura riconosciuto restano invariati.
{% endhint %}

### Vantaggi

* **Contabilità corretta**: Le note di credito riducono i saldi, quindi i valori negativi sono ciò che i vostri sistemi contabili ed ERP si aspettano.
* **Nessuna modifica manuale**: Il vostro team non deve invertire il segno a mano per ogni nota di credito.
* **Coerenza**: Ogni nota di credito viene trattata allo stesso modo in tutta l'organizzazione.

### Come usarla

1. Vai su **Impostazioni**.
2. Seleziona **Elaborazione documenti**.
3. Seleziona **Modulo** e apri **Document Integration**.
4. Apri la sezione **Tipo di documento**.
5. Trova **Imposta segno negativo per le note di credito** e attiva o disattiva l'interruttore.

### Quando usare questa funzione

* **Lasciala attivata** se il tuo sistema contabile o ERP si aspetta che le note di credito arrivino con importi negativi. Rischio: l'impostazione modifica gli importi contabilizzati, quindi controlla il tipo di fattura dei tuoi documenti prima di cambiarla.
* **Disattivala** solo se il tuo sistema a valle gestisce già il segno da sé o si aspetta che gli importi delle note di credito rimangano positivi.

## Tipo di documento errato?

Questa impostazione dipende dalla corretta classificazione delle note di credito. Se un eDoc viene memorizzato come Invoice, verificate prima la trasformazione, Extraction Paths e gli script successivi. Seguite la [guida alla diagnosi della classificazione](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) prima di modificare i segni o riavviare l’elaborazione dei documenti esistenti.

# Storia dell’approvazione

La Storia dell’approvazione mostra come un documento ha attraversato il [flusso di approvazione](README.md): chi lo ha approvato o rifiutato, quando e con quale nota. Risponde direttamente nel documento alla domanda di audit «chi ha rilasciato questo documento?», senza dover cercare nei log.

## Cosa vedono gli utenti

Con l’opzione attiva, la schermata di approvazione e la convalida dei campi offrono la storia delle approvazioni del documento. È una cronologia con una voce per ogni decisione:

* il nome del revisore, con il gruppo a cui era assegnato il documento,
* la data e l’ora della decisione,
* un’etichetta **Approvato** o **Rifiutato** (i rifiuti sono mostrati in rosso),
* la nota inserita dal revisore, se presente.

Per un flusso con più approvatori, le voci mostrano la sequenza delle decisioni. Un documento senza alcuna decisione mostra **Non è disponibile lo storico delle approvazioni**.

## Attivare la storia

1. Apri **Impostazioni → Document Processing → Tipi di documento**.
2. Sulla scheda del tipo di documento, ad esempio **Invoice**, seleziona l’**icona a ingranaggio** per aprire **Altre impostazioni**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-document-types-it-20261009.png" alt="Pagina Tipi di documento con la scheda Invoice e l’icona a ingranaggio per Altre impostazioni"><figcaption><p>Apri Altre impostazioni sul tipo di documento di cui vuoi esaminare il flusso di approvazione.</p></figcaption></figure>

3. Espandi **Approvazione e rifiuto** e attiva **Storia dell’approvazione**. L’interruttore è separato da **Approvare prima dell’esportazione**, **Seconda approvazione** e **Timbro di approvazione**, quindi puoi mostrare la storia senza timbro e viceversa.

   <figure><img src="../../../../../../.gitbook/assets/dbdc222-approval-history-it-20261009.png" alt="Scheda Approvazione e rifiuto con l’interruttore Storia dell’approvazione accanto alle altre opzioni di approvazione"><figcaption><p>L’interruttore Storia dell’approvazione nella scheda Approvazione e rifiuto.</p></figcaption></figure>

L’impostazione vale per un solo tipo di documento. Decidi chi può vedere le decisioni prima di attivarla, perché la storia è visibile agli utenti che possono aprire la vista di approvazione del documento.

## Controllare il risultato

Approva o rifiuta un documento di prova di questo tipo, apri la sua vista di approvazione e confronta la storia con ciò che hai fatto: revisore, ora e nota. Se non è visibile alcuna storia, controlla il tipo di documento, lo stato del flusso, l’interruttore e i permessi di visualizzazione.

**Chi ha già deciso?** · [Approvazione e workflow](../../../../../../practice/50-cases.md#set-5)

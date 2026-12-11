# Passo successivo e rifiuto di un documento

Il rifiuto manuale salva il motivo senza inviare email. Prima di scrivere al fornitore, verifica se la convalida automatica ha già generato una notifica. [Instradamento delle notifiche](../notification-routing.md)

## Cosa fare dopo

<figure><img src="../../../../../.gitbook/assets/einvoice-report-next-step-it.png" alt="Valutazione, passo successivo e azioni del rapporto."><figcaption><p>Valutazione, passo successivo e azioni del rapporto.</p></figcaption></figure>

La **Assessment** dice in una frase se la fattura è conforme. Il blocco **Next step** ti dice cosa fare:

| Risultato | Passo successivo |
| --- | --- |
| Almeno un **errore** | Se hai modificato un’impostazione, riavvia l’elaborazione. Se il fornitore ha corretto la fattura, elabora il nuovo file come documento separato. |
| Solo **avvertenze** | Se il controllo è incompleto, consulta il codice prima di chiedere una correzione. Un avviso può segnalare la mancanza delle regole. [Codici nel rapporto di convalida](validation-findings.md) |

I pulsanti alla fine del rapporto:

* **Reject document**: apre la finestra di rifiuto (vedi sotto).
* **Report (HTML)** e **Report (XML)**: scaricano il rapporto, ad esempio per inviarlo al fornitore.
* **Close** (o **Back to document**): chiude il rapporto e ti riporta al documento.

## Rifiutare un documento

<figure><img src="../../../../../.gitbook/assets/einvoice-reject-dialog-it.png" alt="Finestra di rifiuto della fattura fittizia. Il rifiuto è stato annullato."><figcaption><p>Finestra di rifiuto della fattura fittizia. Il rifiuto è stato annullato.</p></figcaption></figure>

1. Nel rapporto, seleziona **Reject document**.
2. Controlla il **Reason**. DocBits lo compila dagli errori del rapporto. Puoi modificare il testo.
3. Seleziona **Reject document** per confermare. Lo stato cambia in **Rejected**. Il motivo viene salvato come nota e il rapporto rimane associato al documento.

Seleziona **Cancel** per lasciare il documento com'è.

> Solo gli utenti autorizzati a modificare i documenti vedono **Reject document**. Il pulsante è nascosto quando il documento è già rifiutato o completato.

## Rifiutare dalla schermata di errore

La [schermata di errore](validation-error-screen.md) offre la stessa azione **Reject** nel suo riquadro **Next step**. La finestra indica il file, il fornitore e il numero di fattura e ti informa che il documento riceve lo stato **Rejected** con una nota nella sua cronologia e che il fornitore non viene avvisato. Chiede un motivo e conferma con **Reject now**. Se qualcosa fallisce, il messaggio compare nella finestra e puoi riprovare. Il riquadro offre anche **Download invoice XML** (il file così come è stato ricevuto, ad esempio per restituirlo al fornitore) e **Print report**.

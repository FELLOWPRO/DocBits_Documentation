# Automazioni

Un'automazione esegue un compito secondo una pianificazione, a tuo nome. Descrivi che cosa fare e quando, e l'assistente DocBits lo esegue. Il risultato e le eventuali approvazioni in sospeso ti arrivano come notifiche in alto a destra.

Usi tipici: un rapporto settimanale sui certificati in scadenza, un elenco del lunedì dei contratti che terminano entro 90 giorni, un riepilogo dei nuovi documenti di una base di conoscenza.

## L'elenco delle automazioni

Apri **Company Brain** → **Automations**. Ogni scheda mostra il nome, la pianificazione, per esempio «Every Mon at 07:00», e lo stato:

| Stato | Significato |
| --- | --- |
| **Paused** | L'automazione non viene eseguita da sola. |
| **Next** con un orario | La prossima esecuzione pianificata. |
| **Ended** | Una pianificazione singola già eseguita. Eseguila subito oppure cambia l'orario prima di riattivarla. |

<figure><img src="../../.gitbook/assets/cb-automations-it.png" alt="Scheda Automations con schede di pianificazioni settimanali, ciascuna Every Mon at 07:00 e contrassegnata Paused, e una scheda New automation"><figcaption><p>L'elenco delle automazioni. Le pianificazioni settimanali dei modelli settoriali partono come Paused.</p></figcaption></figure>

Ogni scheda ha tre icone: **eseguire subito** (play), **modificare** (matita) e **eliminare** (cestino). **Eseguire subito** chiede una conferma e avvia un'esecuzione aggiuntiva senza cambiare la pianificazione.

## Creare un'automazione da una frase

1. Scegli **New automation**.
2. Scrivi che cosa fare e quando, per esempio: ogni venerdì alle 17, riassumi gli aggiornamenti della settimana nella base di conoscenza del prodotto.
3. Scegli **Continue with assistant**. L'assistente trasforma il testo in un'automazione. Con **Configure manually** compili tu stesso i campi.

<figure><img src="../../.gitbook/assets/cb-automation-describe-it.png" alt="Finestra Create a task with the assistant con il campo Task description e i pulsanti Configure manually e Continue with assistant"><figcaption><p>La finestra «Create a task with the assistant».</p></figcaption></figure>

## I campi di un'automazione

| Campo | Cosa fa |
| --- | --- |
| **Name** | Compare nell'elenco e nelle notifiche. |
| **Task** | Indica che cosa fare, quali fonti usare e come presentare il risultato. Nomina gli agenti che devono svolgerne delle parti e i loro incarichi. Nessuno controlla un'esecuzione, quindi l'assistente non può farti domande. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** oppure un **Custom cron** con cinque campi. Le esecuzioni distano almeno 5 minuti. Le prossime esecuzioni vengono mostrate in anteprima. |
| **Timezone** | La pianificazione segue l'orologio di questo fuso orario, compresa l'ora legale. |
| **Access** | **Read only**, **Ask first** o **Auto**. Vedi [Approvazioni e livelli di accesso](approvals.md). |
| **Conversation** | Ogni esecuzione avvia una nuova conversazione, oppure tutte le esecuzioni condividono una conversazione, così l'assistente vede le esecuzioni precedenti. |
| **Include the last successful result** | Avvia ogni nuova conversazione con l'ultimo risultato, per riepiloghi incrementali. |
| **If the last run is still going** | Cosa succede quando la prossima esecuzione scade mentre la precedente non è finita. |
| **Missed runs** | Cosa fare con le esecuzioni perse mentre il servizio era fermo. |
| **Approval wait** | Un'esecuzione che attende un'approvazione più a lungo di questo tempo fallisce. |
| **Max run time** | Un'esecuzione che dura più a lungo viene interrotta. |
| **Enabled** | Attiva o disattiva la pianificazione. |
| **Notify on success** | Notifica anche quando un'esecuzione riesce. Errori, approvazioni in sospeso e pause automatiche ti notificano sempre. |
| **Run model** | L'assistente DocBits integrato esegue ogni automazione. Puoi scegliere un altro modello di chat oppure mantenere quello predefinito. |

## Automazioni dei modelli settoriali

Ogni modello settoriale include un'automazione settimanale, per esempio un rapporto sulle scadenze, con la pianificazione «Every Mon at 07:00». Parte come **Paused**. La attivi con il campo **Enabled** nell'editor. Il risultato compare nella cronologia dell'assistente. Non c'è invio via e-mail.

## Eliminare un'automazione

Il cestino interrompe un'esecuzione in corso ed elimina le esecuzioni, le conversazioni e le standing approvals dell'automazione. L'operazione non può essere annullata.

## Limiti

* Un'automazione non fa domande a nessuno mentre è in esecuzione. Le modifiche che richiedono un'approvazione la sospendono e ti inviano una notifica.
* I rapporti settimanali dei modelli sono una preselezione automatica, non un elenco completo delle scadenze. Controlla le fonti.
* Nei nostri test la panoramica settimanale è stata eseguita con successo all'avvio manuale in otto dei nove modelli settoriali. Abbiamo verificato il risultato per esito e forma, non ogni riga per correttezza.

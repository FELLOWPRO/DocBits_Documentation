# Gestione delle Attività

**Gestione delle Attività** elenca le attività pianificate in background che DocBits esegue automaticamente, per esempio importazioni ricorrenti, pulizie e sincronizzazioni. Per ogni attività vedi quando è stata eseguita l'ultima volta, con quale frequenza viene eseguita e quando verrà eseguita di nuovo. Puoi anche avviare un'attività immediatamente. Usa la pagina quando devi verificare che un job ricorrente sia eseguito secondo la pianificazione, oppure per rieseguirlo al di fuori della pianificazione normale.

La pagina è disponibile per gli amministratori all'indirizzo `/settings/log-settings`. Non è elencata nel menu Impostazioni, perciò aprila con quell'indirizzo oppure da un link fornito dal supporto DocBits.

## L'elenco delle attività

| Colonna | Significato |
| --- | --- |
| **Attività** | Il nome dell'attività in background. |
| **Ultima esecuzione** | Data e ora dell'esecuzione più recente, mostrate nel formato di data configurato. |
| **Intervallo** | Con quale frequenza viene eseguita l'attività, per esempio ogni giorno a un'ora fissa. |
| **Prossima esecuzione** | Quando l'attività è pianificata per la prossima volta. |
| **Avvia ora** | Il pulsante di aggiornamento riesegue subito l'attività. |

* **Ricerca**: digita nel campo **Cerca attività** per trovare un'attività per nome.
* **Ordinamento**: usa le piccole frecce accanto all'intestazione di una colonna per ordinare l'elenco.
* **Riordino**: trascina l'intestazione di una colonna per spostarla.
* **Paginazione**: scegli **Attività per pagina** (10, 15, 20 o 25) in basso e usa i comandi di pagina per scorrere l'elenco.

## Avviare un'attività manualmente

Seleziona il pulsante di aggiornamento nella colonna **Avvia ora**. DocBits conferma con il messaggio che l'attività è stata riattivata, oppure con un messaggio di errore se non è stato possibile avviarla. La pianificazione regolare non viene modificata.

{% hint style="warning" %}
Un'attività avviata a mano viene eseguita per l'intera organizzazione, in aggiunta alla sua pianificazione normale. Avvia un'attività solo se sai cosa fa e non avviare ripetutamente la stessa attività mentre è ancora in esecuzione. Se non sei sicuro di quale attività eseguire, chiedi prima al supporto DocBits.
{% endhint %}

**Guide correlate** · [Registro attività](README.md)

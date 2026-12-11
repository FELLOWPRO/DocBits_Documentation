# Approvazioni e livelli di accesso

L'assistente DocBits può fare più che rispondere. Può creare un agente, impostare un'automazione o compilare un modulo. Prima di cambiare qualcosa te lo chiede, a meno che tu non abbia scelto diversamente. Questa pagina spiega i tre livelli di accesso e come approvare o rifiutare una modifica.

L'assistente agisce come te. Vede e modifica esattamente ciò che il tuo ruolo nel workspace consente. Il livello di accesso restringe ulteriormente questi limiti e non li amplia mai.

## I tre livelli di accesso

| Livello | Cosa fa l'assistente |
| --- | --- |
| **Read only** | Guarda, non cambia mai nulla. |
| **Ask first** | Ti chiede conferma prima di ogni modifica o cancellazione. |
| **Auto** | Esegue direttamente le modifiche recuperabili. Prima di cancellare chiede comunque conferma. |

## Scegliere il tuo livello

1. Apri **Company Brain** → **Settings** e resta su **My settings**.
2. Apri la scheda **Assistant**.
3. Sotto **Your preferences** scegli l'**Access level**.

Puoi cambiare il livello anche sotto il campo di input dell'assistente.

<figure><img src="../../.gitbook/assets/cb-access-level-it.png" alt="Company Brain, Settings, scheda Assistant, My settings: l'avviso che l'assistente può fare solo ciò che puoi fare tu e il livello di accesso con le scelte Read only, Ask first e Auto"><figcaption><p>Il livello di accesso in Settings, Assistant. In questo esempio l'amministratore del workspace lo ha limitato a «Ask first», quindi Auto non è disponibile.</p></figcaption></figure>

Nella stessa pagina scegli da dove si apre l'assistente (**Entry point**: **Page edge** o **Command palette only**) e il suo **Layout** (**Docked** o **Floating**). La command palette apre l'assistente in qualsiasi momento.

### Il limite impostato dal tuo amministratore

Un amministratore del workspace stabilisce l'**Highest access level** che i membri possono scegliere, sotto **Workspace** nella stessa pagina. Se il tuo amministratore lo ha limitato a «Ask first», **Auto** non è disponibile e la pagina lo indica. Con il limite **Read only** l'assistente non cambia nulla nel workspace. Gli amministratori possono anche dare all'assistente un nome che tutti i membri vedono (**Assistant name**).

## Approvare o rifiutare una modifica

Al livello **Ask first** una modifica si ferma e la chat mostra una scheda di approvazione con il titolo **Approval** o **Needs your review**. La scheda indica che cosa l'assistente vuole fare e i suoi argomenti.

* **Approve & run** esegue la modifica.
* **Reject** la scarta.
* **Allow this for the rest of the conversation** approva lo stesso tipo di modifica per la conversazione in corso.

Più richieste aperte compaiono una dopo l'altra in una barra con **Previous** e **Next**. Una richiesta a cui nessuno risponde resta in attesa in background. Puoi rispondere più tardi.

## Approvazioni nelle automazioni

Un'automazione viene eseguita senza di te e quindi non può farti domande. Al livello **Ask first** ogni modifica sospende l'esecuzione e ti invia una notifica («Automation needs approval»). Al livello **Auto** le modifiche reversibili vengono eseguite direttamente, mentre cancellazioni e azioni simili sospendono comunque l'esecuzione. Al livello **Read only** l'automazione si limita a leggere.

* Il campo **Approval wait** limita il tempo di attesa di un'esecuzione. Se dopo questo tempo è ancora in attesa, fallisce.
* Le **Standing approvals** elencano le chiamate che hai consentito per le esecuzioni successive. Ognuna riguarda risorse specifiche. Decadono quando cambiano la configurazione dell'agente dell'automazione, il tuo ruolo o il limite di accesso, quando scadono o quando restano inutilizzate a lungo. Gli strumenti che richiedono sempre un'approvazione non compaiono mai qui.

Vedi [Automazioni](automations.md).

## Cosa le approvazioni non coprono

Un'approvazione controlla le modifiche che l'assistente apporta. Non verifica se una risposta è corretta. Apri la fonte di ogni risposta prima di agire. Vedi [Chat con le fonti](chat-with-sources.md).

<!-- Belegstand: Zugriffsstufen, Obergrenze, Freigabekarte, Standing approvals aus agent.ts (Frame-Code, locales en-US) und Oberfläche dev (Settings, Assistant, Access level mit Hinweis "Your workspace admin capped it at Ask first"). Freigabekarte im Chat selbst nicht in einem Lauf im Browser gesehen. -->

# Settings Assistant

Il **Settings Assistant** è un pannello di chat nell'area Impostazioni. Fai una domanda in linguaggio naturale; l'assistente legge la configurazione della tua organizzazione, risponde e ti porta direttamente all'impostazione giusta. Può anche avvisarti quando qualcosa nella tua configurazione ha smesso di funzionare e, con la tua conferma, modificare un'impostazione al posto tuo. Trova inoltre la pagina di aiuto corrispondente su docs.docbits.com.

È più utile quando sai **che cosa** vuoi ("non dividere più i documenti in base ai codici a barre") ma non **dove** si trova l'impostazione, oppure quando ti chiedi **perché** qualcosa non accade ("Perché l'abbinamento ordini non è attivo?").

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-it.png" alt="Il pannello del Settings Assistant sul lato destro dell'area Impostazioni, con un saluto per la pagina attuale, tre domande di esempio e il campo della domanda"><figcaption><p>Il Settings Assistant nella pagina Company Information: un saluto per la pagina attuale, tre domande di esempio e il campo della domanda.</p></figcaption></figure>

Che cosa puoi chiedere e che cosa può modificare è descritto in [Settings Assistant: cosa può fare la chat](settings-assistant-chat.md).

## Chi può usarlo

* L'**amministratore dell'organizzazione** attiva o disattiva l'assistente per l'intera organizzazione. È **disattivato per impostazione predefinita**.
* Una volta attivato, ogni amministratore che può aprire **Settings** può mostrare o nascondere il pannello per sé.
* Le modifiche (applicare una raccomandazione, disattivare o eliminare una connessione di importazione, creare una regola) sono riservate agli **amministratori dell'organizzazione**. Gli altri utenti ricevono il messaggio _Available to administrators only._

## Attivarlo

1. Vai a **Settings → Organization & Access → Company Information**.
2. Apri la sezione **Assistants**.
3. Attiva **Enable the settings assistant**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-it.png" alt="La sezione Assistants in Company Information con gli interruttori per il settings assistant, il validation assistant e la voce fuori campo di spiegazione"><figcaption><p>La sezione Assistants. Il settings assistant ha un proprio interruttore; il validation assistant e la voce fuori campo di spiegazione sono funzioni separate.</p></figcaption></figure>

Un breve messaggio conferma **Settings assistant enabled**. Finché l'interruttore è disattivato, il pannello e il suo pulsante non compaiono da nessuna parte.

{% hint style="warning" %}
Il **Validation assistant** nella stessa sezione è una funzione diversa. Spiega i campi bloccanti all'interno di un documento e non può modificare alcuna impostazione. Attivare o disattivare l'uno non influisce sull'altro.
{% endhint %}

## Aprire e chiudere il pannello

In ogni pagina dell'area Impostazioni un piccolo **pulsante a forma di lampada del genio** accanto al campo di ricerca delle impostazioni mostra o nasconde l'assistente.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-it.png" alt="La pagina Company Information nelle Impostazioni con la navigazione a sinistra, la pagina al centro e il pannello del Settings Assistant a destra"><figcaption><p>L'assistente si trova sul lato destro di ogni pagina delle Impostazioni. Il pulsante per mostrarlo o nasconderlo è l'icona della lampada accanto a <strong>Search Settings</strong> in alto nella navigazione.</p></figcaption></figure>

* Il pannello ricorda la tua scelta per ogni utente.
* Su uno schermo largo (1280 pixel e oltre) si affianca alla pagina e puoi trascinarne il bordo per cambiarne la larghezza. Su uno schermo stretto si apre come sovrapposizione; **Esc** o un clic all'esterno lo chiude.
* **New chat** (l'icona del fumetto nell'intestazione) cancella la conversazione. La conversazione sopravvive a un ricaricamento della pagina, ma non alla chiusura della scheda del browser.

## Fare la prima domanda

1. Apri **Settings** e vai nell'area per cui ti serve aiuto. Se il pannello è nascosto, seleziona il pulsante a forma di lampada.
2. Fai clic su una delle tre domande suggerite per la pagina attuale, oppure scrivi la tua domanda e premi **Enter**. Ad esempio: «Dove posso modificare le regole di validazione delle fatture?»
3. Leggi la risposta. Usa **Open setting** per saltare all'impostazione, oppure il collegamento alla documentazione per la procedura completa.

Indica l'impostazione o l'attività che vuoi completare. Se una risposta non ha una fonte utile, rendi la domanda più specifica oppure cerca direttamente nella [documentazione di DocBits](https://docs.docbits.com/italian).

## Che cosa conosce l'assistente

* **La tua configurazione.** Legge le impostazioni della tua organizzazione per rispondere a domande come "L'importazione e-mail è attiva per noi?". Non legge il contenuto delle fatture caricate né di altri documenti aziendali. Per cercare in quelli, usa [Fulltext Search](../document-processing/module/fulltext-search.md).
* **Le pagine di aiuto pubbliche.** I collegamenti alla documentazione rimandano a docs.docbits.com. La ricerca nella documentazione usa le pagine di aiuto in **inglese** e **tedesco**; quando l'interfaccia di DocBits è in un'altra lingua, l'assistente ripiega sui risultati in inglese e la pagina collegata mostra la propria lingua. Una pagina appena pubblicata può impiegare un po' di tempo per comparire nell'assistente.

## Risoluzione dei problemi

| Problema | Causa e soluzione |
|---|---|
| Nell'area Impostazioni non c'è il pulsante a forma di lampada | L'interruttore dell'organizzazione è disattivato. Un amministratore dell'organizzazione lo attiva in **Company Information → Assistants**. |
| In Company Information manca la sezione **Assistants** | La vedono solo gli amministratori dell'organizzazione. |
| Il pannello dice **The assistant is being set up** | La funzione non è ancora disponibile nel tuo ambiente. |
| Il pannello c'è, ma le risposte dicono _Available to administrators only._ | Il tuo account non è un amministratore dell'organizzazione. |

## Pagine correlate

* [Settings Assistant: cosa può fare la chat](settings-assistant-chat.md)
* [Company Information](../global-settings/company-information/README.md)

**Perché manca la lampadina?** · [Connessioni e accesso](../../../practice/50-cases.md#set-4)

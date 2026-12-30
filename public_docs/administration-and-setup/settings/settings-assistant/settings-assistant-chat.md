# Settings Assistant: cosa può fare la chat

La chat del [Settings Assistant](README.md) risponde a domande sulle tue impostazioni, ti avvisa quando un'importazione smette di funzionare e, con la tua conferma, modifica un'impostazione al posto tuo. Ti evita di cercare nel menu Impostazioni quando sai **che cosa** vuoi ma non **dove** si trova l'impostazione, oppure quando ti chiedi **perché** qualcosa non accade.

{% hint style="warning" %}
L'assistente può modificare le impostazioni della tua organizzazione attiva, compresi la disattivazione di tipi di documento e l'eliminazione di un campo o di una connessione di importazione. Non cambia mai nulla di propria iniziativa: vedi sempre un'anteprima e confermi prima. Leggi l'anteprima con attenzione, in particolare i valori **current → proposed**. Vedi [Modificare le impostazioni in sicurezza](#modificare-le-impostazioni-in-sicurezza).
{% endhint %}

## Cosa può fare

| Vuoi… | Esempio | Cosa ottieni |
|---|---|---|
| Trovare un'impostazione | "Dove trovo le impostazioni di importazione e-mail?" | Il percorso (ad esempio Settings / Import) e un pulsante **Open setting** che salta all'impostazione e la evidenzia |
| Capire un'impostazione | "Come abilito il rilevamento dei codici a barre?" | Una breve spiegazione di ogni impostazione corrispondente: quando attivarla, quando lasciarla disattivata |
| Controllare la tua configurazione | "Perché l'abbinamento ordini non è attivo?" | Il valore attuale di ogni impostazione correlata nella tua organizzazione (**Current: On** o **Current: Off**) e quale ti blocca |
| Individuare un'importazione guasta | Una scheda rossa in alto nel pannello | Quale casella e-mail o connessione FTP non funziona, quante volte e un probabile motivo |
| Modificare un'impostazione in sicurezza | **Switch off** su una casella e-mail guasta in una scheda di segnalazione | Un'anteprima della modifica. Nulla viene salvato finché non confermi. |
| Conoscere una pagina | **Watch video explanation** | Un breve video per la pagina in cui ti trovi (solo pagine selezionate) |

## Fare domande

Scrivi una domanda nel campo in basso ("Ask a question about your settings…") e premi **Enter**. L'assistente mostra cosa sta facendo ("Reading configuration…", "Searching documentation…", "Writing answer…") e puoi fermarlo in qualsiasi momento con **Stop**.

Quando apri il pannello in una pagina delle impostazioni, ti saluta per **quella pagina** e propone tre domande adatte. Fai clic su una domanda e viene inviata subito. Durante una conversazione, il chip **Help with this page** resta in basso e chiede "What can I configure on this page?".

| Pagina | Domande di esempio |
|---|---|
| Company Information | "Come modifico l'indirizzo della nostra azienda?", "Dove carico il nostro logo?", "Quali domini sono registrati per la nostra organizzazione?" |
| Import | "L'importazione tramite e-mail è attiva per noi?", "A quale indirizzo e-mail inviamo i documenti?", "Come configuro un'importazione FTP o SFTP?" |
| Classify & Extract | "Quale modello di IA viene utilizzato per l'estrazione?", "La suddivisione dei documenti tramite codici a barre è attiva per noi?", "Posso utilizzare un altro modello di IA per un fornitore?" |
| Users | "Come invito un nuovo utente?", "Come assegno a un utente il ruolo di amministratore?", "Come disattivo un utente?" |
| Settings overview | "Come attivo il rilevamento dei codici a barre?", "Perché l'abbinamento degli ordini non è attivo?", "Dove trovo le impostazioni di importazione tramite e-mail?" |

### Scegliere un esperto

Il pulsante accanto al campo della domanda mostra **Automatic** finché non scegli un esperto. Fai clic per aprire **Choose an expert**:

| Esperto | Copre |
|---|---|
| Automatic | In base alla tua domanda |
| DocBits Table Expert | Righe, colonne e addestramento |
| PO-Matching | Ordini di acquisto e ricevimenti |
| Export | Errori, mappatura e Infor IDM |
| Touchless & readiness | Ridurre i passaggi manuali |
| Rules & scripts | Progettare e testare la validazione |
| Document types & fields | Riconoscimento, layout e campi obbligatori |

Scegli un esperto quando conosci già l'area della tua domanda; con **Automatic** l'assistente decide in base alla tua domanda. Finché un esperto è selezionato e la conversazione è vuota, il pannello propone una domanda suggerita per quell'esperto. L'esperto resta selezionato per le domande che invii finché non torni a **Automatic** o inizi una nuova conversazione. Mentre una risposta è in corso, il selettore non è disponibile.

### Esempio: trovare un'impostazione

Chiedi **"Come modifico l'indirizzo della nostra azienda?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-it.png" alt="L'assistente risponde con il percorso verso l'indirizzo dell'azienda e un pulsante Open setting"><figcaption><p>La risposta indica il punto; la scheda riporta il percorso esatto e un pulsante <strong>Open setting</strong>.</p></figcaption></figure>

Fai clic su **Open setting**: DocBits apre la pagina, scorre fino all'impostazione e la evidenzia per qualche secondo.

### Esempio: capire un'impostazione che ha più nomi

Chiedi **"Come abilito il rilevamento dei codici a barre?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-it.png" alt="L'assistente spiega le tre impostazioni dei codici a barre e quando abilitare ciascuna"><figcaption><p>Quando un termine corrisponde a più impostazioni, l'assistente le elenca una per una con <strong>Enable when</strong> e <strong>Leave off when</strong>.</p></figcaption></figure>

"Rilevamento dei codici a barre" può indicare tre impostazioni diverse, perciò l'assistente chiede _Did you mean: QR Code Extraction, Barcode Assignment, or Split Document on Barcode?_ e spiega ciascuna:

* **QR Code Extraction**: legge automaticamente codici a barre e codici QR supportati durante l'elaborazione. Abilitala quando i tuoi documenti riportano codici utili.
* **Barcode Assignment**: consente a un revisore di assegnare manualmente i valori dei codici a barre decodificati ai campi durante la validazione. Richiede che l'estrazione rilevi prima il codice e non rende l'elaborazione touchless.
* **Split Document on Barcode**: divide un file caricato in documenti separati in corrispondenza delle pagine separatrici. Usala solo quando i codici separatori sono affidabili.

### Esempio: scoprire perché qualcosa non accade

Chiedi **"Perché l'abbinamento ordini non è attivo?"**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-it.png" alt="L'assistente mostra il valore attuale di ogni impostazione dell'abbinamento ordini"><figcaption><p>Per una domanda "perché" l'assistente legge la tua configurazione e mostra ogni impostazione con il suo valore <strong>Current</strong>.</p></figcaption></figure>

In questo esempio il PO Matching è **On** per tutti e quattro i tipi di documento e l'impostazione **Auto export if PO matched 100%** è **Off**, perciò l'abbinamento e l'esportazione automatici non vengono eseguiti. Ogni scheda mostra **Current: On / Off** e un pulsante **Open setting**, così puoi correggere subito. Per le regole di abbinamento e le tolleranze vedi [Regole di abbinamento degli ordini di acquisto](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Per capire perché i documenti di un fornitore non vengono abbinati, apri [Touchless Intelligence: diagnosi dell'abbinamento ordini](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Esempio: regole di validazione personalizzate

In **Settings → Document Types → Custom Validation Rules** il pannello propone domande per quella pagina, come **Which validation rules exist for this document type?** e **What happens when a validation rule fails?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-it.png" alt="La pagina Custom Validation Rules con l'elenco delle regole al centro e il Settings Assistant con tre domande suggerite a destra"><figcaption><p>La pagina <strong>Custom Validation Rules</strong> con l'assistente sulla destra.</p></figcaption></figure>

Usa qui l'assistente per trovare l'impostazione giusta e capire cosa fa una regola. Per creare o modificare una regola, lavora nella pagina stessa: vedi [Regole di validazione personalizzate](../global-settings/document-types/custom-validation-rules.md) e [Duplicare una regola di validazione personalizzata](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Non confondere **Custom Validation Rules** (regole per i campi di un tipo di documento) con **E-Invoice Validation** (il controllo dei file XRechnung, ZUGFeRD e Factur-X).

### Link e screenshot nelle risposte

* Le risposte possono contenere collegamenti **View documentation**. Puntano solo a docs.docbits.com e si aprono in una nuova scheda. Compaiono quando la ricerca nella documentazione è disponibile per il tuo ambiente.
* Le risposte possono mostrare **screenshot** della documentazione. Fai clic su una miniatura per ingrandirla.
* **Copy answer** (la piccola icona di copia accanto a una risposta) copia il testo.

Se una domanda esula dall'area delle impostazioni, oppure l'assistente non trova nulla al riguardo nelle informazioni DocBits di cui dispone, lo dice (_I can't find anything about … in the DocBits information available here_) e rimanda alla pagina più vicina. Non tira a indovinare.

## Segnalazioni: l'assistente ti avvisa

Quando qualcosa nella tua configurazione ha smesso di funzionare, in alto nel pannello compare una **scheda rossa**. Non devi chiedere nulla. L'assistente controlla di nuovo ogni volta che apri il pannello e ogni volta che torni alla scheda del browser.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-it.png" alt="Una scheda di segnalazione espansa che mostra una casella e-mail disattivata dopo tre tentativi falliti"><figcaption><p>Una segnalazione espansa: la casella, il suo stato (<strong>Switched off</strong>), il numero di tentativi falliti e il motivo.</p></figcaption></figure>

Attualmente ci sono due controlli:

| Controllo | Titolo della scheda | Cosa conta |
|---|---|---|
| Importazione e-mail | "Email import: 1 mailbox affected" | Caselle con accessi falliti |
| Importazione FTP | "FTP import: 2 connections affected" | Connessioni con tentativi di connessione o di accesso falliti |

Ogni scheda ha tre pulsanti:

* **Show errors** (poi **Hide**) elenca fino a dieci caselle o connessioni interessate con lo stato (**Switched off** o **Retrying**), il numero di tentativi falliti e il motivo.
* **Open import settings** apre **Settings → Import**.
* **Help me fix this** avvia una chat in cui l'assistente ti guida attraverso il motivo.

La riga di riepilogo indica la gravità: _Switched off: nothing is being imported from here._ significa che non arriva nulla; _Still being retried, but imports are probably failing._ significa che DocBits continua a provare ma l'accesso non funziona; una combinazione dei due casi appare, ad esempio, come _1 switched off, 2 still being retried._

### Motivi che puoi vedere

| Motivo mostrato | Cosa fare |
|---|---|
| Sign-in blocked by policy (ad esempio autenticazione di base disattivata, oppure è richiesta una password per app/MFA) | Chiedi all'amministratore della posta una password per app oppure passa la casella all'autenticazione moderna |
| Sign-in rejected (check username and password) | La password è cambiata. Inserisci quella nuova nelle impostazioni di importazione |
| Mailbox or path not found | La casella è stata rinominata o eliminata. Controlla l'indirizzo o la cartella |
| Server not reachable | Controlla il nome del server e il tuo firewall |
| Timeout while connecting | Il server è lento o bloccato. Riprova più tardi |
| Certificate or TLS connection failed | Controlla l'impostazione di crittografia e il certificato del server |
| Reason could not be determined | Apri le impostazioni di importazione e prova la connessione |

### Disattivare o eliminare una connessione guasta

In una riga espansa puoi usare **Switch off** (mostrato solo finché la connessione è attiva) oppure **Delete**. Entrambi chiedono prima una conferma. Dopo **Switch off** compare una riga di risultato con un pulsante **Undo**. **Delete è definitivo**: _It is removed permanently and cannot be undone_, e la riga di risultato non ha **Undo**. Se nel frattempo qualcun altro ha modificato la casella, vedi _This mailbox was changed in the meantime. Please check it and try again._ e non viene modificato nulla.

## Modificare le impostazioni in sicurezza

L'assistente non cambia mai nulla di propria iniziativa. Ogni modifica segue gli stessi passaggi:

1. **Anteprima**: vedi l'impostazione, il suo ambito (**Organization**) e il valore **current → proposed**. Non è ancora stato salvato nulla.
2. **La tua conferma**: fai clic su **Confirm** (o **Yes**). Solo un amministratore dell'organizzazione può farlo.
3. **Riga di risultato**: la chat mostra **Changed: (impostazione) → (valore)**.
4. **Undo**: dove una modifica può essere annullata, un pulsante con conto alla rovescia (ad esempio "14 min left") permette di annullarla entro 15 minuti. La modifica viene registrata anche nel log.

Se il valore è cambiato da quando hai aperto la finestra, vedi _This setting changed since you opened this dialog. Preview it again._ e non viene applicato nulla.

**Esempio (illustrativo).** Una scheda di raccomandazione per **Auto export if PO matched 100%** mostra un pulsante **Apply** accanto a **Open setting**. Fai clic su **Apply**; la finestra **Apply this change?** mostra _Current: Off → Proposed: On_; fai clic su **Confirm**; compare **Setting updated.** con un pulsante **Undo**. Le schede senza pulsante **Apply** servono solo alla navigazione: usa **Open setting** e modifica tu il valore.

### Cosa può modificare l'assistente

| Modifica | Richiesta di esempio (illustrativa) |
|---|---|
| Una singola impostazione dell'organizzazione (**Apply** su una raccomandazione) | "Attiva l'abbinamento ordini e l'esportazione automatici" |
| Attivare o disattivare tipi di documento | "Disattiva il tipo di documento Delivery Note" |
| Rinominare un gruppo di accesso | "Rinomina il gruppo Buyers in Purchasing" |
| Modalità di ricerca di un campo di lookup (Auto o Manual) | "Cerca i fornitori manualmente invece che automaticamente" |
| Eliminare un campo | "Elimina il campo Cost Center" |
| Creare da un catalogo una regola di validazione inattiva | Apri **Custom Validation Rules** e descrivi il controllo |
| Creare una regola di trasformazione inattiva | "Crea una regola che rimuove i trattini dalla partita IVA del fornitore" |
| Disattivare o eliminare una connessione di importazione | Usa i pulsanti nella scheda di segnalazione |

Disattivare un tipo di documento, eliminare un campo ed eliminare una connessione di importazione incidono sull'elaborazione in corso. Controlla due volte l'anteprima. L'eliminazione di una connessione di importazione non può essere annullata e, per le altre modifiche, non dare per scontato che **Undo** sia disponibile.

### Bozze di regole

Se chiedi una **regola di trasformazione**, l'assistente mostra prima una **Rule preview**: il nome della regola e una frase semplice ("Remove dashes from the supplier VAT number"), la destinazione (campo dell'intestazione, colonna di una tabella, righe di una tabella, attributo del documento) e una prova su documenti di esempio, ad esempio **Applies to 4 of 5 samples** (i numeri sono un esempio), con ogni documento contrassegnato come **Applies**, **Does not apply** o **Applies, no change**.

Con **Create rule** la salvi. La regola viene creata **inattiva**: la attivi tu dopo averla controllata. Puoi annullare la creazione per 15 minuti; dopo, elimina la regola nell'elenco delle regole.

## Guide passo dopo passo

Per le attività più ampie, l’assistente La guida passo dopo passo:

* [Recuperare le esportazioni non riuscite](rescue-failed-exports.md): `/export`
* [Go-live passo dopo passo](go-live-step-by-step.md): `/golive`
* [Migliorare un fornitore](improve-a-supplier.md): `/suppliers`
* [Trasferire le impostazioni a un’altra organizzazione](bring-settings-to-another-organisation.md): `/transport`
* [Perché non è possibile vedere o modificare un documento?](ask-for-document-access.md): per tutti gli utenti, nella dashboard e nel documento

## Spiegazioni video

In pagine selezionate (attualmente **Layouts**, **Users** e **Sub-Organizations**) l'assistente offre **Watch video explanation**. Il video viene riprodotto nel pannello, ha sottotitoli e una trascrizione (**Show transcript**) e usa la tua lingua quando esiste una versione.

## Limiti e messaggi

Una domanda può contenere fino a 4000 caratteri, una conversazione conserva gli ultimi 50 turni nel tuo browser e tramite l'assistente si possono creare al massimo 10 regole all'ora.

| Messaggio | Significato |
|---|---|
| Too many requests. Please wait a moment. | Hai inviato molte domande in fretta. **Retry** diventa attivo dopo una breve attesa. |
| Available to administrators only. | Il tuo account non è un amministratore dell'organizzazione. |
| The assistant is temporarily unavailable. | Riprova tra qualche minuto. |
| The assistant is taking too long to respond. | La risposta non è iniziata in tempo. Fai clic su **Retry**. |
| Something went wrong. Please try again. | Un errore generico. L'**Error ID** può essere copiato per il supporto. |
| The assistant is being set up | La funzione non è ancora disponibile nel tuo ambiente. |
| You've switched organizations — this response no longer applies here. | Hai cambiato organizzazione mentre una risposta o una modifica era aperta. |

## Suggerimenti

* Chiedi **una cosa alla volta**. "Dove si trova l'importazione e-mail ed è attiva?" funziona meglio come due domande.
* Di' **cosa vuoi ottenere**, non il nome di un'impostazione. "Voglio che le fatture vengano esportate senza che nessuno le controlli" trova le impostazioni giuste.
* Non sei sicuro? Usa **Open setting** e guarda la pagina.

## Pagine correlate

* [Settings Assistant](README.md)
* [Dashboard di analisi](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Come verifico una proposta di modifica?** · [Gestione e consegna](../../../practice/50-cases.md#set-9) · [Amministratore dell’organizzazione · modificare l’estrazione dei codici QR](../../../practice/50-cases.md#chat-5)

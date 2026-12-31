# Passaggi e blocchi predefiniti

Questa pagina spiega come costruire un template nell'editor ([Modelli](templates.md)): i gruppi di passaggi, le
impostazioni avanzate di un passaggio, i blocchi predefiniti e come un test trasmette valori da un passaggio al successivo.

## Aggiungere un passaggio

Nell'editor del template, seleziona **+ Aggiungi passaggio**. Il menu **Cosa dovrebbe succedere ora?** elenca i passaggi. I cinque
passaggi di base sono **Apri pagina**, **Clic**, **Inserisci qualcosa**, **Aspetta che qualcosa sia visibile** e **Verifica**.
Quattro gruppi contengono i passaggi più specializzati. Seleziona un gruppo per vedere i suoi passaggi:

| Gruppo | Passaggi |
|---|---|
| **Tabella** | **Verifica riga della tabella**, **Clicca sulla riga della tabella**, **Verifica numero**. Per gli elenchi come la lista dei documenti nella Dashboard. |
| **Pagina** | **Verifica indirizzo della pagina**, **Ricarica pagina** (vedi [Ricaricare e riprendere](reload-and-resume.md)), **Passa sopra l’elemento**. |
| **Documento** | **Attendi stato del documento**: attende che un documento raggiunga uno stato, per esempio *Pronto per la convalida*. |
| **Valori** | **Memorizza valore**: conserva un testo della pagina per i passaggi successivi. |

I **Blocchi predefiniti** aggiungono diversi passaggi in una volta (vedi sotto). **Di più** offre ulteriori passaggi: selezionare un'opzione, caricare un file, premere un tasto,
attivare un interruttore e fare uno screenshot (i passaggi di screenshot vengono saltati dal runner nel browser).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-it.png" alt="Menu Aggiungi passaggio con il gruppo Pagina aperto"><figcaption><p>Nel gruppo «Pagina» puoi verificare l’indirizzo della pagina, ricaricarla o passare il puntatore su un elemento.</p></figcaption></figure>

Per puntare un passaggio a un elemento della pagina, selezionalo nell'elenco o usa **Pick in app**
([Pick an Element in the App](pick-in-app.md)).

## Impostazioni Advanced di un passaggio

Ogni passaggio ha una riga **Avanzate**. Selezionala per aprire le impostazioni di quel passaggio. La riga compressa mostra cosa hai
cambiato, per esempio *Avanzate · 120 s* o *Avanzate · Pulizia*.

| Impostazione | Significato |
|---|---|
| **Limite di tempo (secondi)** | Quanto tempo il passaggio può impiegare, fino a 120 secondi. Lascialo vuoto per il valore predefinito di 30 secondi. I passaggi che attendono un documento hanno un proprio limite più lungo. |
| **Tentativi** | Quante volte DocBits ripete il passaggio se fallisce (da 0 a 3). |
| **Passaggio facoltativo (un errore non fa fallire il test)** | Se il passaggio fallisce, il log lo mostra come saltato con il suo errore e il test continua. |
| **Continue on failure** | Solo sui passaggi **Verifica**: il test continua dopo un controllo fallito e fallisce alla fine. A differenza di un passaggio facoltativo, il fallimento resta visibile come scostamento dell'esecuzione. |
| **Sezione** | **Preparazione**, **Verifica** o **Pulizia**. **Verifica** è il valore predefinito. |

I passaggi **Preparazione** preparano il test. I passaggi **Verifica** sono il test stesso. I passaggi **Pulizia** eliminano ciò che il test ha lasciato
dietro, per esempio un documento che ha caricato. **I passaggi di cleanup vengono eseguiti anche quando il test è fallito** o è andato in timeout, e
un passaggio di cleanup fallito non cambia mai il risultato del test. Devono essere gli ultimi passaggi del template; l'editor segnala un errore se un
passaggio normale segue un passaggio di cleanup. Non vengono eseguiti se interrompi il test o chiudi la scheda.
Un template con passaggi di cleanup viene salvato come schema 1.3 (vedi [For Developers](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-it.png" alt="Impostazioni avanzate del passaggio con la sezione Pulizia selezionata"><figcaption><p>I passaggi di pulizia vengono eseguiti anche se il test non riesce.</p></figcaption></figure>

**Continue on failure** è offerto solo sui passaggi **Verifica**, per esempio **Check field**. Con esso un controllo
fallito non ferma né il test né il file successivo di un template di regressione: il log registra il valore fallito e
il test termina come fallito. Lascialo disattivato quando un controllo fallito deve fermare il test in quel passaggio.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Impostazioni avanzate di attesa dello stato del documento con limite di 600 secondi"><figcaption><p>La schermata in inglese mostra l’opzione <strong>Continue on failure</strong> per proseguire dopo un errore.</p></figcaption></figure>

## Blocchi predefiniti

Seleziona **+ Aggiungi passaggio**, poi **Blocchi predefiniti**. Un blocco aggiunge i passaggi di una sequenza comune insieme ai
parametri necessari. Puoi modificare ogni passaggio in seguito.

| Blocco | Cosa aggiunge |
|---|---|
| **Carica un documento** | Apre la Dashboard, apre la finestra di caricamento, seleziona il file di test e conferma. |
| **Verifica un campo del documento** | Apre un documento e confronta un campo con un valore atteso. |
| **Verifica lo stato dell’esportazione** | Apre un documento e confronta il suo stato. |
| **Carica il documento e attendi l’elaborazione** | Carica il file di test, ricorda il nuovo documento e attende il suo stato. |
| **Trova riga nella tabella** | Verifica che esista una riga della lista della Dashboard con un dato numero di fattura e la apre. |
| **Memorizza valore** | Ricorda un testo della pagina per i passaggi successivi. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-it.png" alt="Elenco dei blocchi predefiniti nel menu Aggiungi passaggio"><figcaption><p>Un blocco aggiunge più passaggi insieme. Per esempio, puoi caricare un documento e attendere la fine dell’elaborazione.</p></figcaption></figure>

### Upload document and wait until processed

Usa questo blocco quando un passaggio successivo ha bisogno del documento che il test ha appena caricato. Riconosce il nuovo documento
da solo, non dalla riga in cima all'elenco, così un documento più vecchio non viene mai scelto per errore. Poi legge
`document_id` da **Field value → Validation header**, lo ricorda per il controllo dello stato e attende che il
documento raggiunga lo stato atteso (predefinito *Pronto per la convalida*, fino a 10 minuti; si ferma subito se il
documento ottiene lo stato *Error*).
Aggiunge i valori di input **fixture** (il file di test) e **expected_status**, e porta il tempo dell'intero test ad almeno 15 minuti.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Blocco di caricamento che legge document_id dall’intestazione della schermata di convalida"><figcaption><p>La schermata in inglese mostra come caricare il documento e attendere la fine dell’elaborazione.</p></figcaption></figure>

{% hint style="info" %}
**Dove finiscono i caricamenti:** se la tua organizzazione ha sotto-organizzazioni e la Dashboard le mostra tutte, la finestra di
caricamento normalmente chiede a quale sotto-organizzazione appartiene il documento. Un test non può rispondere a questa domanda. Mentre un
test viene eseguito nella scheda, il caricamento va alla **prima sotto-organizzazione che la finestra di dialogo offre**, senza chiedere.
Fuori da un test non cambia nulla. Per caricare in una determinata sotto-organizzazione, avvia il test dalla vista di quella
sotto-organizzazione.
{% endhint %}

### Find row in table

Il blocco verifica che la lista della Dashboard abbia una riga con il numero di fattura indicato (il valore di input **row_value**)
e la apre. Per cercare in un'altra colonna, cambia la colonna e il valore nel passaggio. Entrambi i passaggi appartengono al
gruppo **Tabella**; **Verifica numero** conta righe o qualsiasi altro elemento.

## Ricordare un valore e usarlo più tardi

Un test ha spesso bisogno di un valore che esiste solo mentre viene eseguito, per esempio l'ID di un documento appena caricato.

1. Aggiungi **Memorizza valore** (gruppo **Valori**). Scegli da dove viene il valore: un testo della pagina, l'indirizzo
   della pagina (una parte del percorso o un parametro di query) o una cella di una riga di tabella. Inserisci un nome in **Memorizza come**,
   per esempio `document_id`. Attiva **Tratta come segreto (mai mostrato)** per i valori che non devono apparire da nessuna parte.
2. In un passaggio successivo, scegli il valore ricordato invece di digitarne uno. Il passaggio mostra un chip come
   *document_id · memorizzato*. Nel JSON del template è scritto `{{vars.document_id}}`.

Due tipi di valori possono essere usati in un passaggio:

| Tipo | Scritto come | Proviene da | Esempio |
|---|---|---|---|
| **Input** | `{{params.name}}` | L'[input](inputs.md) salvato: è lo stesso per ogni esecuzione di quell'input. Crealo con il pulsante parametro accanto a un valore. | *fixture · cambia a ogni esecuzione* |
| **Remembered value** | `{{vars.name}}` | Un passaggio **Memorizza valore** precedente della stessa esecuzione. | *document_id · memorizzato* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-it.png" alt="Due passaggi per memorizzare l’identificativo del documento e verificarne lo stato"><figcaption><p>Il primo passaggio salva l’identificativo in document_id. Il secondo attende che lo stesso documento sia pronto per la convalida.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-it.png" alt="Passaggio per caricare un file di test tramite il parametro di input fixture"><figcaption><p>Con fixture puoi cambiare il file di test a ogni esecuzione senza modificare il passaggio.</p></figcaption></figure>

Un valore ricordato esiste solo per l'esecuzione corrente e non viene mai salvato nel template o nel log. I valori ricordati
sopravvivono a un [page reload](reload-and-resume.md) all'interno del test, a meno che siano contrassegnati come segreti.

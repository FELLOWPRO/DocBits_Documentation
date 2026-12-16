# Passaggi e blocchi predefiniti

Questa pagina spiega come costruire un template nell'editor ([Templates](templates.md)): i gruppi di passaggi, le
impostazioni **Advanced** di un passaggio, i blocchi predefiniti e come un test trasmette valori da un passaggio al successivo.

## Aggiungere un passaggio

Nell'editor del template, seleziona **+ Add step**. Il menu **What should happen next?** elenca i passaggi. I cinque
passaggi di base sono **Open page**, **Click**, **Enter something**, **Wait until something is visible** e **Check**.
Quattro gruppi contengono i passaggi più specializzati. Seleziona un gruppo per vedere i suoi passaggi:

| Gruppo | Passaggi |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Per gli elenchi come la lista dei documenti nella Dashboard. |
| **Page** | **Check page address**, **Reload page** (vedi [Reload and Resume](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: attende che un documento raggiunga uno stato, per esempio *Ready for validation*. |
| **Values** | **Remember value**: conserva un testo della pagina per i passaggi successivi. |

I **Ready-made blocks** aggiungono diversi passaggi in una volta (vedi sotto). **More …** offre ulteriori passaggi: selezionare un'opzione, caricare un file, premere un tasto,
attivare un interruttore e fare uno screenshot (i passaggi di screenshot vengono saltati dal runner nel browser).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Menu Add step con i gruppi Table, Page, Document e Values; il gruppo Page è aperto</p></figcaption></figure>

Per puntare un passaggio a un elemento della pagina, selezionalo nell'elenco o usa **Pick in app**
([Pick an Element in the App](pick-in-app.md)).

## Impostazioni Advanced di un passaggio

Ogni passaggio ha una riga **Advanced**. Selezionala per aprire le impostazioni di quel passaggio. La riga compressa mostra cosa hai
cambiato, per esempio *Advanced · 120 s* o *Advanced · Cleanup*.

| Impostazione | Significato |
|---|---|
| **Time limit (seconds)** | Quanto tempo il passaggio può impiegare, fino a 120 secondi. Lascialo vuoto per il valore predefinito di 30 secondi. I passaggi che attendono un documento hanno un proprio limite più lungo. |
| **Retries** | Quante volte DocBits ripete il passaggio se fallisce (da 0 a 3). |
| **Optional step (failure does not fail the test)** | Se il passaggio fallisce, il log lo mostra come saltato con il suo errore e il test continua. |
| **Continue on failure** | Solo sui passaggi **Check**: il test continua dopo un controllo fallito e fallisce alla fine. A differenza di un passaggio facoltativo, il fallimento resta visibile come scostamento dell'esecuzione. |
| **Section** | **Prepare**, **Check** o **Cleanup**. **Check** è il valore predefinito. |

I passaggi **Prepare** preparano il test. I passaggi **Check** sono il test stesso. I passaggi **Cleanup** eliminano ciò che il test ha lasciato
dietro, per esempio un documento che ha caricato. **I passaggi di cleanup vengono eseguiti anche quando il test è fallito** o è andato in timeout, e
un passaggio di cleanup fallito non cambia mai il risultato del test. Devono essere gli ultimi passaggi del template; l'editor segnala un errore se un
passaggio normale segue un passaggio di cleanup. Non vengono eseguiti se interrompi il test o chiudi la scheda.
Un template con passaggi di cleanup viene salvato come schema 1.3 (vedi [For Developers](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Impostazioni Advanced di un passaggio: limite di tempo, tentativi, passaggio facoltativo e sezione, con Cleanup selezionato</p></figcaption></figure>

**Continue on failure** è offerto solo sui passaggi **Check**, per esempio **Check field**. Con esso un controllo
fallito non ferma né il test né il file successivo di un template di regressione: il log registra il valore fallito e
il test termina come fallito. Lascialo disattivato quando un controllo fallito deve fermare il test in quel passaggio.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Impostazioni Advanced di un passaggio <strong>Wait for document status</strong> con <strong>Continue on failure</strong>.</p></figcaption></figure>

## Blocchi predefiniti

Seleziona **+ Add step**, poi **Ready-made blocks**. Un blocco aggiunge i passaggi di una sequenza comune insieme ai
parametri necessari. Puoi modificare ogni passaggio in seguito.

| Blocco | Cosa aggiunge |
|---|---|
| **Upload a document** | Apre la Dashboard, apre la finestra di caricamento, seleziona il file di test e conferma. |
| **Check a document field** | Apre un documento e confronta un campo con un valore atteso. |
| **Check export status** | Apre un documento e confronta il suo stato. |
| **Upload document and wait until processed** | Carica il file di test, ricorda il nuovo documento e attende il suo stato. |
| **Find row in table** | Verifica che esista una riga della lista della Dashboard con un dato numero di fattura e la apre. |
| **Remember value** | Ricorda un testo della pagina per i passaggi successivi. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Blocchi predefiniti nel menu Add step</p></figcaption></figure>

### Upload document and wait until processed

Usa questo blocco quando un passaggio successivo ha bisogno del documento che il test ha appena caricato. Riconosce il nuovo documento
da solo, non dalla riga in cima all'elenco, così un documento più vecchio non viene mai scelto per errore. Poi legge
`document_id` da **Field value → Validation header**, lo ricorda per il controllo dello stato e attende che il
documento raggiunga lo stato atteso (predefinito *Ready for validation*, fino a 10 minuti; si ferma subito se il
documento ottiene lo stato *Error*).
Aggiunge i valori di input **fixture** (il file di test) e **expected_status**, e porta il tempo dell'intero test ad almeno 15 minuti.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Passaggi del blocco Upload document and wait until processed</p></figcaption></figure>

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
gruppo **Table**; **Check count** conta righe o qualsiasi altro elemento.

## Ricordare un valore e usarlo più tardi

Un test ha spesso bisogno di un valore che esiste solo mentre viene eseguito, per esempio l'ID di un documento appena caricato.

1. Aggiungi **Remember value** (gruppo **Values**). Scegli da dove viene il valore: un testo della pagina, l'indirizzo
   della pagina (una parte del percorso o un parametro di query) o una cella di una riga di tabella. Inserisci un nome in **Remember as**,
   per esempio `document_id`. Attiva **Treat as secret (never shown)** per i valori che non devono apparire da nessuna parte.
2. In un passaggio successivo, scegli il valore ricordato invece di digitarne uno. Il passaggio mostra un chip come
   *document_id · remembered*. Nel JSON del template è scritto `{{vars.document_id}}`.

Due tipi di valori possono essere usati in un passaggio:

| Tipo | Scritto come | Proviene da | Esempio |
|---|---|---|---|
| **Input** | `{{params.name}}` | L'[input](inputs.md) salvato: è lo stesso per ogni esecuzione di quell'input. Crealo con il pulsante parametro accanto a un valore. | *fixture · cambia a ogni esecuzione* |
| **Remembered value** | `{{vars.name}}` | Un passaggio **Remember value** precedente della stessa esecuzione. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value memorizza l'ID del documento; il passaggio successivo attende quel documento</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>Un passaggio che usa il valore di input fixture</p></figcaption></figure>

Un valore ricordato esiste solo per l'esecuzione corrente e non viene mai salvato nel template o nel log. I valori ricordati
sopravvivono a un [page reload](reload-and-resume.md) all'interno del test, a meno che siano contrassegnati come segreti.

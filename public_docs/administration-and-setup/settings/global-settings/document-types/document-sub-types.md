# Sottotipi di documento

I sottotipi di documento sono versioni specializzate di un tipo di documento. Sotto il tipo di documento principale **Fattura**, ad esempio, possono esistere sottotipi come *Fattura standard*, *Fattura proforma* e *Fattura di storno*, ciascuno con requisiti di dati o regole di elaborazione leggermente diversi.

## Perché i sottotipi sono utili

* **Requisiti di elaborazione specifici** — diverse varianti dello stesso tipo di documento richiedono spesso campi, flussi di approvazione o regole di convalida diversi.
* **Personalizzazione organizzativa** — i sottotipi consentono di adattare l'elaborazione dei documenti ai propri processi invece di affidarsi a una configurazione generica.
* **Struttura chiara** — gli utenti possono passare da una variante all'altra di un tipo di documento e vedono solo le informazioni pertinenti a quella su cui stanno lavorando.
* **Coerenza e precisione** — sottotipi standardizzati raccolgono le stesse informazioni nella stessa struttura per ogni documento di quella variante.
* **Elaborazione efficiente** — modelli e flussi di lavoro predefiniti per un sottotipo riducono lo sforzo manuale e gli errori.

## Aprire i sottotipi di un tipo di documento

1. Vai su **Impostazioni → Elaborazione dei documenti → Tipi di Documento**.
2. Sulla scheda del tipo di documento, seleziona **Sottotipi di documento**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-it.png" alt="Pagina delle impostazioni Tipi di documento con la scheda Fattura e la riga di azioni con Layout, Campi, Tabelle, Regole di convalida, Regole di trasformazione, Script, Modello di formazione, E-Doc, Sottotipi di documento e Registri"><figcaption>Sottotipi di documento è una delle azioni su ogni scheda di un tipo di documento.</figcaption></figure>

La pagina elenca i sottotipi di quel tipo di documento con il relativo **Nome** e le **Azioni** disponibili per ciascuno.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-it.png" alt="La pagina Sottotipi di documento del tipo Fattura con il pulsante Nuovo e le colonne Nome e Azioni; l’elenco è vuoto e mostra Nessun record trovato"><figcaption><p>I sottotipi del tipo di documento selezionato; un tipo di documento senza sottotipi mostra un elenco vuoto.</p></figcaption></figure>

## Azioni su un sottotipo

Ogni riga offre le azioni seguenti:

* **Campi** — configura quali campi dati appartengono al sottotipo e come vengono gestiti.
* **Costruttore di layout** — apre il layout di questo sottotipo e consente di cambiare la disposizione dei campi.
* **Script** — associa o modifica gli script eseguiti quando viene elaborato un documento di questo sottotipo.
* **Copia** — duplica il sottotipo come punto di partenza per uno nuovo.
* **Modifica** — cambia il **Titolo** del sottotipo. Il **Nome** viene mostrato ma non può essere modificato.
* **Elimina** — rimuove il sottotipo quando non serve più.

## Aggiungere un sottotipo

Crea un sottotipo solo quando la variante richiede campi, layout o script propri. Se le differenze sono minime, un unico tipo di documento è più semplice da mantenere. Usa nomi chiari e coerenti, in modo che gli altri amministratori possano distinguere i sottotipi.

1. Seleziona **Nuovo** sopra la tabella.
2. Inserisci un **Nome**. Può contenere lettere, cifre, trattini e trattini bassi e DocBits lo memorizza in maiuscolo. Deve essere univoco all'interno del tipo di documento e non può essere modificato in seguito.
3. Inserisci un **Titolo** per il sottotipo. Entrambi i campi sono obbligatori.
4. Seleziona **Salva** per creare il sottotipo oppure **Annulla** per uscire senza crearlo.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-it.png" alt="La finestra Creare un nuovo sottotipo di documento con i campi Nome e Titolo, un’indicazione che il campo può contenere solo caratteri e trattini bassi, e i pulsanti Annulla e Salva"><figcaption><p>Un nuovo sottotipo viene creato nella finestra Creare un nuovo sottotipo di documento.</p></figcaption></figure>

Dopo il salvataggio, il nuovo sottotipo compare nell'elenco. I suoi campi, il layout e gli script non vengono impostati nella finestra **Nuovo**; apri il menu **Azioni** della riga e segui [Configurare i sottotipi](configure-subtypes.md). Per copiare o eliminare un sottotipo, vedi [Usare le azioni](using-actions.md).

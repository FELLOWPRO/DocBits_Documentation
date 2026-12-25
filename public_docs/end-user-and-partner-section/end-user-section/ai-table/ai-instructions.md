# Istruzioni AI

[AI Table](README.md) · [Structured Output per le tabelle](structured-output.md)

## Dai istruzioni all'AI

Sotto la tabella, la scheda **Istruzioni per l'IA** indica all'AI cosa fare in modo diverso. Ha due campi di input e quattro pulsanti che userai continuamente.

<figure><img src="../../../.gitbook/assets/ai-table-instructions-it.png" alt="Scheda Istruzioni per l'IA con prompt, colonne aggiuntive e pulsanti"><figcaption><p>La scheda Istruzioni per l'IA.</p></figcaption></figure>

* **Prompt per l'IA.** Scrivi un'istruzione per riga, in linguaggio semplice. Digita **@** per inserire il nome di una colonna, così l'AI sa esattamente a quale colonna ti riferisci.
* **Colonne aggiuntive per l'IA.** Scegli le colonne che l'AI deve restituire in aggiunta a quelle consuete.
* **Stato dell'addestramento.** Il chip mostra **Addestramento applicato** quando nell'ultima esecuzione è stato usato un addestramento salvato, oppure *Nessun addestramento applicato*.

<figure><img src="../../../.gitbook/assets/ai-table-prompt-mention-it.png" alt="Digitando @ si apre l'elenco delle colonne della tabella"><figcaption><p>Digita <strong>@</strong> nel prompt per scegliere una colonna. Non appena qualcosa è cambiato, <strong>Modifica del test</strong> compare accanto a <strong>Applicare</strong>.</p></figcaption></figure>

{% hint style="warning" %}
Un prompt modificato fa rileggere la tabella all'AI e può cambiare ogni colonna, non solo quella che avevi in mente. Controlla poi l'intera tabella.
{% endhint %}

### Suggerisci con Nexus

Non sai cosa scrivere? Fai clic su **Suggerisci con Nexus**. DocBits esamina l'estrazione di questo documento e propone istruzioni o colonne aggiuntive. Non viene applicato nulla finché non fai clic su **Inserisci** (aggiunge la riga al tuo prompt) oppure su **Aggiungi colonna**.

<figure><img src="../../../.gitbook/assets/ai-table-nexus-suggest-it.png" alt="Un suggerimento di Nexus con un pulsante Inserisci"><figcaption><p>Un suggerimento di Nexus. <strong>Inserisci</strong> lo copia nel prompt.</p></figcaption></figure>

Se la tua organizzazione ha disattivato il consulente AI, DocBits te lo comunica invece di fare suggerimenti.

### Testare, applicare, salvare: cosa fa ogni pulsante

| Pulsante | Cosa succede | Memorizzato per i documenti successivi? |
| --- | --- | --- |
| **Modifica del test** | Esegue la tua modifica e mostra un confronto. **Non viene scritto nulla**, né nel documento né come regola. | No |
| **Applicare** | Ricostruisce la tabella con le tue modifiche e inserisce il risultato in questo documento nell'editor. L'AI rilegge la tabella solo se il prompt o le colonne aggiuntive sono cambiati; altrimenti DocBits riutilizza il risultato AI salvato. Il risultato diventa permanente solo quando salvi il documento. | No |
| **Salva come addestramento** (tooltip *Salva le regole*) | Memorizza il prompt, le colonne aggiuntive, la mappatura delle colonne, le colonne nascoste, i formati degli importi e le impostazioni **Extract From** per questo layout del fornitore. I documenti successivi con questo layout vengono letti allo stesso modo. | Sì |
| **Cancellare** (tooltip *Eliminare le regole*) | Elimina le regole di tabella salvate di questo layout del fornitore, senza ulteriore conferma, ed estrae di nuovo la tabella senza di esse. Rimuove anche l'addestramento classico della tabella salvato per lo stesso layout. Salva il documento per conservare la nuova tabella. | Le rimuove |
| **Esportazione** | Scarica la tabella come file CSV. | No |

{% hint style="info" %}
Le rimappature dell'intestazione, **Cancellare la colonna**, **Formattazione degli importi**, **Extract From** e **Ripristino della colonna della tabella** si comportano come **Applicare**: ricostruiscono subito la tabella per questo documento e vengono salvate con il documento, non come regola. Solo **Salva come addestramento** insegna a DocBits per i documenti successivi.
{% endhint %}

Se il documento ha già righe abbinate a un ordine di acquisto, Applicare e Salva avvisano che **potresti perdere le connessioni all'Ordine di acquisto**. Scegli **Fatto** per continuare e abbinare di nuovo in seguito.

<figure><img src="../../../.gitbook/assets/ai-table-test-change-it.png" alt="Finestra Modifica del test con quattro celle modificate nella colonna DESCRIPTION"><figcaption><p>La finestra <strong>Modifica del test</strong> confronta il nuovo risultato con la tabella che vedi ora. Qui un'istruzione ha trasformato le quattro descrizioni in maiuscolo.</p></figcaption></figure>

La finestra **Modifica del test** conta cosa cambierebbe: celle modificate, colonne aggiunte, colonne mancanti e colonne riassegnate. Ogni cella è contrassegnata come **Aggiunto**, **Modificato**, **Mancante**, **Riassegnato** o **Invariato**. In fondo, la finestra elenca le evidenze dell'esecuzione: *Suggerimenti efficaci*, *Formazione selezionata*, *Politica della rubrica* e *Sovrascritture della richiesta utilizzate*. Scegli **Applica il risultato a questo documento** per recepirlo (poi salva il documento) oppure **Scartare** per eliminarlo. Se modifichi il prompt dopo il test, il risultato viene contrassegnato come obsoleto e devi testare di nuovo.

Dopo **Salva come addestramento** DocBits ti informa che l'addestramento verrà usato alla successiva rielaborazione; l'esecuzione corrente non lo ha ancora usato. Verifica sul documento successivo con questo layout che il chip indichi **Addestramento applicato**.

### Estrarre di nuovo la tabella AI passo per passo <a id="re-extract-the-ai-table-step-by-step"></a>

1. Apri il documento nella schermata di validazione e seleziona la scheda **AI Tabella estratta**. Devi poter modificare il documento.
2. Sotto la tabella, modifica **Prompt per l'IA** o **Colonne aggiuntive per l'IA**. Senza una modifica qui, l'AI non rilegge la tabella.
3. Scegli **Modifica del test** per confrontare prima, poi **Applica il risultato a questo documento**. Oppure scegli direttamente **Applicare**.
4. Se il documento è abbinato a un ordine d'acquisto, compare un avviso. **Fatto** prosegue e rimuove gli abbinamenti; poi abbina di nuovo le righe.
5. Controlla l'intera tabella, poi salva il documento. Se non salvi, la nuova tabella va persa.
6. Se i documenti successivi con questo layout devono essere letti allo stesso modo, scegli **Salva come addestramento**.

Altri modi per estrarre di nuovo la tabella, per esempio dopo un cambio del modello AI: [Estrarre di nuovo la tabella AI](README.md#re-extract-the-ai-table).

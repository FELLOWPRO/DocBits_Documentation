# Modalità annotazione

L'Annotation Mode permette di inserire note direttamente su un documento durante la validazione. Puoi modificare, spostare o eliminare una nota prima di scaricare un PDF annotato. L'amministratore deve prima attivare la funzione per l'organizzazione. Se un documento contiene annotazioni, queste vengono incluse quando si **esporta in IDM**.

## Attivare l'Annotation Mode

Un amministratore apre **Settings → Document Processing → Module → Document Integration → Document Type** e attiva **Annotation Mode**. Se durante la validazione non vedi il pulsante delle annotazioni, chiedi a un amministratore di controllare questa impostazione e i tuoi accessi.

<figure><img src="../../../../.gitbook/assets/dbdc-123-annotation-settings-en-20261101.png" alt="La sezione Document Type con Workflow Builder e Annotation Mode attivati"><figcaption><p><em>Immagine · inglese</em> — La scheda Document Type in Settings → Document Processing → Module → Document Integration. In questo esempio Annotation Mode è attivato.</p></figcaption></figure>

{% embed url="https://youtu.be/ay0gGtwlqRE" %}
Tutorial DocBits sull'Annotation Mode: aggiungere note in validazione e scaricare con/senza annotazioni
{% endembed %}

## Aggiungere una nota durante la validazione

1. Apri il documento nella [schermata di validazione](../../../../end-user-and-partner-section/end-user-section/validation-screen/README.md).
2. Seleziona il **fumetto** nella barra degli strumenti a destra. Il suggerimento dice **Activate annotation-mode**. Selezionalo di nuovo per uscire dall'Annotation Mode.
3. Trascina sulla parte del PDF in cui deve comparire la nota. Accanto all'area selezionata compare una piccola barra degli strumenti.
4. Seleziona la **penna** per aprire **Create/Edit Annotation**. Inserisci la nota in **Annotation-Text**. Puoi scegliere il carattere e la dimensione, usare **Bold** o *Italic* e impostare **Text-Color**. **Cancel** chiude la finestra senza applicare il testo; **Save** lo applica all'annotazione selezionata.
5. Usa il pulsante **disco** della barra delle annotazioni per salvare la modifica. Usa il pulsante **cestino** per rimuovere l'annotazione se non serve più.

<figure><img src="../../../../.gitbook/assets/annotation-mode-toolbar-en.png" alt="Pulsante a fumetto nella barra di validazione per entrare nell'Annotation Mode"><figcaption><p><em>Immagine · inglese</em> — Apri l'Annotation Mode dalla barra di validazione.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-edit-toolbar-en.png" alt="Barra delle annotazioni con penna per modificare, disco per salvare e cestino per eliminare"><figcaption><p><em>Immagine · inglese</em> — La barra compare dopo aver selezionato un'area sul PDF.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-en.png" alt="Finestra Create/Edit Annotation con carattere, dimensione, grassetto, corsivo, colore del testo, campo di testo, Cancel e Save"><figcaption><p><em>Immagine · inglese</em> — Scrivi e formatta la nota nella finestra delle annotazioni.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/annotation-mode-dialog-filled-en.png" alt="Finestra delle annotazioni con il testo di esempio Please check this amount entered prima del salvataggio"><figcaption><p><em>Immagine · inglese</em> — Controlla la nota prima di selezionare Save.</p></figcaption></figure>

## Gestire una nota esistente

Seleziona una nota nell'Annotation Mode per mostrarne la barra degli strumenti. Usa la **penna** per modificare il testo o la formattazione, trascina la nota selezionata per spostarla oppure usa il **cestino** per eliminarla. Puoi creare più annotazioni nello stesso documento. Le annotazioni sono visibili solo mentre l'Annotation Mode è attivo e compaiono sul PDF dopo il salvataggio. Il pulsante a fumetto non indica se un documento ha già delle note; attiva l'Annotation Mode per vederle.

<figure><img src="../../../../.gitbook/assets/annotation-mode-saved-en.png" alt="Nota di esempio salvata su una fattura sintetica, con i pulsanti di modifica, salvataggio ed eliminazione sotto la nota"><figcaption><p><em>Immagine · inglese</em> — Una nota salvata resta visibile sul documento nell'Annotation Mode.</p></figcaption></figure>

Le annotazioni sono disponibili anche durante l'[approvazione dei documenti](../../global-settings/document-types/more-settings/approval/README.md), dove puoi visualizzarle, aggiungerle e modificarle. Per l'output tramite Infor IDM, vedi [Esportazione in IDM](../../../../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md).

## Scaricare il PDF originale o annotato

Nel **Dashboard** apri il menu di azioni (tre puntini) del documento. Scegli **Download** per il PDF originale oppure **Download annotated PDF** per la versione con le note salvate. L'opzione con le annotazioni compare dopo il salvataggio di un'annotazione. Il menu offre anche **Validate** (apre la schermata di validazione), **Assign to** (scegli una persona), **Document flow** (mostra il [flusso del documento](../../../../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)), **Restart** (elabora di nuovo il documento), **Document Logs** (mostra l'attività) e **Delete** (rimuove il documento). Usa queste azioni solo se intendi modificare o controllare il documento. Tutte le voci, le loro condizioni e i loro effetti sono spiegati in [Azioni di riga](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md).

<figure><img src="../../../../.gitbook/assets/annotation-mode-download-menu-en.png" alt="Menu di azioni del dashboard con Download per il PDF originale e Download annotated PDF per le note salvate"><figcaption><p><em>Immagine · inglese</em> — Scegli dal menu di azioni del documento la versione di PDF che ti serve.</p></figcaption></figure>

# Operatore DocBits

L’Operatore DocBits permette di preparare istruzioni per attività nel browser. Il risultato dipende dall’istruzione, dall’applicazione, dai dati e dalle autorizzazioni disponibili. Il salvataggio di un prompt non dimostra che l’attività sia stata eseguita correttamente.

## Attivare e aprire

1. Apri **Settings → Document Processing → Module → Document Integration** (gruppo **Document Processing** della barra laterale).
2. Nella scheda **Document Type** attiva **DocBits Operator**. Serve un amministratore dell’organizzazione. Prima si apre una finestra di abbonamento; l’interruttore resta disattivato finché non confermi.
3. Apri **Operatore DocBits** dalla navigazione principale dell’applicazione.

L’immagine mostra le impostazioni esistenti, senza modificarle.

<figure><img src="../../.gitbook/assets/site-extra-modules-document-integration-it.png" alt="Contesto del modulo di integrazione documenti nella versione illustrata. I valori sono quelli esistenti; nessun modulo o interruttore è stato modificato."><figcaption><p>Contesto del modulo di integrazione documenti nella versione illustrata. I valori sono quelli esistenti; nessun modulo o interruttore è stato modificato.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/site-extra-docbits-operator-it.png" alt="Schermata iniziale italiana dell’Operatore DocBits con campo delle istruzioni vuoto. Nessuna istruzione è stata inviata o eseguita."><figcaption><p>Schermata iniziale italiana dell’Operatore DocBits con campo delle istruzioni vuoto. Nessuna istruzione è stata inviata o eseguita.</p></figcaption></figure>

## Preparare un’istruzione

Descrivi con precisione l’obiettivo e i passaggi richiesti. Identifica l’applicazione e i dati necessari. Variabili come `{invoice_number}` o `{url}` possono fungere da parametri quando la configurazione le supporta; sono esempi di nomi, non valori universali.

Inizia con un caso di test autorizzato e controlla i valori delle variabili prima dell’esecuzione. Non inserire password o dati riservati in un esempio condiviso.

## Salvare un prompt

L’azione di salvataggio apre **Salvataggio del prompt**. Compila **Nome del prompt** e controlla **Salva pubblicamente il prompt** prima di confermare con **Salva**. L’ambito di condivisione e le autorizzazioni devono corrispondere alla tua organizzazione; il modulo non garantisce la condivisione tra tutti gli account o ambienti.

<figure><img src="../../.gitbook/assets/site-extra-operator-prompt-dialog-it.png" alt="Modulo italiano Salvataggio del prompt con Nome del prompt, opzione di condivisione pubblica e comandi. Nessun valore è stato inserito e nessun prompt, variabile o consenso alla condivisione è stato salvato."><figcaption><p>Modulo italiano Salvataggio del prompt con Nome del prompt, opzione di condivisione pubblica e comandi. Nessun valore è stato inserito e nessun prompt, variabile o consenso alla condivisione è stato salvato.</p></figcaption></figure>

Nella versione illustrata, **Annullamento** chiude il modulo senza salvare; questa chiusura è stata verificata sul modulo vuoto. La casella di condivisione pubblica non è stata selezionata.

**Modifica delle variabili** apre la relativa configurazione quando l’azione è disponibile. Controlla i valori memorizzati e il loro ambito; la durata di validità non può essere dedotta da un modulo vuoto.

## Eseguire e controllare

Prima di avviare un’istruzione, controlla parametri ed effetti previsti. Segui l’esecuzione e verifica il risultato nell’applicazione di destinazione. Un’istruzione inviata, un passaggio iniziato e un’operazione completata rappresentano stati diversi.

I comandi di ripresa e arresto consentono di controllare un’esecuzione quando disponibili. Le icone seguenti sono riferimenti visivi e non mostrano un’attività eseguita durante questa documentazione.

<figure><img src="../../.gitbook/assets/image (3) (1).png" alt="Esempio delle icone per riprendere e interrompere."><figcaption><p>Esempio delle icone per riprendere e interrompere.</p></figcaption></figure>

Il comando di ingrandimento apre una vista dettagliata quando disponibile.

<figure><img src="../../.gitbook/assets/Detailed view .jpg" alt="Icona per espandere la vista dettagliata."><figcaption><p>Icona per espandere la vista dettagliata.</p></figcaption></figure>

Questa pagina illustra soltanto la schermata iniziale, il modulo di salvataggio vuoto e icone senza testo. Non è stata inviata alcuna istruzione, non è stato salvato alcun prompt e non è stata eseguita alcuna operazione esterna durante le riprese.

**Guide correlate** · [Guida alla Scrittura dei Prompts](prompt-writing-guide.md) · [Attivazione dei Prompts con un Workflow](triggering-prompts-with-a-workflow/README.md)

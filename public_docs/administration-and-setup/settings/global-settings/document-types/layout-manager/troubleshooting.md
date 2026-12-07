# Risoluzione dei problemi

## Risoluzione dei problemi più comuni&#x20;

### I campi non corrispondono ai documenti scansionati:

* Confronta il layout con il documento di esempio: apri il layout nel **Layout Builder** e usa **Documento** sopra l’area di lavoro per mostrare il documento scansionato accanto ai campi.
* Verifica che il campo che vedi nell’area di lavoro sia quello che intendi. Selezionalo e leggi il **Nome campo** grigio nel pannello **Proprietà**: due campi possono avere etichette simili e il nome tecnico è quello che viene acquisito.
* Verifica che il campo sia posizionato dove gli utenti se lo aspettano. **Struttura** mostra il layout come un albero nell’ordine in cui compare nel documento; seleziona una riga per selezionare lo stesso elemento nell’area di lavoro e trascina gruppi e campi nell’area di lavoro per riordinarli.
* Se un campo manca nella schermata, apri **Campi**, imposta il filtro su **Inutilizzato** e trascina il campo nel gruppo a cui appartiene.

### Un campo non può essere inserito o non è visibile nel documento:

* Seleziona il campo e controlla le sue **Proprietà**: **Solo lettura** mantiene il campo visibile ma non modificabile, **Nascosto** lo esclude dal layout. Entrambe le impostazioni valgono per singolo layout, quindi lo stesso campo può comportarsi in modo diverso nelle schermate di convalida, approvazione, rifiuto e revisione.
* **Larghezza dell’elemento** decide quanta parte della riga occupa un campo: 25, 33, 50, 66, 75 o 100 percento della larghezza.

### I dati non vengono estratti correttamente:

* Il Layout Builder decide solo quali campi vengono mostrati e in quale ordine. Estrazione, OCR e corrispondenza si configurano sul campo stesso: vai su **Impostazioni → Document Processing → Tipi di documento**, trova il tipo di documento e seleziona **Campi**.
* Controlla la qualità dell’acquisizione sul documento di esempio nell’anteprima **Documento** prima di modificare il layout: un campo acquisito in modo errato lì è un problema delle impostazioni del campo o del modello, non del layout.

### Convalida dei dati errata:

* Le regole di convalida non fanno parte del layout. Controllale nelle impostazioni **Regole di convalida** del tipo di documento e nelle impostazioni **Campi** del campo interessato.
* Nel layout, **Solo lettura**, **Nascosto** e un’**Etichetta** cambiano solo ciò che vede l’utente; non possono rendere un valore valido o non valido.

### Il layout non può essere salvato:

* Una finestra di dialogo elenca che cosa non va: il layout non ha un nome, un campo è usato due volte, un gruppo è vuoto oppure un campo non esiste più nelle impostazioni dei campi del tipo di documento. Seleziona una voce per passare all’elemento e correggerlo. Per i campi mancanti, **Remove missing fields (and save)** rimuove gli elementi interessati e salva; poi inserisci di nuovo il campo con il suo nuovo nome. Vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).
* **Salva** è disattivato finché non è cambiato nulla. Un layout **System default** non ha affatto il pulsante **Salva**: clonalo prima.

### Una modifica al layout non raggiunge i documenti:

* Seleziona **Salva** nell’intestazione del Layout Builder: un layout viene memorizzato solo quando lo salvi.
* Ogni schermata ha i propri layout e le proprie regole: le schede **Field Validation**, **Approval**, **Reject** e **Review** contengono layout separati, quindi una regola nella schermata di approvazione non modifica mai la schermata di convalida.
* Verifica che il documento riceva davvero questo layout. Apri **Selection rules** per la schermata e guarda la regola che corrisponde all’origine del documento: le regole vengono valutate in ordine di priorità e vince la prima che corrisponde. La riga **FALLBACK** è il layout usato quando nessuna regola corrisponde.
* Il layout **System default** può essere visualizzato ma non modificato. Seleziona **Clone** sulla sua scheda, modifica la copia e fai puntare una regola di selezione ad essa.

### I layout dei documenti sono confusi o poco efficienti:

* Raggruppa i campi correlati invece di elencare tutto in un unico blocco e metti in cima a ogni gruppo i campi di cui gli utenti hanno bisogno per primi.
* Tieni affiancati i campi che vanno insieme con **Larghezza dell’elemento** e usa **Indice delle schede** per impostare l’ordine in cui la tastiera si sposta tra i campi.
* Usa la vista **Tabella** dell’area di lavoro per le voci di riga: una lunga tabella di righe è più leggibile se le colonne importanti vengono per prime.

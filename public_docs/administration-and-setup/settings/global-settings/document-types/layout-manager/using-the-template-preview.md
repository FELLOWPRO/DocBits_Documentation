# Usare l’anteprima del modello

Il Layout Builder mostra il layout su un’area di lavoro e può visualizzare accanto il **documento di esempio** su cui è stato costruito il layout. Il documento di esempio è la pagina di prova del modello: ti permette di controllare dove si trovano campi e gruppi su una pagina reale prima di salvare qualsiasi cosa.

Gli esempi usano il tipo di documento **Invoice** e uno dei suoi layout **Field Validation**. Per arrivare al builder vedi [Navigare nel Layout Builder](navigating-the-layout-manager.md); in breve:

1. Vai su **Impostazioni → Document Processing → Tipi di documento**.
2. Trova **Invoice** e seleziona **Layout** sulla sua scheda. Si apre **Layouts & Selection Rules**.
3. Seleziona **Edit** sul layout che vuoi controllare. Per guardare un layout **System**, clonalo prima: i layout di sistema si aprono in sola lettura.

Il builder ha tre aree: il pannello a sinistra con le schede **Struttura**, **Campi** ed **Elementi**, l’area di lavoro al centro e il pannello **Proprietà** a destra. L’intestazione mostra il nome del layout insieme ai selettori **Tipo di documento** e **Tipo di layout**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-builder-20270101-it.png" alt="La struttura si trova a sinistra dell’area di lavoro e le proprietà a destra." width="750"><figcaption><p>La struttura si trova a sinistra dell’area di lavoro e le proprietà a destra.</p></figcaption></figure>

## L’area di lavoro: Layout principale e Tabella

Due schede si trovano sopra l’area di lavoro:

- **Layout principale**: i campi e i gruppi del layout. Trascina qui i campi tra i gruppi o riordinali.
- **Tabella**: l’area tabella del layout, con **AI Tabella estratta**, **Tabella estratta** e **Tabelle PO**. L’interruttore accanto al nome della scheda attiva o disattiva quest’area.

Selezionando un campo nell’area di lavoro, le sue impostazioni si aprono nel pannello **Proprietà** a destra.

## Mostrare il documento di esempio

Seleziona **Documento** nella barra delle schede dell’area di lavoro. Il documento di esempio si apre in un pannello **Documento** che scorre sopra la colonna Proprietà:

- Il pannello mostra le pagine del documento di esempio, con le aree del layout disegnate sopra.
- Le **miniature delle pagine** accanto alla pagina: una piccola immagine per ogni pagina del documento di esempio. Seleziona una miniatura per portare l’anteprima e le aree disegnate su quella pagina.
- **Ingrandimento** e riduzione nell’intestazione del pannello ingrandiscono o riducono la pagina.
- **Chiudere** (la × nell’intestazione del pannello) nasconde il pannello e mostra di nuovo la colonna Proprietà.

Il documento di esempio resta disponibile mentre modifichi: disponi il layout nell’area di lavoro e controlla il risultato rispetto alla pagina reale nel pannello.

### Sostituire il documento di esempio

Seleziona **Caricare** (il pulsante con la freccia verso l’alto) nell’intestazione del pannello. Il pannello passa a un’area di caricamento: trascina un PDF su **Trascina e rilascia i file qui**, oppure seleziona **Caricare** per scegliere un file. DocBits legge le immagini delle pagine dal file caricato, quindi l’anteprima mostra sempre un documento reale.

Tieni come esempio un documento tipico del tipo che stai configurando, così ciò che vedi corrisponde all’aspetto dei documenti di produzione. Il pulsante di caricamento non è disponibile sui layout **System** in sola lettura.

<figure><img src="../../../../../.gitbook/assets/layout-builder-upload-20270101-it.png" alt="Trascina un file di esempio nel pannello del documento o usa il pulsante di caricamento." width="712"><figcaption><p>Trascina un file di esempio nel pannello del documento o usa il pulsante di caricamento.</p></figcaption></figure>

## Aggiungere elementi e regolare i campi

- La scheda **Elementi** elenca i **Gruppi** del layout e la tavolozza **Elementi di forma**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes e altri. Trascina un elemento nell’area di lavoro per aggiungerlo.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-20270101-it.png" alt="La scheda degli elementi mostra i gruppi e, sotto di essi, gli elementi del modulo disponibili." width="300"><figcaption><p>La scheda degli elementi mostra i gruppi e, sotto di essi, gli elementi del modulo disponibili.</p></figcaption></figure>

- Il pannello **Proprietà** a destra mostra le impostazioni del campo selezionato in quattro sezioni: **Visualizzazione**, **Comportamento**, **Valori ed elenchi** e **Automazione**. Il nome tecnico del campo compare sopra queste sezioni. Le opzioni disponibili sono descritte in [Configurare le proprietà di un campo](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-20270101-it.png" alt="Il numero di fattura è selezionato. A destra compare il nome tecnico del campo, invoice_id." width="750"><figcaption><p>Il numero di fattura è selezionato. A destra compare il nome tecnico del campo, invoice_id.</p></figcaption></figure>

## Salvare le modifiche

L’area di lavoro e il documento di esempio mostrano lo stato corrente del layout: da soli non memorizzano nulla. Seleziona **Salva** nella barra superiore quando la disposizione ti sembra giusta; fino ad allora le modifiche esistono solo nel builder. Che cosa fa il salvataggio e come un layout raggiunge i documenti che lo usano è descritto in [Salvare e applicare le modifiche](save-and-apply-changes.md).

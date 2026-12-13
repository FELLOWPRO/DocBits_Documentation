# Modulo

I moduli sono funzioni opzionali che attivi o disattivi per la tua organizzazione. Attivare un modulo rende disponibile la sua funzione agli utenti; alcuni moduli richiedono anche ulteriore configurazione o un abbonamento aggiuntivo, come indicato di seguito.

Aprili in **Impostazioni → Modulo** (gruppo **Elaborazione documenti** della barra laterale). I moduli sono distribuiti su tre pagine: **Ordini e finanziamenti**, **Dashboard e analisi** e **Integrazione dei documenti**. Solo gli amministratori possono aprire queste pagine. Quando un modulo ha una propria guida, è collegata nelle tabelle.

{% hint style="info" %}
**Le modifiche vengono salvate subito.** Ogni interruttore e ogni elenco di queste pagine viene salvato nel momento in cui lo modifichi e compare una breve conferma. Non esiste un pulsante **Salva** a livello di pagina; le eccezioni sono indicate nelle tabelle. Le impostazioni valgono per l'intera organizzazione, non per un singolo tipo di documento. Usa **Search Settings** per trovare un'impostazione: le schede senza corrispondenza vengono attenuate.
{% endhint %}

Gli interruttori che avviano una funzione a pagamento (**Costruttore di flussi di lavoro**, **Scansione dei documenti**, **Operatore DocBits**, **AI Workforce**, **Portale fornitori** e **Flusso di connessione BOD**) mostrano prima una finestra di conferma o di scelta del piano. L'interruttore resta disattivato finché non confermi. Controlla il piano e le condizioni contrattuali nella finestra.

## Order & Finance

Questa pagina controlla tutto ciò che riguarda ordini d'acquisto, contabilità e ordini dei clienti. Ha quattro schede. **Ordine di acquisto** è aperta all'ingresso; le altre sono chiuse finché non le apri con un clic:

| Scheda | A cosa serve |
|------|----------------|
| **Ordine di acquisto** (*Corrispondenza e convalida degli ordini di acquisto*) | Esportazione automatica dopo il PO Matching, dashboard degli ordini d'acquisto e delle spedizioni, pannello delle spedizioni nel PO Matching |
| **Contabilità auto** | Assegnazione automatica dei conti per le fatture |
| **Integrazione fiscale Vertex** | Solo un avviso: Vertex si configura in **Impostazioni → Integrazioni di terze parti** |
| **Acquisizione ordini** | Ordini dei clienti per e-mail o testo incollato. Visibile solo se la tua organizzazione dispone di AI Workforce (DocNet). Vedi [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |


<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-it.png" alt="La pagina Ordini e finanziamenti di Impostazioni → Modulo: la scheda Ordine di acquisto è aperta, le schede Contabilità auto, Integrazione fiscale Vertex e Acquisizione ordini sono chiuse."><figcaption><p>La pagina Ordini e finanziamenti: la scheda Ordine di acquisto è aperta, le altre tre schede sono chiuse.</p></figcaption></figure>
### Purchase Order

Usa questa scheda per decidere fino a che punto il PO Matching può agire da solo e quali dashboard degli ordini d'acquisto vedono i tuoi utenti. Tutti gli interruttori sono disattivati finché non li attivi.

| Impostazione | Predefinito | Cosa fa | Chi dovrebbe modificarla |
|---------|---------|--------------|----------------------|
| **Esportazione automatica se l'ordine di acquisto corrisponde al 100%.** | Off | Permette a DocBits di esportare da solo una fattura subito dopo **Auto Match** nella schermata di PO Matching. Quando un utente apre la schermata di abbinamento (dal pulsante **PO** nella schermata di validazione o dal dashboard), DocBits abbina la fattura all'ordine d'acquisto e, se l'abbinamento è completo e non c'è nulla in sospeso, la esporta senza un altro clic. Non cambia il modo in cui i documenti vengono esportati durante l'importazione o nei workflow DocFlow. Le fatture vengono quindi esportate senza che una persona controlli l'abbinamento: attivala solo se le tue regole di abbinamento sono affidabili. Vedi [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Un amministratore finanziario che si fida delle regole di PO Matching |
| **Cruscotto PO** | Off | Aggiunge il dashboard **Purchase Order** al menu a sinistra. Non modifica alcun dato. | Amministratori |
| **Limite di data di ordine di acquisto** | Vuoto | Compare accanto all'interruttore **Cruscotto PO** finché questo è attivo. I fornitori che aprono i propri ordini d'acquisto nel portale fornitori vedono solo gli ordini creati dopo questa data. Fai clic sul calendario, scegli la data e fai clic su **Salva**; con **Chiudere** esci senza salvare. Vuoto significa che vengono mostrati tutti gli ordini d'acquisto. Non filtra il tuo dashboard. | Amministratori che lavorano con il portale fornitori |
| **PO Ordine di spedizione** | Off | Mostra il pannello **PO Shipment Order** (quantità spedita, fatturata e aperta per posizione) nella schermata di PO Matching. Richiede i dati di consegna del tuo ERP e non ha effetto sull'esportazione. Vedi [PO Shipment Order](po-shipment-order-setting.md). | Amministratori il cui ERP fornisce i dati di entrata merci |
| **Cruscotto dell'ordine di spedizione** | Off | Aggiunge il dashboard **Shipment Order** al menu a sinistra. Funziona indipendentemente da **PO Ordine di spedizione**. | Amministratori |

Oltre a **Esportazione automatica se l'ordine di acquisto corrisponde al 100%.**, ogni tipo di documento ha il proprio permesso **Auto Match and Export permission** (tipo di documento **More settings → Purchase Order**). Controlla entrambi quando l'esportazione automatica non si comporta come previsto.

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-it.png" alt="La scheda Ordine di acquisto con il popup del calendario del campo Limite di data di ordine di acquisto aperto; il popup ha i pulsanti Salva e Chiudere."><figcaption><p>Il clic sul calendario di <strong>Limite di data di ordine di acquisto</strong> apre un selettore di date; <strong>Salva</strong> memorizza la data, <strong>Chiudere</strong> esce senza salvare.</p></figcaption></figure>

### Auto accounting

Auto accounting propone assegnazioni di conti e dimensioni per le fatture. Attivalo solo quando i dati anagrafici per il tuo ERP sono disponibili. L'icona info accanto all'interruttore ricorda che funziona solo per le **fatture**.

| Impostazione | Predefinito | Cosa fa |
|---------|---------|--------------|
| **Contabilità auto** | Off | Rende disponibile l'azione **Auto Accounting** sulle fatture. |
| **Tipo** | LN | Il tuo modello contabile, **LN** o **M3**. Determina quali campi compaiono sotto. Se il tipo non è mai stato salvato, viene mostrato **LN**: controlla quindi il tipo prima di attivare Contabilità auto; un tipo errato compromette l'assegnazione dei conti. |
| **Conti** | Vuoto | L'elenco di dati anagrafici che contiene i tuoi conti, ad esempio *chartofaccounts*. Compare quando Auto accounting è attivo. |
| **Intervallo di dimensioni a discesa** | Vuoto | L'elenco di dati anagrafici con gli intervalli di dimensioni. Mostrato per entrambi i tipi; si può svuotare con la x. |
| **Dimension List Name** (solo LN) | Vuoto | L'elenco di dati anagrafici con le dimensioni. |
| **Menu a tendina generale** (solo M3) | Vuoto | L'elenco di dati anagrafici con le dimensioni generali. Si può svuotare. |
| **Elenco conti PO Nome** (solo M3) | Vuoto | L'elenco di dati anagrafici con i conti usati per le registrazioni basate sugli ordini d'acquisto. |
| **Tracce contabili chiare durante la modifica dei dati fiscali** | Off | On: se una fattura ha già righe contabili e un utente modifica **Net Amount**, **Tax Code** o **Tax Country** di una riga fiscale, DocBits chiede conferma e poi rimuove le righe contabili, in modo che non vengano esportate righe obsolete. **Cancel** mantiene il valore originale. Off: tali modifiche lasciano le righe invariate. La modifica di **Invoice Sub Type** cancella sempre le righe. Alla conferma gli utenti perdono il lavoro contabile manuale. |

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-it.png" alt="La scheda Contabilità auto aperta con l'interruttore attivo, Tipo M3, gli elenchi Conti, Intervallo di dimensioni a discesa, Menu a tendina generale ed Elenco conti PO Nome e l'interruttore Tracce contabili chiare durante la modifica dei dati fiscali."><figcaption><p>La scheda Contabilità auto con il tipo <strong>M3</strong>: gli elenchi di dati anagrafici e l'interruttore per cancellare le righe contabili.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-it.png" alt="Il suggerimento dell'interruttore Tracce contabili chiare durante la modifica dei dati fiscali, che spiega cosa succede quando è attivo e quando è disattivato."><figcaption><p>L'icona info accanto a <strong>Tracce contabili chiare durante la modifica dei dati fiscali</strong> spiega entrambi gli stati.</p></figcaption></figure>

Gli elenchi selezionabili provengono dai dati anagrafici che importi in **Impostazioni → Ricerca di dati anagrafici**. Vedi le guide per [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) e [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md) e la [guida di test](../../../setup/testing/auto-accounting/README.md).

### Vertex Tax Integration

La scheda **Integrazione fiscale Vertex** di questa pagina non contiene più campi. Mostra l'avviso *Vertex Tax è ora configurato nella sezione Integrazioni di terze parti.* e il pulsante **Tassa sui vertici aperti**, che porta a **Impostazioni → Integrazioni di terze parti → Imposta Vertex** (gruppo **Sistema e amministrazione** della barra laterale). Dati di connessione, tolleranza e trigger sono descritti in [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-it.png" alt="La scheda Integrazione fiscale Vertex aperta con l'avviso che Vertex Tax è ora configurato nella sezione Integrazioni di terze parti e il pulsante Tassa sui vertici aperti."><figcaption><p>La scheda Integrazione fiscale Vertex rimanda soltanto a Integrazioni di terze parti.</p></figcaption></figure>

### Order Intake

La scheda **Acquisizione ordini** controlla l'agente che trasforma gli ordini dei clienti in ordini di vendita verificati: attivazione, quali discrepanze l'agente può chiedere al cliente, cosa può inviare o esportare da solo, dati d'ordine obbligatori, soglie di abbinamento, controllo dei prezzi ed esportazione verso l'ERP. Ogni voce è spiegata in [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#how-to-activate).

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-it.png" alt="La scheda Acquisizione ordini aperta con l'interruttore Attiva la dashboard di acquisizione ordini, gli interruttori di Automazione, i Requisiti dell'ordine, le Soglie di abbinamento con Salva e Annulla e la sezione Esportazione ERP."><figcaption><p>La scheda Acquisizione ordini dall'interruttore di attivazione fino all'esportazione ERP.</p></figcaption></figure>

## Dashboards

La pagina **Dashboard e analisi** ha quattro schede in quest'ordine: **Cruscotti**, **Cruscotto AI**, **Analisi** e **Accesso al database**. Solo **Cruscotti** è aperta all'ingresso; fai clic sull'intestazione di una scheda per aprire le altre (le schede si richiudono alla successiva apertura della pagina). Usa **Search Settings** per trovare un'impostazione; le schede senza corrispondenza vengono attenuate. Ogni interruttore di questa pagina viene salvato appena lo attivi; non c'è un pulsante Save. Le sezioni seguenti seguono le schede. Un'impostazione viene modificata da un amministratore e vale per l'intera organizzazione.

La scheda **Cruscotti** attiva i dashboard e le funzioni di ricerca che gli utenti vedono nell'applicazione.

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-it.png" alt="La scheda Cruscotti aperta con gli interruttori Cruscotto spedizioni anticipate, Cruscotto fatture con il campo Limite di data della fattura, Scheda informativa PDF, Documento di fatturazione, Ricerca testo completo, Dashboard di analisi, Registro delle modifiche e Intelligenza senza contatto e, sotto, i quattro campi del report Touchless."><figcaption><p>La scheda Cruscotti. <strong>Dashboard di analisi</strong> e <strong>Registro delle modifiche</strong> sono in grigio con un'icona info arancione finché l'AI Document Warehouse è disattivato.</p></figcaption></figure>

| Impostazione | Predefinito | Cosa fa | Da sapere |
|---------|---------|--------------|--------------|
| **Cruscotto spedizioni anticipate** | Off | Mostra il dashboard Advance Shipment (ASN) e la sua voce di menu. | Attivalo quando ricevi avvisi di spedizione anticipata e vuoi monitorarli. La stessa impostazione compare anche nelle impostazioni Spedizioni e fornitori: modificandola in un punto cambia in entrambi. |
| **Cruscotto fatture** | Off | Mette a disposizione di fornitori e utenti il dashboard delle fatture. Finché è attivo, compaiono tre voci in più: **Limite di data della fattura**, **Scheda informativa PDF** e **Documento di fatturazione**. | Disattivandolo nascondi il dashboard e le tre voci. Attivalo solo se i dati delle fatture devono essere visibili alle persone che usano il dashboard. |
| **Limite di data della fattura** | Vuoto (mostrato come «-») | Limita il dashboard alle fatture create dopo la data scelta. | Fai clic sull'icona del calendario, scegli una data e fai clic su **Salva** nel popup. **Chiudere** lascia invariato il valore memorizzato. La data è mostrata nel tuo formato di data. L'icona (i) accanto al campo dice: «If date is set, suppliers will be shown invoices created after this date.» Una data troppo recente nasconde fatture ai tuoi fornitori. |
| **Scheda informativa PDF** | Off | Mostra ogni fattura come PDF di scheda riepilogativa generato, come anteprima della fattura. | Solo uno tra **Scheda informativa PDF** e **Documento di fatturazione** può essere attivo. Attivandone uno si disattiva l'altro e si reimposta l'anteprima memorizzata della fattura. |
| **Documento di fatturazione** | Off | Mostra il documento originale della fattura come anteprima della fattura. | Vedi **Scheda informativa PDF**. Sceglilo se i fornitori devono vedere il documento così come è arrivato. |
| **Ricerca testo completo** | Off | Attiva la ricerca nel contenuto dei tuoi documenti. | L'attivazione apre una finestra di abbonamento; l'indice di ricerca viene creato dopo la conferma. La disattivazione viene salvata subito, **elimina l'indice di ricerca** e disattiva anche le opzioni di ricerca vettoriale delle impostazioni Fulltext Search. Una nuova attivazione non riattiva le opzioni vettoriali e l'indice deve essere ricostruito. Pianifica la disattivazione con i tuoi amministratori. Vedi [Fulltext Search](fulltext-search.md). |
| **Dashboard di analisi** | Off | Attiva l'area di analisi e il report Touchless Intelligence. | Richiede l'**AI Document Warehouse** della scheda **Cruscotto AI**. Finché questo è disattivato, l'interruttore è disabilitato e l'icona informativa arancione dice «Requires AI Document Warehouse subscription». Gli utenti possono aprire le analisi solo se sono amministratori o se al loro ruolo è stato concesso il permesso Analytics Dashboard. |
| **Registro delle modifiche** | Off | Attiva il Change Log, la cronologia delle modifiche ai tuoi oggetti. | Richiede anch'esso l'**AI Document Warehouse** ed è disabilitato allo stesso modo. Se il warehouse viene disattivato in seguito, **Dashboard di analisi** e **Registro delle modifiche** mantengono l'ultimo valore ma non possono essere modificati finché il warehouse non viene riattivato. |
| **Intelligenza senza contatto** | Off | Mostra le pagine Touchless Intelligence nell'applicazione. | Funziona insieme a **Dashboard di analisi**: il report si apre solo se **Dashboard di analisi** è attivo e l'utente ha accesso. A differenza dei due interruttori precedenti, questo interruttore non è disabilitato quando il warehouse è disattivato. |

### Impostazioni del report Touchless

Il report Touchless mostra quanti documenti sono passati senza un intervento di elaborazione e quanto costa un intervento. Servono due gruppi di valori: l'obiettivo rispetto al quale misura e la vista dei costi. Entrambi sono impostazioni dell'organizzazione.

I quattro campi sotto l'interruttore **Intelligenza senza contatto** sono visibili finché **Dashboard di analisi** è attivo. Sotto gli interruttori, un avviso ricorda che un campo vuoto usa il valore predefinito (70 %, 6 min, 40 all'ora, EUR). DocBits salva un campo non appena lo lasci e non salva un valore che non può usare: un messaggio rosso sotto il campo indica che il valore non è stato salvato. Sono accettati sia la virgola sia il punto decimale.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="L'interruttore Touchless Intelligence della scheda Dashboards con il suggerimento «Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)» e i campi Touchless target (pure rate) con il segno di percentuale, Minutes per AP intervention con il suffisso min, Cost per AP hour e Currency (ISO code)."><figcaption><p><em>Immagine · inglese</em> — I campi del report Touchless compaiono sotto l'interruttore Touchless Intelligence.</p></figcaption></figure>
<!-- English source image: module-touchless-report-settings-en-20261109.png -->

| Impostazione | Predefinito | Valori ammessi | Cosa controlla |
|---------|---------|----------------|------------------|
| **Bersaglio senza contatto (velocità pura)** | 70 % | Più di 0 e fino a 100 | La quota di documenti che dovrebbe passare senza un intervento di elaborazione. Il report la usa come linea dell'obiettivo nel grafico del tasso. Imposta l'obiettivo di automazione concordato nella tua organizzazione. |
| **Minuti per intervento AP** | 6 min | Più di 0 e fino a 480 | Il tempo di cui un collaboratore AP ha bisogno per correggere e rilasciare un documento. Usato per la vista dei costi; usa la tua media misurata. |
| **Costo per ora di AP** | 40 | Da 0 a 10.000 | Il costo di un'ora di lavoro AP, nella valuta indicata sotto. Il valore 0 è ammesso. |
| **Valuta (codice ISO)** | EUR | Un codice ISO 4217 di tre lettere, ad esempio `EUR`, `CHF` o `USD` | La valuta della vista dei costi. DocBits memorizza il codice in maiuscolo e rifiuta un valore che non è un codice di valuta. |

La modifica di questi valori cambia la linea dell'obiettivo e le cifre dei costi del report, non l'elaborazione dei documenti. L'API ricontrolla i valori memorizzati e usa il valore predefinito per un valore che non può elaborare. Il report e il suo calcolo sono descritti nella [guida a Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## AI Dashboard

La scheda **Cruscotto AI** contiene il warehouse analitico. È chiusa all'ingresso.

| Impostazione | Predefinito | Cosa fa | Da sapere |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Off | Copia i dati dei tuoi documenti in un warehouse Clickhouse per le analisi. | Richiede un abbonamento Clickhouse: una finestra chiede la conferma prima che l'interruttore si attivi; finché non confermi, resta disattivato. Sblocca **Dashboard di analisi** e **Registro delle modifiche** della scheda Cruscotti e le due impostazioni seguenti. Disattivandolo si disattiva anche il Reporting Engine e se ne cancellano le credenziali. |
| **Reporting Engine** (visibile solo con il warehouse attivo; le schermate meno recenti lo chiamano **Clickhouse Direct Access**) | Off | Crea credenziali di lettura con cui gli strumenti di BI possono leggere direttamente il warehouse. | Mostra **Username**, **Password**, **Database**, **Host**, **Port** e l'elenco **Available tables for report**; fai clic sull'icona di copia accanto a un valore per copiarlo. La password è mostrata in chiaro: non condividere schermate di questa scheda e consegna i dati solo a persone autorizzate a leggere i dati analitici della tua organizzazione. Disattivandolo si cancellano le credenziali. |
| **Supplier Statistics** (visibile solo con il warehouse attivo) | Off | Attiva le statistiche sui fornitori. | DocBits attiva anche il raggruppamento degli ordini d'acquisto usato dalle statistiche. Vedi la guida utente [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Database Access

La scheda **Accesso al database** è chiusa all'ingresso.


<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-it.png" alt="La scheda Accesso al database aperta con l'interruttore Accesso al DB attivo, le credenziali di sola lettura Nome utente, Password, Banca dati, Host e Porta con le icone di copia e l'elenco Tabelle disponibili per il report. I valori mostrati sono segnaposto."><figcaption><p>La scheda Accesso al database con <strong>Accesso al DB</strong> attivo. I valori delle credenziali in questa schermata sono segnaposto.</p></figcaption></figure>
| Impostazione | Predefinito | Cosa fa | Da sapere |
|---------|---------|--------------|--------------|
| **Accesso al DB** | Off | Mette a disposizione della tua organizzazione un utente di database in sola lettura per strumenti SQL e BI. | L'attivazione apre una finestra di abbonamento. Dopo la conferma compaiono **Nome utente**, **Password**, **Banca dati**, **Host**, **Porta** e l'elenco **Tabelle disponibili per il report**, ciascuno con un'icona di copia. Disattivandolo si rimuovono le credenziali. Vedi [Accesso diretto al database](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (scheda Cruscotto AI) e **Accesso al DB** sono due accessi diversi: il primo legge il warehouse analitico, il secondo legge il database dell'applicazione. Tratta le credenziali di entrambi come dati sensibili.

## Shipping & Supplier

Questa scheda si trova nella pagina **Integrazione dei documenti**. È chiusa per impostazione predefinita; aprila per vedere l'interruttore.

| Impostazione | Descrizione |
|---------|-------------|
| **Portale fornitori** | Attiva il portale fornitori per la collaborazione con i fornitori. **Effetto:** l'interruttore rende il portale disponibile solo alla tua organizzazione; non invita né registra alcun fornitore. **Dipendenze:** l'attivazione apre una finestra di abbonamento e l'impostazione viene salvata solo dopo la conferma; la disattivazione viene salvata direttamente. **Predefinito:** off. Vedi la [guida al Supplier Portal](../../../setup/supplier-portal/README.md) per la configurazione del portale e gli inviti. |

## Document Type

Questa scheda si trova nella pagina **Integrazione dei documenti** ed è aperta per impostazione predefinita. Le impostazioni compaiono nell'ordine della tabella. Salvo diversa indicazione nella riga, un interruttore è **off** finché un amministratore non lo attiva e viene salvato subito.


<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-it.png" alt="La parte alta della scheda Tipo di documento nella pagina Integrazione dei documenti con gli interruttori Costruttore di flussi di lavoro, Modalità di annotazione, Mostra il rapporto, Email in entrata, Modelli ed etichette, Documento di script, Scansione dei documenti, Estrazione di codici a barre/codici QR con il campo Selezionare e Dati anagrafici personalizzati."><figcaption><p>Le prime righe della scheda Tipo di documento, da <strong>Costruttore di flussi di lavoro</strong> a <strong>Dati anagrafici personalizzati</strong>.</p></figcaption></figure>
| Impostazione | Cosa fa e quando modificarla | Dipendenze, effetto e rischio |
|---------|------------------------------------|-------------------------------|
| **Costruttore di flussi di lavoro** | L'interruttore principale di DocFlow, il motore di workflow per instradamento, passaggi di approvazione, condizioni e azioni successive. Attivalo quando i documenti devono seguire passaggi definiti. Una finestra chiede il piano (DocFlow Standard, facoltativamente DocFlow Advanced). | L'attivazione avvia un abbonamento; l'impostazione viene attivata solo dopo la conferma. **La disattivazione annulla l'abbonamento e ferma tutti i workflow dell'organizzazione.** Concordala prima con i responsabili dei workflow e con il contratto. Vedi [Workflow Builder](workflow-builder.md). |
| **Modalità di annotazione** | Gli utenti possono inserire note su un documento in validazione e approvazione. Le annotazioni vengono incluse quando il documento è esportato in Infor IDM. Attivalo se i revisori devono commentare direttamente il documento. | Nessuna dipendenza. Rischio basso. Vedi [Annotation Mode](annotation-mode.md). |
| **Mostra il rapporto** | Aggiunge **Report** al menu principale, in modo che gli utenti possano aprire la pagina dei report. Disattivalo per rimuovere la voce dal menu. | Nessuna dipendenza. Rischio basso. Vedi [Show Report](show-report.md). |
| **Email in entrata** | Mostra la sezione **Inbound Emails** in **Impostazioni → Elaborazione documenti → Importazione** con l'indirizzo di importazione, l'elenco dei mittenti consentiti e la risposta in caso di errore. Attivalo prima di inoltrare documenti all'indirizzo di importazione. | L'interruttore mostra soltanto la sezione; l'indirizzo di importazione e i mittenti consentiti si configurano lì. Rischio medio: apre una casella di posta attraverso cui i documenti entrano nella tua organizzazione, quindi mantieni aggiornato l'elenco dei mittenti consentiti. Vedi [Inbound Emails](inbound-emails.md). |
| **Modelli ed etichette** | Mostra la scheda **AI Models** in **Settings → Document Processing → Classify & Extract**, dove si gestiscono i modelli personalizzati. Attivalo solo se la tua organizzazione addestra o gestisce modelli propri. | Nessuna dipendenza. Disattivandolo la scheda viene nascosta. Vedi [Models & Labels](models-and-labels.md). |
| **Documento di script** | Consente script di documento personalizzati. Quando è attivo, l'elenco dei tipi di documento offre un link **Scripts** per ogni tipo di documento e le schermate di validazione e approvazione mostrano un pulsante di log degli script con il numero di errori. Attivalo solo se la tua organizzazione usa script di documento. | Solo per amministratori che conoscono l'effetto di uno script. Disattivandolo si rimuovono questi punti di accesso. |
| **Scansione dei documenti** | Aggiunge il pulsante **Scan Document** al dashboard, in modo che gli utenti possano creare documenti con uno scanner locale. | L'attivazione apre una finestra di abbonamento; l'impostazione viene salvata dopo la conferma. Il software dello scanner deve essere installato sul PC dell'utente. Vedi [Doc Scan](doc-scan.md). |
| **Estrazione di codici a barre/codici QR** | Legge codici a barre e QR code durante l'elaborazione di un documento. Dopo l'attivazione compare il campo **Selezionare**; scegli i tipi di codice che DocBits deve leggere (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 e SQ-CODE). | Scegli solo i tipi di codice che i tuoi documenti contengono davvero. I valori estratti sono la base di [Barcode Assignment](barcode-assignment.md). Vedi [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Dati anagrafici personalizzati** | Permette di collegare una propria API come fonte di dati anagrafici: sblocca la finestra dei dati anagrafici personalizzati in Lookup Master Data (**ERP API Data**). Attivalo quando i tuoi dati anagrafici non sono forniti da una delle connessioni standard. | Richiede un endpoint API del tuo sistema. Vedi [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Attività e notifiche** | Attiva la gestione delle attività: gli utenti si assegnano documenti a vicenda e ricevono notifiche. Finché l'interruttore è attivo compaiono sotto altre quattro righe: **Conteggio attività nel cruscotto**, **Consenti il filtro "Tutti" per gli utenti non amministratori**, **Eliminazione attività da parte di non amministratori** e **Completamento attività da parte di non amministratori**. | Disattivandolo si disattiva anche **Conteggio attività nel cruscotto**. Le opzioni di eliminazione e completamento decidono cosa possono fare con le attività gli utenti che non sono amministratori; gli amministratori non sono mai limitati. **Completamento attività da parte di non amministratori** influisce anche sul flusso di approvazione: con una restrizione, le attività aperte vengono rifiutate automaticamente quando un documento in approvazione viene rimandato in validazione. Tutte le opzioni e i valori predefiniti sono spiegati in [Tasks & Notifications](tasks-and-notifications.md). |
| **Operatore DocBits** | Attiva DocBits Operator, l'automazione del browser che esegue attività a partire da istruzioni. Compare poi nella navigazione principale. | L'attivazione apre una finestra di abbonamento; l'impostazione viene salvata dopo la conferma. Vedi [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **AI Workforce** | Attiva l'app AI Workforce (il nome precedente era DocNet): un team di IA che gestisce i casi che le tue regole non coprono. | L'attivazione apre una finestra di abbonamento; l'impostazione viene salvata dopo la conferma. Finché è disattivato, le pagine di AI Workforce non possono essere aperte. Vedi [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Attiva Company Brain: chat con i propri documenti, con basi di conoscenza, agenti e automazioni. Dopo l'attivazione, Company Brain compare nel menu a sinistra e sotto l'interruttore compare il blocco **Funzioni**. | Viene salvato direttamente, senza finestra. Solo gli amministratori vedono il blocco **Funzioni**. Company Brain elabora i tuoi documenti con l'IA: coinvolgi il responsabile della protezione dei dati prima di attivarlo. Vedi [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) e le funzioni riportate sotto. |
| **Aggiornatore ACL IDM** | Associa lo stato ACL dei documenti esportati in Infor IDM. Dopo l'attivazione puoi caricare un **File di mappatura ION** e gestire la tabella con le colonne Infor-Doctype, Old-ACL, New-ACL e Azioni. **Add** apre la finestra **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Solo per l'esportazione verso Infor IDM. Rischio alto: un'associazione errata assegna ai documenti esportati diritti di accesso sbagliati, quindi fai verificare l'associazione all'amministratore Infor. Vedi [IDM ACL Updater](idm-acl-updater.md). |
| **Assegnazione del codice a barre** | Aggiunge un pulsante per i codici a barre alla barra degli strumenti di validazione, in modo che i validatori possano assegnare il valore di un codice a barre a un campo. | Funziona al meglio insieme a **Estrazione di codici a barre/codici QR**. Rischio basso. Vedi [Barcode Assignment](barcode-assignment.md). |
| **Impostare il segno negativo per le note di credito** | Per le fatture il cui tipo di fattura è **credit note**, gli importi vengono resi negativi; se il tipo torna a **invoice**, tornano positivi. Disattivalo solo se il tuo sistema a valle gestisce il segno da sé. | Dipende da un tipo di fattura corretto. Rischio medio: modifica gli importi contabilizzati. Se l'impostazione non è mai stata salvata, l'elaborazione la considera attiva anche se l'interruttore può essere mostrato come disattivato. Vedi [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Salta l'estrazione XML ibrida da PDF** | Elabora i PDF ZUGFeRD/Factur-X tramite OCR e ignora la fattura XML incorporata. Il PDF originale con il suo XML resta memorizzato. È pensato per organizzazioni senza obbligo di fatturazione elettronica, ad esempio quelle statunitensi. | Lascialo **off** nell'UE e in Germania, dove la fattura elettronica strutturata è la fattura giuridicamente rilevante. Vedi [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |


<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-it.png" alt="La scheda Tipo di documento con Attività e notifiche attivo e le sue quattro righe Conteggio attività nel cruscotto, Consenti il filtro Tutti per gli utenti non amministratori, Eliminazione attività da parte di non amministratori e Completamento attività da parte di non amministratori, seguite da Operatore DocBits, AI Workforce e Company Brain."><figcaption><p><strong>Attività e notifiche</strong> con le sue quattro righe, poi <strong>Operatore DocBits</strong>, <strong>AI Workforce</strong> e <strong>Company Brain</strong>.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-it.png" alt="La parte bassa della scheda Tipo di documento con Aggiornatore ACL IDM (campo File di mappatura ION e tabella Infor-Doctype, Old-ACL, New-ACL, Azioni), Assegnazione del codice a barre, Impostare il segno negativo per le note di credito e Salta l'estrazione XML ibrida da PDF."><figcaption><p><strong>Aggiornatore ACL IDM</strong>, <strong>Assegnazione del codice a barre</strong>, <strong>Impostare il segno negativo per le note di credito</strong> e <strong>Salta l'estrazione XML ibrida da PDF</strong>.</p></figcaption></figure>
### Funzioni di Company Brain

Sotto **Company Brain**, il blocco **Funzioni** (visibile agli amministratori finché Company Brain è attivo) permette di scegliere quali funzioni di Company Brain usa la tua organizzazione. Una modifica ha effetto dopo la riapertura di Company Brain; un messaggio sotto l'elenco lo ricorda. Una riga con il testo **Non disponibile in questa versione.** non può essere attivata. Una riga con il testo **Switch on "..." first.** richiede prima un'altra funzione (**Competenze** richiede **sandbox di codice**). Se l'elenco non può essere caricato, il blocco mostra un errore con il pulsante **Try again**.

| Funzione | Cosa fa |
|----------|--------------|
| **Ricerca sul web** | Le risposte possono usare una ricerca sul web quando la domanda richiede informazioni aggiornate. |
| **Importa da indirizzi web** | Aggiunge pagine web a una base di conoscenza tramite il loro indirizzo. |
| **Fonti di dati** | Collega fonti esterne e mantiene sincronizzate le basi di conoscenza. |
| **sandbox di codice** | Gli agenti possono eseguire codice in un ambiente isolato. |
| **Competenze** | Gli agenti possono usare competenze riutilizzabili. Richiede la code sandbox. |
| **Browser locale** | Gli agenti possono aprire e leggere pagine in un browser. |
| **Memoria** | L'assistente ricorda fatti delle chat precedenti. Verifica le tue regole sulla protezione dei dati prima di attivarla. |
| **Input vocale** | Fai domande a voce. |
| **Modelli propri** | Usa modelli linguistici che la tua organizzazione collega da sé. Verifica dove vanno i dati prima di attivarla. |
| **Canali** | Usa l'assistente dai canali di chat collegati. |
| **Servizi MCP** | Collega servizi di strumenti esterni per gli agenti. Verifica le tue regole di sicurezza prima di attivarla. |
| **Immagini e multimodale** | Comprende le immagini nei documenti e nelle chat. |

## BOD Connection Stream

Questa scheda si trova nella pagina **Integrazione dei documenti** ed è chiusa per impostazione predefinita. L'icona info accanto all'interruttore dice **Cloud only feature**: lo stream è la destinazione del flusso di dati per i clienti cloud di Infor.

| Impostazione | Descrizione |
|---------|-------------|
| **Flusso di connessione BOD** | Attiva l'integrazione BOD (Business Object Document). **Effetto:** l'attivazione apre una finestra di conferma; dopo la conferma la connessione viene creata come abbonamento e DocBits genera lo **Nome del flusso**. La disattivazione annulla l'abbonamento allo stream. **Predefinito:** off. |
| **Nome del flusso** | Compare finché l'interruttore è attivo. Il campo è di sola lettura; usa l'icona di copia per copiare il nome e inseriscilo in Infor OS sotto **ION → Data Flows**. Vedi [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |


<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-it.png" alt="La pagina Integrazione dei documenti con la scheda Spedizioni e fornitori con l'interruttore Portale fornitori e la scheda Flusso di connessione BOD con l'interruttore e il campo di sola lettura Nome del flusso con icona di copia. Il nome del flusso è un segnaposto."><figcaption><p>Le schede <strong>Spedizioni e fornitori</strong> e <strong>Flusso di connessione BOD</strong> (il nome del flusso è un segnaposto).</p></figcaption></figure>
## Analytics

La scheda **Analisi** ha un solo interruttore, **Use PostgreSQL for Quality Analytics**. Sceglie da dove le analisi della qualità leggono i dati. La modifica viene salvata subito e non compare alcun messaggio di conferma. I testi di questa scheda sono mostrati in inglese in ogni lingua dell'interfaccia.


<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-it.png" alt="La scheda Analisi aperta con l'interruttore Use PostgreSQL for Quality Analytics e la tabella Feature Comparison di Prometheus e PostgreSQL."><figcaption><p>La scheda Analisi con l'interruttore e il confronto delle funzioni.</p></figcaption></figure>
| | Prometheus (interruttore off) | PostgreSQL (interruttore on) |
|---|---|---|
| Persistenza dei dati | Si azzera a ogni deploy | Conservati per 90 giorni |
| Analisi dei trend | No | Sì |
| Elenco dei campi peggiori | No | Sì |
| Indicatore di aggiornamento dei dati | No | Sì |
| Aggiornamenti in tempo reale | Immediati | Aggiornati ogni 15 minuti |

Il valore predefinito è off. Attivalo se vuoi i trend e l'elenco dei campi con le prestazioni peggiori. Lascialo disattivato se ti serve solo la vista in tempo reale.

## Video tutorial: panoramica delle impostazioni e dei moduli

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/it.mp4" %}
Panoramica delle impostazioni e dei moduli in DocBits
{% endembed %}

Il video mostra i cinque gruppi della panoramica delle Impostazioni, la ricerca e i collegamenti rapidi e ciò che controllano le tre pagine dei moduli.

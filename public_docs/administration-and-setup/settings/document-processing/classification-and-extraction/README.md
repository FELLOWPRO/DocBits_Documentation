# Classificazione ed estrazione

## Panoramica

**Classificazione ed estrazione** controlla come DocBits riconosce di che tipo è il documento ricevuto (classificazione) e come ne legge i valori e le tabelle (estrazione). Serve agli amministratori per regolare suddivisione, estrazione delle tabelle, confronto degli importi e assegnazione automatica del tipo di documento per l'intera organizzazione. Le modifiche riguardano i documenti elaborati successivamente.

In queste impostazioni puoi:

* Controllare come vengono **suddivisi** i documenti caricati e quante pagine vengono elaborate
* Configurare la **formattazione degli importi** per il confronto degli importi
* Impostare l'**estrazione delle tabelle**, compreso il modello AI usato per ogni fornitore
* Attivare o disattivare l'elaborazione dei file **ZUGFeRD** non supportati
* Definire **regole di classificazione** che assegnano automaticamente un tipo di documento
* Esaminare i **Modelli AI** e le loro etichette addestrate

La pagina ha **Generale** e **Regole di classificazione**, più **Modelli AI** quando il modulo per modelli ed etichette è abilitato per la tua organizzazione. I modelli di classificazione personalizzati e le etichette in **Modelli AI** sono separati dal selettore del livello di estrazione sotto **Generale → Estrazione**.

| Scheda | Contenuto |
|---|---|
| Generale | Divisione del documento, Elaborazione dei documenti, Formattazione degli importi, Estrazione, Documento elettronico |
| Regole di classificazione | Regole regex che classificano i documenti in base al nome dell'origine |
| Modelli AI | Modelli addestrati su misura con le loro etichette, i tipi di documento e la priorità |

## Accedere alle impostazioni di classificazione ed estrazione <a href="#accedere-alle-impostazioni-di-classification-and-extraction" id="accedere-alle-impostazioni-di-classification-and-extraction"></a>

Vai su **Impostazioni** → **Elaborazione dei documenti** → **Classificazione ed estrazione**.

## Quale impostazione funziona in quale fase del processo?

<figure><img src="../../../../.gitbook/assets/process-extraction-it-20261028.png" alt="Processo dal file ai dati riconosciuti: input, tipo di documento, valori estratti e risultato"><figcaption><p>Classificazione ed estrazione in ogni fase del processo. Il diagramma è schematico; le impostazioni attive della tua organizzazione determinano il comportamento effettivo.</p></figcaption></figure>

La classificazione risponde alla domanda **"Che tipo di documento è questo?"**. L'estrazione risponde **"Che valori contiene?"**. Le impostazioni di questa pagina influiscono su punti diversi dell'elaborazione e non vanno intese come un unico interruttore AI.

1. **Preparare l'input:** per i PDF si può usare il testo esistente o l'OCR; i documenti elettronici supportati possono fornire valori strutturati. Una suddivisione attivata può separare un documento in arrivo in base ai criteri configurati di codice a barre o codice QR.
2. **Determinare il tipo di documento:** regole di classificazione e modelli assegnano i documenti a un tipo e, se necessario, a un sottotipo. Questa assegnazione va distinta dalla successiva estrazione di campi e tabelle.
3. **Estrarre i valori:** le tabelle possono seguire percorsi diversi a seconda della configurazione e delle regole salvate applicabili. I campi di intestazione hanno propri indicatori di origine. Il solo modello AI selezionato quindi non spiega ogni valore di riga o di campo.
4. **Tracciare il risultato:** nella schermata di convalida controlla quale scheda della tabella contiene le righe e quale indicatore di origine ha un campo di intestazione. Se manca una fase di elaborazione, leggi i log del documento prima di modificare le impostazioni.

### Distinguere tra percorso delle regole e percorso AI

Regole di tabella salvate e adeguate possono determinare l'estrazione della tabella per il template o il fornitore pertinente. Senza regole adatte si può usare il percorso AI, quando l'estrazione delle tabelle con AI è attivata. Singole colonne possono avere proprie opzioni AI. Un campo di intestazione compilato dall'AI non significa che anche la tabella sia stata estratta dall'AI: campi di intestazione e tabelle vengono decisi separatamente.

La guida diagnostica [Quale percorso di estrazione è stato usato?](../../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) spiega schede, identificatori di origine e protocolli. La pagina [Modello AI](ai-model.md) spiega lo standard dell'organizzazione e le sostituzioni legate al template.

<figure><img src="../../../../.gitbook/assets/classify-overview-it-1231.png" alt="Scheda Generale con le sezioni Divisione del documento ed Elaborazione dei documenti."><figcaption><p>La prima sezione stabilisce dove separare i documenti. La seconda limita le pagine da elaborare.</p></figcaption></figure>

## Generale <a href="#general" id="general"></a>

{% hint style="warning" %}
Le impostazioni qui valgono per l'intera organizzazione e per i documenti elaborati successivamente. Riavvia un documento per estrarlo di nuovo con un'impostazione modificata.
{% endhint %}

In **Generale**, espandi la sezione che ti interessa. Controlla prima quale organizzazione hai selezionato. DocBits salva subito la maggior parte delle modifiche. Se modifichi il **Modello di codice a barre** e il campo contiene un valore, convalida il modello prima di salvarlo. Quando cambi la versione di estrazione delle tabelle, DocBits chiede conferma.

### Divisione del documento <a href="#document-splitting" id="document-splitting"></a>

**Dividere** decide se un documento caricato viene suddiviso in più documenti quando su una delle sue pagine compare un codice a barre. Il menu a discesa offre:

* Per impostazione predefinita DocBits elabora il file come un unico documento.
* **Dividere per codice a barre/QR-Code** – il documento viene suddiviso a ogni codice a barre rilevato.

<figure><img src="../../../../.gitbook/assets/classify-split-it-1231.png" alt="Divisione per codice a barre o QR con CODE-128 e QR-CODE selezionati."><figcaption><p>Scegli i tipi di codice da riconoscere. Il campo Modello di codice a barre, oscurato qui, consente di limitare la divisione ai valori che corrispondono a una regola.</p></figcaption></figure>

Quando è selezionato **Dividere per codice a barre/QR-Code**, compaiono altri due campi:

* **Tipo di codice a barre** – uno o più tipi di codice a barre da rilevare, per esempio *CODE-128* o *QR-CODE*.
* **Modello di codice a barre** – una regex a cui il valore del codice a barre deve corrispondere perché la suddivisione venga attivata. Lascialo vuoto per suddividere su qualsiasi codice a barre dei tipi selezionati. Il pattern viene validato prima di essere memorizzato; un'espressione non valida viene segnalata subito.

Dopo una suddivisione riuscita il documento padre viene eliminato e le pagine proseguono come documenti separati che condividono lo stesso batch.

<figure><img src="../../../../.gitbook/assets/anatomy-barcode-split.svg" alt="Illustrazione isometrica di otto fogli in un vassoio con uno scanner che legge un codice a barre sul foglio 6. Dei separatori stanno davanti ai fogli 3 e 6 e dividono i fogli in tre documenti, e un elastico circonda l'intero vassoio."><figcaption><p>Esempio con il pattern <code>^INV\d{6}$</code>: i codici sui fogli 3 e 6 corrispondono e ciascuno avvia un nuovo documento, il codice sul foglio 4 non corrisponde e non suddivide nulla, e l'elastico rappresenta il batch che i documenti risultanti condividono.</p></figcaption></figure>

### Elaborazione dei documenti <a href="#document-processing" id="document-processing"></a>

**Pagine da elaborare** limita quante pagine vengono sottoposte a OCR, classificate ed estratte per documento.

<figure><img src="../../../../.gitbook/assets/classify-process-it-1231.png" alt="Il campo Pagine da elaborare contiene il valore 10."><figcaption><p>In questo esempio DocBits elabora le prime dieci pagine e conserva il documento completo. Per elaborare tutte le pagine, lascia il campo vuoto o inserisci 0.</p></figcaption></figure>

* Un valore vuoto o **0** significa che tutte le pagine vengono elaborate.
* Un numero *N* limita OCR, classificazione ed estrazione alle prime *N* pagine. Il documento completo viene comunque memorizzato, mostrato ed esportato; le pagine oltre il limite sono mostrate in sola lettura.

### Formattazione degli importi <a href="#amount-formatting" id="amount-formatting"></a>

Due interruttori controllano come gli importi vengono confrontati con i dati anagrafici e con gli ordini di acquisto.

<figure><img src="../../../../.gitbook/assets/classify-amount-it-1231.png" alt="Le due opzioni per il confronto degli importi sono disattivate."><figcaption><p>Se non attivi né l’arrotondamento né la corrispondenza esatta, si applica la tolleranza predefinita.</p></figcaption></figure>

| Consenti arrotondamento | Richiedi corrispondenza esatta | Differenza ammessa nel confronto degli importi |
| --- | --- | --- |
| No | No | ±0,05 (comportamento predefinito) |
| Sì | No | ±0,5 |
| No | Sì | nessuna, gli importi devono corrispondere esattamente |

Solo uno dei due interruttori può essere attivo alla volta; abilitarne uno disabilita l'altro. Scegli la corrispondenza esatta solo se i tuoi dati anagrafici e gli ordini di acquisto riportano gli stessi importi al centesimo.

### Estrazione delle tabelle <a href="#table-extraction" id="table-extraction"></a>

{% hint style="info" %}
**Prerequisiti per un'estrazione delle tabelle funzionante**

* Il tipo di documento ha delle **colonne di tabella** (Impostazioni → Elaborazione dei documenti → Tipi di documento → [Colonne della tabella](../../global-settings/document-types/table-columns/README.md)). Senza colonne non c'è nulla in cui estrarre.
* **Estrazione della tabella** o **Estrazione della tabella AI** è attivata qui sotto, per l'intera organizzazione.
* Il documento ha testo leggibile: l'OCR è stato eseguito oppure si usa l'E-Text per i PDF nativi digitali ([Impostazioni OCR](../ocr-settings.md)).
* Addestramento e sostituzioni del modello AI valgono **per layout**, non per nome del fornitore. Una tabella addestrata vale per tutti i documenti che DocBits assegna a questo layout. Di solito provengono da un solo fornitore, ma possono provenire anche da un altro fornitore con un layout molto simile.
{% endhint %}

Puoi estrarre tabelle dai documenti abilitando **Estrazione della tabella** oppure **Estrazione della tabella AI**. Una tabella addestrata (basata sull'AI o manuale) è sempre collegata a un layout riconosciuto.

<figure><img src="../../../../.gitbook/assets/classify-table-it-1231.png" alt="Nella sezione Estrazione sono attive entrambe le opzioni per le tabelle."><figcaption><p>Estrazione della tabella applica le regole salvate. Estrazione della tabella AI permette di usare l’intelligenza artificiale.</p></figcaption></figure>

**Estrazione della tabella** – attiva l'estrazione delle tabelle basata su regole. Le tabelle vengono addestrate per layout nella schermata di convalida (vista di estrazione delle tabelle).\
Maggiori informazioni sull'addestramento [qui](../../../setup/document-training/training-line-fields-table-training/defining-tables-and-columns.md).

**Estrazione della tabella AI** – usa l'AI per estrarre tabelle da qualsiasi fornitore senza addestramento. Se i risultati per un layout non sono abbastanza accurati, addestra la tabella su un documento con questo layout; le regole salvate hanno quindi la precedenza sull'AI per questo layout.

**Utilizzare Table Extraction Vision (AI)** – scegli l'input per l'estrazione delle tabelle con AI da un menu a discesa a quattro modalità. È una selezione di modalità, non un interruttore separato acceso/spento. La modifica della modalità selezionata salva subito l'impostazione:

* **Disattivato (solo testo)** – viene usato solo il testo OCR.
* **Solo immagini** – viene letta solo l'immagine della pagina.
* **Ibrido (testo e immagini)** – livello di testo e immagine della pagina vengono combinati nella stessa richiesta.
* **Automatico (decisione in base al documento)** – DocBits sceglie per ogni documento l'input solo testo oppure ibrido.

<figure><img src="../../../../.gitbook/assets/classify-vision-it-1231.png" alt="Menu con quattro modalità di analisi e Disattivato (solo testo) selezionato."><figcaption><p>Puoi usare solo il testo, solo le immagini o entrambi. In modalità automatica DocBits sceglie come analizzare ogni documento.</p></figcaption></figure>

**Utilizzare l'estrazione strutturata (IA)** – l'interruttore imposta il valore predefinito dell'output strutturato per l'organizzazione. Le colonne richieste dipendono dalla selezione Use AI a tre stati; contano anche le sostituzioni del template e l'addestramento del fornitore. Leggi la guida completa su [configurazione, anteprima ed esempio](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md) per Structured Output per le tabelle.

<figure><img src="../../../../.gitbook/assets/structured-output-settings-it-20261104.png" alt="Controlli di estrazione attuali. Structured Output è disattivato in questa configurazione esistente, quindi non viene mostrata alcuna anteprima dello schema."><figcaption><p>Controlli di estrazione attuali. Structured Output è disattivato in questa configurazione esistente, quindi non viene mostrata alcuna anteprima dello schema.</p></figcaption></figure>

**Estrazione della tabella per l'elemento di costo** – se abilitata, DocBits può estrarre gli elementi di costo dalle tabelle a livello di riga e classificarli di conseguenza.\
Spiegazione dettagliata disponibile [qui](table-extraction-for-costing-element.md).

**Estrazione automatica del codice fiscale** – se abilitata, il sistema compila automaticamente il campo **Codice fiscale** nella schermata di convalida, a condizione che sia configurato un campo per il codice fiscale.\
Maggiori informazioni su questa impostazione [qui](auto-extract-tax-code.md).

**Salvare le regole di estrazione (solo amministratori)** – solo gli amministratori possono fare clic su *Salva regole* nell'addestramento della tabella. Attivala quando gli utenti continuano a salvare regole che compromettono l'estrazione di un fornitore.

**Estrarre i campi nascosti** – vengono estratti anche i campi contrassegnati come nascosti nelle impostazioni dei campi. Usala quando un valore serve per una regola o per un export ma non deve essere mostrato nella schermata di convalida.

**Modello AI** – imposta il modello dell'organizzazione per l'estrazione di campi e tabelle. Il menu offre Full, Fast, Nexus, Nexus Flash, Auto e Auto Nexus. Verifica disponibilità, qualità, durata e costi con documenti rappresentativi. Un livello non è sempre il più accurato o il più veloce per ogni documento. Le sostituzioni del template possono sostituire l'impostazione dell'organizzazione. La tabella sotto il selettore mostra:

* quali **fornitori** usano quale modello AI
* se usano l'estrazione strutturata (AI) e l'E-Text
* le opzioni per eliminare una voce e reimpostare così il fornitore al valore predefinito

Questa impostazione è spiegata in dettaglio [qui](ai-model.md).

#### Perché la tabella appare diversa da fornitore a fornitore?

L'elaborazione della tabella dipende dalle regole e dalle impostazioni salvate nel contesto del fornitore o del template pertinente:

* **Regole salvate** (addestramento della tabella): posizione della tabella e mappatura delle sue colonne sul layout di quel fornitore.
* **Tag della tabella AI e regole di formattazione**: i suggerimenti che l'utente ha salvato per la tabella AI di quel layout.
* **Modello AI specifico del template:** la selezione effettuata nella schermata di convalida viene salvata per organizzazione e template di estrazione corrente. Non cambia automaticamente ogni template dello stesso fornitore. Senza una sostituzione si usa l'impostazione dell'organizzazione applicabile.

Quindi il fornitore A con regole salvate mostra una tabella deterministica nella scheda *Extracted table* della schermata di convalida, mentre il fornitore B senza regole riceve la *AI Extracted table*. Per far comportare il fornitore B come A, addestra una volta la tabella di B. Per reimpostare un fornitore, elimina le sue regole nella schermata di convalida oppure reimposta i suoi dati di addestramento nella tabella del modello AI. Questo presuppone che DocBits assegni A e B a layout diversi: se entrambi condividono un layout, condividono anche le regole salvate e la loro eliminazione riguarda entrambi.

<a id="preference-keys"></a>

#### Chiavi delle preferenze

Ogni interruttore di questa sezione viene memorizzato come preferenza dell'organizzazione. Usa la chiave quando imposti il valore tramite l'API (`/preferences/set_preference`), uno script o il DocBits MCP (`get_preference` / `set_preference`).

| Impostazione | Chiave della preferenza | Valori | Valore predefinito | Ambito |
|---|---|---|---|---|
| Dividere | `SPLIT_DOCUMENT_ON_BARCODE` | `true` / `false` | `false` | Organizzazione |
| Tipo di codice a barre | `SPLIT_DOCUMENT_BARCODE_TYPE` | elenco dei nomi dei tipi di codice a barre | vuoto | Organizzazione |
| Modello di codice a barre | `SPLIT_DOCUMENT_BARCODE_PATTERN` | stringa regex | vuoto | Organizzazione |
| Pagine da elaborare | `RESTRICT_TO_PAGES` | numero; vuoto o `0` = tutte le pagine | `150` (vedi le note) | Organizzazione |
| Consenti l'arrotondamento durante il confronto degli importi | `AMOUNTS_ROUNDING` | `true` / `false` | `false` | Organizzazione |
| Richiedi corrispondenza esatta per il confronto degli importi | `AMOUNTS_NO_ROUNDING` | `true` / `false` | `false` | Organizzazione |
| Estrazione della tabella | `TABLE_EXTRACTION_SETTING` | `true` / `false` | `false` | Organizzazione |
| Estrazione della tabella AI | `USE_AI_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizzazione |
| Utilizzare Table Extraction Vision (AI) | `TABLE_EXTRACTION_VISION_MODE` | `off`, `vision`, `hybrid`, `auto`; se non impostata, la modalità è determinata dalla preferenza legacy | vuoto, equivale a `off` (vedi le note) | Organizzazione |
| Visione per le tabelle (opzione precedente) | `TABLE_EXTRACTION_USE_VISION` | `true` / `false`; significa di fatto `vision` | `false` | Organizzazione |
| Utilizzare l'estrazione strutturata (IA) | `USE_STRUCTURED_EXTRACTION` | `true` / `false` | valore dell'ambiente (vedi le note) | Organizzazione; sostituibile per layout |
| Estrazione della tabella per l'elemento di costo | `CHARGES_TABLE_EXTRACTION` | `true` / `false` | `false` | Organizzazione |
| Estrazione automatica del codice fiscale | `AUTO_EXTRACT_TAX_CODE` | `true` / `false` | `false` | Organizzazione |
| Salvare le regole di estrazione (solo amministratori) | `ONLY_ADMIN_CAN_SAVE_RULES` | `true` / `false` | `false` | Organizzazione |
| Estrarre i campi nascosti | `EXTRACT_HIDDEN_FIELDS` | `true` / `false` | `true` | Organizzazione |
| Modello AI | `AI_MODEL` | nome del livello: Full, Fast, Nexus, Nexus Flash, Auto, Auto Nexus (si imposta con il selettore del modello AI; i valori tecnici memorizzati sono gestiti da DocBits) | valore dell'ambiente (vedi le note) | Organizzazione; sostituibile per layout |
| Versione dell’estrazione delle tabelle (conferma) | `TBL_EXT_VERSION` | stringa di versione | – | Organizzazione |
| Impostazioni OCR → Usa i dati AI per le tabelle se disponibili | `USE_AI_DATA_FOR_TABLE` | `true` / `false` | `true` | Organizzazione |
| Impostazioni OCR → Usa il testo elettronico se disponibile | `USE_ETEXT_IF_AVAILABLE` | `true` / `false` | `true` | Organizzazione; sostituibile per layout |

Note:

* Le preferenze booleane vengono memorizzate come stringhe `true` / `false`. Una chiave non impostata usa il valore predefinito di quell'impostazione; l'interfaccia mostra **Estrarre i campi nascosti** come attivo quando non è impostato. Non dare per scontato che ogni chiave assente significhi false. Per la maggior parte di queste chiavi DocBits converte `1` o `0` in `true` / `false`. Non lo fa per tutte: `USE_STRUCTURED_EXTRACTION`, `EXTRACT_HIDDEN_FIELDS` e `CHARGES_TABLE_EXTRACTION`, per esempio, vengono memorizzate esattamente come inviate. Invia sempre `true` o `false`.
* `RESTRICT_TO_PAGES`: finché la tua organizzazione non ha salvato un proprio valore, vale il valore predefinito di `150` pagine. Un valore vuoto salvato o `0` significa tutte le pagine.
* `AI_MODEL` e `USE_STRUCTURED_EXTRACTION` non hanno un valore predefinito fisso: finché la tua organizzazione non ha salvato un proprio valore, vale quello predefinito del tuo ambiente DocBits. La pagina delle impostazioni mostra il valore in vigore. Per un nuovo layout senza regole di tabella salvate, DocBits può attivare automaticamente l'estrazione strutturata e salvarla per quel layout, vedi [Structured Output per le tabelle](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Un `TABLE_EXTRACTION_VISION_MODE` non impostato viene risolto dal vecchio interruttore `TABLE_EXTRACTION_USE_VISION`: `true` dà `vision`, qualunque altro valore dà `off`.
* La modifica di una chiave ha effetto sui documenti elaborati in seguito. Riavvia un documento per estrarlo di nuovo con la nuova impostazione.
* `AI_MODEL`, `USE_STRUCTURED_EXTRACTION` e `USE_ETEXT_IF_AVAILABLE` possono essere sostituite per un singolo layout: un amministratore apre un documento con questo layout nella schermata di convalida e modifica l'impostazione in **Altre opzioni**. La sostituzione ha quindi la precedenza sulla preferenza dell'organizzazione e il documento viene riavviato. Vedi [Modello AI specifico per fornitore](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md) e [Structured Output per le tabelle](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
* Tramite il [DocBits MCP](../../../../advanced-functions-and-tools/docbits-mcp/README.md), `get_preference` legge una chiave e `set_preference` la scrive. Per scrivere servono i diritti di amministratore dell'organizzazione.

### Documento elettronico <a href="#electronic-document" id="electronic-document"></a>

**Elaborazione di ZUGFeRD PDF non supportati** – se abilitata, le versioni **ZUGFeRD** non supportate vengono elaborate come PDF standard e l'XML incorporato viene ignorato.

L'elenco delle versioni **ZUGFeRD** supportate è disponibile [qui](../../global-settings/document-types/edi/zugferd/README.md).

<figure><img src="../../../../.gitbook/assets/classify-edoc-it-1231.png" alt="Elaborazione di ZUGFeRD PDF non supportati attivata."><figcaption><p>Se la versione di ZUGFeRD non è supportata, DocBits elabora il PDF e ignora il file XML incorporato.</p></figcaption></figure>

## Regole di classificazione <a href="#classification-rules" id="classification-rules"></a>

La scheda **Regole di classificazione** elenca le regole che assegnano automaticamente un tipo di documento durante l'elaborazione. Ogni regola confronta un **pattern regex** con il nome dell'origine del documento e, in caso di corrispondenza, imposta il tipo di documento e facoltativamente un sottotipo di documento.

Passa alla scheda facendo clic su **Regole di classificazione** in cima alla pagina.

<figure><img src="../../../../.gitbook/assets/classify-rules-it-1231.png" alt="Scheda delle regole con Ricerca per colonna, Aggiungi e le intestazioni della tabella."><figcaption><p>Cerca una regola esistente o scegli Aggiungi per crearne una.</p></figcaption></figure>

La tabella ha una riga per regola con queste colonne:

* **Tipo** – dove viene applicato il pattern. Esistono due tipi: **Codice a barre** e **E-Mail**.
* **Modello** – la regex memorizzata per la regola.
* **Tipo di documento** – il tipo di documento assegnato quando il pattern corrisponde.
* **Tipo di documento secondario** – il sottotipo di documento assegnato quando il pattern corrisponde.
* **Organizzazione secondaria** – la sotto-organizzazione a cui la regola è limitata. Vuoto significa che la regola vale per tutte le sotto-organizzazioni.
* **Azioni** – il menu della riga con *Modifica* e *Elimina*.

Il campo di ricerca sopra la tabella filtra tutte le colonne, comprese le etichette mostrate delle colonne a discesa.

### Aggiungere una nuova regola di classificazione

1.  Fai clic su **Aggiungi** sopra la tabella.

    <figure><img src="../../../../.gitbook/assets/classify-rule-it-1231.png" alt="Modulo vuoto per configurare una regola di classificazione, con il campo Modello e il comando Mostra aiuto."><figcaption><p>Il campo Tipo indica quale origine confrontare con l’espressione regolare. Tipo di documento determina la categoria da assegnare se il confronto ha esito positivo.</p></figcaption></figure>
2. Compila i campi:
   * **Modello** (obbligatorio) – la regex che la regola cerca.
   * **Tipo** (obbligatorio) – **Codice a barre** oppure **E-Mail**. Questo decide su quale nome di origine viene confrontato il pattern.
   * **Organizzazione secondaria** *(facoltativo)* – limita la regola a una sotto-organizzazione.
   * **Tipo di documento** – il tipo di documento assegnato quando il pattern corrisponde.
   * **Tipo di documento secondario** *(facoltativo)* – un tipo più specifico; l'elenco dipende dal tipo di documento selezionato. Cambiando il tipo di documento si azzera il sottotipo di documento.
3.  Fai clic su **Salva**.

La finestra valida il pattern prima di salvare. Un pattern già usato da un'altra regola viene rifiutato con un avviso di duplicazione; un pattern vuoto viene rifiutato con il messaggio di campo obbligatorio.

#### Guida per il pattern

L'interruttore **Mostra aiuto** sotto il campo del pattern apre un riferimento in linea con i formati del nome di origine su cui viene confrontato il pattern:

* **O365** – `Email condivisa + Cartella › Email condivisa › Cartella › Email › ID`
* **Gmail** – `Email + Cartella › Cartella › Email › ID`

<figure><img src="../../../../.gitbook/assets/classify-help-it-1231.png" alt="Ordine dei campi del nome sorgente per O365 e Gmail ed esempi di espressioni regolari."><figcaption><p>Verifica la sequenza dei campi per il servizio di posta in uso. Nel nome sorgente i due punti separano i campi.</p></figcaption></figure>

Esempi riportati nel pannello:

* `.*@acme\.de.*` – qualsiasi origine da quella casella
* `^ap@acme\.de:.*` – una casella specifica, qualsiasi cartella

Suggerimento: usa `^` / `$` come àncore per corrispondenze esatte, esegui l'escape dei punti come `\.` e usa `:` come separatore dei campi. Vince il primo insieme di campi presente nel nome di origine.

Se usi il tipo **E-Mail**, il pattern viene confrontato con i nomi della casella e delle cartelle della posta importata, non con il contenuto del documento.

### Modificare una regola di classificazione

1.  Fai clic sui tre punti nella colonna **Azioni** della regola che vuoi modificare.
2.  Seleziona **Modifica**. La finestra si apre con i valori attuali della regola.
3. Apporta le modifiche al pattern, al tipo, alla sotto-organizzazione, al tipo di documento o al sottotipo di documento.
4.  Fai clic su **Salva**.

Vale la stessa validazione dell'aggiunta: il pattern non deve essere vuoto e non deve duplicare il pattern di un'altra regola.

### Eliminare una regola di classificazione

1. Fai clic sui tre punti nella colonna **Azioni**.
2. Seleziona **Elimina**.

La regola viene rimossa subito dall'elenco. Eliminare una regola non modifica i documenti già classificati con essa.

## Modelli AI <a href="#ai-models" id="ai-models"></a>

La scheda **Modelli AI** mostra i modelli addestrati su misura disponibili per la classificazione dei documenti e le loro etichette. Compare solo quando il modulo per modelli ed etichette è abilitato per la tua organizzazione.

<figure><img src="../../../../.gitbook/assets/classify-models-it-1231.png" alt="La scheda Modelli AI mostra il messaggio «Nessun record trovato!»."><figcaption><p>L’elenco è vuoto se l’organizzazione non dispone ancora di modelli di classificazione personalizzati.</p></figcaption></figure>

Se per l'organizzazione non è disponibile alcun modello personalizzato, la scheda mostra *Nessun record trovato!*.

### Modelli

Ogni modello è una voce espandibile con:

* il **nome del modello** e un badge **Predefinito** sul modello usato quando non se ne applica nessun altro;
* il numero di **etichette** addestrate per quel modello;
* per ogni modello, una volta espanso: **Tipo**, **Solo prima pagina** e **Versione**.

Sotto queste informazioni sono elencate le etichette del modello.

### Etichette

Le etichette sono ciò che il modello apprende. Ogni etichetta mappa un pattern riconosciuto dal modello su un tipo di documento.

* **Nome** – il nome dell'etichetta.
* **Modello successivo** – un modello che continua l'elaborazione dell'output di questa etichetta.
* **Tipo di documento** – il tipo di documento assegnato dall'etichetta.
* **Tipo di documento secondario** – un tipo più specifico per l'etichetta.
* **Priorità** – l'ordine in cui le etichette vengono valutate; prima i numeri più bassi.

Il campo di ricerca sopra la tabella delle etichette filtra le etichette del modello selezionato.

### Modificare un'etichetta

Fai clic sull'icona a forma di penna su una riga di etichetta per aprire la finestra di modifica. Offre **Modello successivo** e **Tipo di documento**; impostane uno, perché la finestra richiede un modello successivo oppure un tipo di documento. Fai clic su **Salva** per applicare la modifica.

## Pagine correlate

* [AI Table](../../../../end-user-and-partner-section/end-user-section/ai-table/README.md)
* [Structured Output per le tabelle](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md)
* [Modello AI](ai-model.md) – i sei livelli di estrazione e come un fornitore ottiene un proprio modello
* [Estrazione automatica del codice fiscale](auto-extract-tax-code.md)
* [Estrazione della tabella per l'elemento di costo](table-extraction-for-costing-element.md)
* [Impostazioni OCR](../ocr-settings.md)

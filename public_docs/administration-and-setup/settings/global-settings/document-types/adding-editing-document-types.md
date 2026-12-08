# Aggiungere e modificare tipi di documento

Gli amministratori possono creare un tipo di documento personalizzato o modificare le impostazioni di uno esistente. Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento** (gruppo **Elaborazione dei documenti** nella barra laterale). La pagina separa i **Tipi di documento predefiniti** integrati dai **Tipi di documenti personalizzati**.

<figure><img src="../../../../.gitbook/assets/document-types-overview-20261104-it.png" alt="La pagina Tipi di documento: la sezione Tipi di documento predefiniti con la scheda Fattura, che mostra gli interruttori Attivare ed Extraction, l'ingranaggio Altre impostazioni e i collegamenti Layout, Campi, Tabelle, Regole di convalida, Regole di trasformazione, Script, Modello di formazione, E-Doc, Sottotipi di documento e Registri; le altre schede mostrano meno collegamenti."><figcaption><p>Dalla scheda di un tipo di documento si apre l'impostazione da modificare. La scheda Fattura offre più collegamenti perché per essa sono attive le regole di convalida e di trasformazione.</p></figcaption></figure>

## Creare un tipo di documento personalizzato

1. Scorri fino a **Tipi di documenti personalizzati** e seleziona **+ Nuovo**. I tipi predefiniti forniti da DocBits non possono essere eliminati; crea un tipo personalizzato per una nuova categoria.
2. In **Creare**, inserisci un **Nome** chiaro. Seleziona **Tabella disponibile** se questo tipo di documento richiede tabelle con righe di dettaglio. Scegli **Auto** per l'addestramento del modello con documenti di esempio oppure **Regex** per il riconoscimento basato su modelli. La **Descrizione** e la scelta tra **Auto** e **Regex** guidano soltanto i passaggi della procedura guidata; la descrizione non viene memorizzata con il tipo di documento.
3. Seleziona **Avanti** per creare il tipo di documento e proseguire la configurazione. **Avanti salva il nuovo tipo in questo punto**; non è solo un'anteprima. Evita di inserire un nome di prova in un'organizzazione di produzione.
4. Per **Auto**, carica almeno **10 documenti di esempio** prima di continuare. Per **Regex**, crea almeno **due modelli**. Questi requisiti derivano dall'attuale flusso di creazione. I dettagli sull'addestramento sono nella pagina [Addestramento del Modello](model-training/README.md).
5. In **Campi e gruppi**, crea i gruppi necessari (scheda **Gruppi**) e almeno un campo (scheda **Campi**). Se è stata selezionata **Tabella disponibile**, prosegui con il passaggio delle tabelle (schede **Tabelle** e **Colonne**) e configura la tabella. Seleziona **Finish** quando la configurazione richiesta è completa.
6. Attiva **Attivare** sulla scheda del nuovo tipo. **Un nuovo tipo di documento è inattivo per impostazione predefinita**; non elabora alcun documento finché non lo attivi. Se esci dalla procedura guidata prima di **Finish**, il tipo già salvato rimane nell'elenco in uno stato incompleto e inattivo.

### Regole di denominazione

* Il nome è obbligatorio e può contenere lettere, cifre, spazi, trattini e trattini bassi.
* DocBits converte gli spazi in trattini bassi e il nome in maiuscolo; il **Titolo** resta come lo hai digitato.
* Il nome deve essere univoco e non deve coincidere con un tipo di documento predefinito (ad esempio Order Confirmation) né con uno dei tuoi tipi.
* Il nome non può essere modificato dopo la creazione. Per usare un altro nome, crea un nuovo tipo.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-it.png" alt="Sezione Tipi di documenti personalizzati con il pulsante Nuovo"><figcaption><p>Il pulsante Nuovo avvia la procedura guidata per il tipo di documento personalizzato.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-it.png" alt="La pagina Creare un nuovo tipo di documento con i passaggi Creare, Caricare e Campi e gruppi, i campi Nome e Descrizione, la casella Tabella disponibile, i pulsanti Auto e Regex e Avanti"><figcaption><p>Il primo passaggio della procedura guidata. Scegli Auto o Regex e seleziona Avanti, che salva il nuovo tipo.</p></figcaption></figure>

## Modificare un tipo di documento esistente

Trova la scheda del tipo sotto **Tipi di documento predefiniti** o **Tipi di documenti personalizzati**. I controlli su ogni scheda hanno funzioni diverse:

| Controllo | Funzione |
| --- | --- |
| **Attivare** | Attiva o disattiva l'elaborazione di questo tipo di documento. Verifica lo stato attuale prima di modificarlo. |
| **Extraction** | Passa tra le modalità di estrazione **Flex** e **Fix**; non attiva né disattiva il tipo di documento. Passa il mouse sull'interruttore per vedere la modalità attuale. Può essere modificata solo per i tipi di documento personalizzati; per i tipi predefiniti DocBits rifiuta la modifica con un messaggio di errore. |
| **Impostazioni** (ingranaggio) | Apre **Altre impostazioni** per quel tipo di documento. |
| **Layout** | Apre il layout di convalida. Vedi [navigare il Layout Manager](layout-manager/navigating-the-layout-manager.md). |
| **Campi** | Apre la configurazione dei campi. Vedi [Aggiungere e modificare i campi](fields/adding-and-editing-fields.md). |
| **Tabelle** | Apre le colonne della tabella per questo tipo di documento. |
| **Regole di convalida** | Apre le [regole di convalida personalizzate](custom-validation-rules.md) di questo tipo di documento. Visibile quando il gestore delle regole è disponibile. |
| **Regole di trasformazione** | Apre le [regole di trasformazione](transformation-rules/README.md) di questo tipo di documento. Visibile quando il gestore delle regole è disponibile. |
| **Script** | Apre gli script di elaborazione quando la funzione è disponibile. |
| **Modello di formazione** | Apre i dati di addestramento e le opzioni del modello. |
| **E-Doc** | Apre le impostazioni dei documenti elettronici quando disponibili. Vedi [Documenti elettronici](edi/README.md). |
| **Sottotipi di documento** | Apre le impostazioni dei sottotipi; vedi [Sottotipi di Documento](document-sub-types.md). |
| **Registri** | Apre i [Registri di esecuzione delle regole](rule-execution-logs.md) di questo tipo di documento, una riga per ogni regola valutata. Visibile quando Manage Layouts, Regole di convalida personalizzate o Regole di trasformazione è attivato. |

**Layout**, **Campi**, **Tabelle**, **Modello di formazione** e **Sottotipi di documento** sono sempre visibili; gli altri collegamenti dipendono dalle funzioni abilitate dell'organizzazione. Apri la sezione pertinente, apporta lì la modifica prevista e verifica un documento di esempio nella vista di convalida prima di usare il tipo aggiornato nell'elaborazione ordinaria.

## Eliminare un tipo di documento personalizzato

I tipi personalizzati mostrano un'icona del cestino sulla loro scheda; i tipi predefiniti no. Dopo aver confermato **Are you sure?** con **Delete**, il tipo viene rimosso insieme ai suoi gruppi di campi, campi, regole di convalida dei campi, tabelle e colonne di tabella. I documenti esistenti non vengono modificati e nell'interfaccia non è possibile annullare l'operazione. Vedi [Tipi di documento](README.md#eliminare-un-tipo-di-documento-personalizzato).

# Voci di riga nell'esportazione

Cosa succede alla tabella delle voci di riga quando un documento viene approvato ed esportato dipende dal metodo di esportazione. Questa pagina spiega quali colonne lasciano DocBits, quali sono obbligatorie e perché un'esportazione può mostrare meno righe della schermata di validazione.

## Due tipi di esportazione

I nomi dei metodi di esportazione nella tabella sono gli identificatori tecnici dei tipi di esportazione che configuri in [Esportazione](.). I metodi JSON/XML (webhook, SFTP) inviano la tabella così com'è. I metodi Infor inviano ciò che DocBits ne ricava per l'ERP.

| Metodo di esportazione | Cosa viene inviato per la tabella |
|---|---|
| **webhook**, **watcher**, **sftp**, **infor_sftp** (JSON / XML) | La tabella così com'è nella schermata di validazione: ogni [colonna della tabella](../../global-settings/document-types/table-columns/README.md) non nascosta di ogni riga, con valore, valore formattato e confidenza. |
| **infor-m3-cloud**, **infor-m3-toml-cloud**, **infor-idm-***, **infor-gls840-onpremise**, **infor-m3-oc-charges-onpremise** (BOD Infor ERP / SAP) | Non la tabella grezza. DocBits costruisce da essa le **righe di ricevimento** e le **righe di costo** (vedi sotto) e le mappa sui campi del BOD con la mappatura configurata in [Esportazione verso INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md). |

## Righe di ricevimento e righe di costo (esportazioni Infor)

Una riga di fattura nell'ERP è o una **riga di ricevimento**, che salda un ricevimento di ordine di acquisto, o una **riga di costo**, che contabilizza un importo su un conto contabile con dimensioni. DocBits decide per ogni riga della fattura:

* Le **righe di ricevimento** derivano dal **PO matching**. Ogni riga della fattura abbinata a una riga di PO (Dashboard → PO Match, oppure automaticamente con *PO auto match*) diventa una riga di ricevimento con numero di PO, riga di PO, riga di ricevimento e la quantità e l'importo abbinati. Una fattura senza abbinamento PO **non ha righe di ricevimento**: l'anteprima dell'esportazione mostra allora `receipt_lines: []`, il che è corretto, non un bug.
* Le **righe di costo** derivano dalla **registrazione contabile** creata dal passaggio di contabilità analitica (o da Auto Accounting): conto contabile, dimensioni, importo, quantità per riga. Una fattura senza registrazione contabile non ha righe di costo.
* Le **righe imposta** vengono costruite dagli importi delle imposte dell'intestazione, non dalla tabella.

Quindi, per le esportazioni Infor, la tabella delle voci di riga è l'*input* del PO matching e della contabilità; ciò che l'ERP riceve è il risultato di questi due passaggi. Una riga che non è né abbinata a un PO né contabilizzata non arriva all'ERP.

{% hint style="warning" %}
Perché il PO matching funzioni, la tabella deve avere le colonne predefinite **item number, unit price, quantity and total amount**. Se una di esse è nascosta, la schermata di validazione mostra *Line Item Table is missing Mandatory column for PO* e non è possibile costruire righe di ricevimento.
{% endhint %}

## Colonne obbligatorie e finestra di approvazione

Prima che un documento possa essere approvato, DocBits controlla la tabella:

1. Ogni colonna contrassegnata **Is Required** (**Settings → Document Types → Table Columns**) deve avere un valore in ogni riga.
2. Ogni riga deve superare il **controllo del totale riga**: `total = quantity × unit price + charges − discount` entro la tolleranza ammessa. Le regole di validazione fornite ammettono 0,02; il controllo integrato, che viene eseguito quando le regole di validazione sono disattivate, ammette 0,05 per impostazione predefinita. Le righe che non lo superano vengono evidenziate; il messaggio indica il valore atteso e quello effettivo.
3. La **somma dei totali di riga** viene confrontata con l'importo netto nell'intestazione. Una differenza genera un avviso, che trattiene il documento finché non selezioni **Riconoscere**.

La finestra di approvazione elenca ciò che manca ancora. Con **Saltare la convalida della tabella** (Tipi di documento → Altre impostazioni) un amministratore può far trattare come valida la tabella di un tipo di documento; totali di riga e colonne obbligatorie non bloccano più il documento, ma i relativi messaggi possono comunque comparire nelle righe. I controlli dell'intestazione restano attivi.

Dettagli sui messaggi: [Risoluzione dei Problemi di Estrazione delle Tabelle](../../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md#messaggi-sulla-tabella).

## Tabella vuota

* Le **esportazioni JSON / XML** omettono una tabella senza righe. Se il documento non ha altre tabelle, il JSON standard contiene `tables: []`. Il sistema ricevente deve gestire una tabella mancante.
* Le **esportazioni Infor** senza righe di ricevimento e senza righe di costo inviano solo l'intestazione e le righe imposta. La maggior parte degli ERP rifiuta una fattura senza righe: configura Auto Accounting o una riga di costo predefinita per questi tipi di documento, oppure instradali verso un'esportazione diversa.
* Un tipo di documento **senza tabella** (nessuna tabella configurata) non invia mai dati di riga; è il comportamento atteso per tipi di documento come le conferme d'ordine, che vengono abbinate a livello di intestazione.

## Verificare prima di approvare

Se l'ERP segnala righe mancanti, controlla prima i due dati di partenza: la riga della fattura è stata abbinata a una riga dell'ordine di acquisto, oppure esiste per essa una registrazione contabile? Il supporto o il tuo partner DocBits può anche leggere l'anteprima di esportazione del documento.

Per i partner con accesso all'API o all'MCP: lo strumento MCP `get_export_preview(doc_id)` restituisce un riepilogo. Non è il file inviato all'ERP.

| Parte dell'anteprima | Contenuto |
| --- | --- |
| `fields` | I campi di intestazione con valore e valore formattato |
| `invoice_data` → `receipt_lines`, `line_charges`, `tax_lines` | Compilati solo a partire dalle righe di fattura abbinate a un ordine di acquisto. Senza abbinamento sono tutti e tre vuoti. |
| `invoice_data` → `header_charges` | Spese a livello di intestazione risultanti dall'abbinamento con l'ordine di acquisto |
| `invoice_data` → `cost_lines` | La chiave è presente, ma per la fattura è sempre vuota. DocBits crea le righe di costo dalla registrazione contabile durante l'esportazione. |
| `debit_note_data`, `credit_note_data` | La stessa struttura per note di debito e di credito. Qui `cost_lines` può essere compilato, con le differenze risultanti dall'abbinamento con l'ordine di acquisto. |

Quindi `cost_lines` vuoto nell'anteprima non dimostra che manchi la registrazione contabile, e `tax_lines` vuoto non dimostra che l'esportazione non abbia righe d'imposta. L'anteprima non ha una voce `tables`. Per le esportazioni JSON o XML, leggi la tabella con `get_extracted_tables(doc_id)`.

## Pagine correlate

* [Esportazione](.): configurazioni e metodi di esportazione
* [Colonne della Tabella](../../global-settings/document-types/table-columns/README.md)
* [Esportazione verso INFOR](../../../../infor-integration-and-configuration/exporting-to-infor/README.md): mappature dei campi BOD per righe di ricevimento, di costo e imposta

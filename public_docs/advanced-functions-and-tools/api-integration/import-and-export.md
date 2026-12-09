# Importare ed esportare dati con l’API DocBits

Usate l’API DocBits per importare dati anagrafici e recuperare i dati dei documenti elaborati dopo una notifica. La vostra integrazione invia le richieste API e trasferisce i risultati al sistema di destinazione. La documentazione interattiva Swagger dell’API descrive le operazioni disponibili nel vostro ambiente DocBits.

## Checklist per amministratore e integratore

**Amministratore DocBits**

- Identificate l’ambiente di produzione o Sandbox, l’organizzazione e le eventuali sotto-organizzazioni, i tipi di documento e i dataset anagrafici inclusi. Create una chiave API dedicata con gli accessi necessari e trasmettetela tramite un canale sicuro approvato. Definite responsabili, rotazione e revoca.
- Concordate il contratto del webhook e l’endpoint ricevente, inclusi autenticazione, payload, evento di attivazione e gestione degli errori. Testate prima con dati non di produzione. Configurate solo l’integrazione necessaria al flusso concordato.
- Identificate il file originale o elaborato e gli allegati previsti, la mappatura del sistema ricevente e chi monitora e risolve gli errori.

**Integratore del cliente**

- Conservate la chiave in modo sicuro; limitatene l’uso ed evitate di registrare credenziali o contenuti dei documenti nei log. Confermate connettività e accesso all’organizzazione e alla sotto-organizzazione previste.
- Implementate ricevitore, chiamate API, mappatura, trasferimento successivo, gestione dei duplicati, monitoraggio degli errori e recupero. Registrate ID documento ed esiti dei trasferimenti per la riconciliazione.
- Verificate attivazione e payload concordati in un ambiente di test, quindi testate caricamento, stato, recupero, accesso ai file, importazione anagrafica, rilettura e trasferimento alla destinazione con record rappresentativi.

![Responsabilità per la configurazione dell’integrazione API DocBits](../../.gitbook/assets/api-integration-setup-it.png)

## Prima di iniziare

1. Richiedete all’amministratore DocBits l’URL di base dell’API, l’URL Swagger/OpenAPI, una [chiave API](../../administration-and-setup/settings/global-settings/integration/api-key-management.md) e l’ID dell’organizzazione per il vostro **ambiente di test**. Usate lo stesso ambiente e la stessa organizzazione per il webhook e le richieste API.
2. Concedete all’account di integrazione l’accesso ai documenti e ai dati anagrafici interessati. Conservate la chiave in un gestore di segreti; non inseritela nel codice sorgente, nelle schermate o nei log.
3. Aprite [Swagger di produzione](https://api.docbits.com/docs), selezionate **Authorize**, inserite la sola chiave API in `X-API-KEY` senza prefisso `Bearer` e controllate parametri e risposte di ogni operazione. Gli esempi API DocBits usano l’intestazione `X-API-KEY`. Se un’operazione o un campo differisce dagli esempi seguenti, prevale il contratto Swagger distribuito nel vostro ambiente.
4. Concordate con il referente DocBits la destinazione del webhook e il contratto esatto della notifica. Prima di implementare il ricevitore, confermate l’attivazione allo stato finished, l’autenticazione della notifica in entrata, il campo ID documento e la risposta prevista e la gestione degli errori.

Gli esempi seguenti usano `DOCBITS_API_BASE_URL`, `DOCBITS_API_KEY` e `DOCBITS_ORG_ID` come variabili d’ambiente e `DOC_ID` per l’ID ricevuto nella notifica. Impostatele con i valori del vostro ambiente. L’URL di base deve includere l’eventuale prefisso di percorso specifico dell’ambiente; non aggiungete una barra finale.

Per la produzione, l’URL di base dell’API è `https://api.docbits.com/prod-api`; il [contratto OpenAPI di produzione](https://api.docbits.com/prod-api/openapi.json) descrive le operazioni disponibili. Per altri ambienti usate l’URL fornito dall’amministratore. Swagger è interattivo: **Try it out** abilita la modifica e **Execute** invia una richiesta reale all’ambiente selezionato.

Per confermare connettività e autorizzazioni con una chiamata di sola lettura:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/document_type/get_document_types" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Una risposta riuscita contiene `success: true` e un array `data` di tipi di documento; controllate i tipi restituiti e il corpo della risposta. Una connessione riuscita, da sola, non dimostra l’accesso a ogni dataset o documento.

## Trovare l’operazione

I percorsi seguenti sono relativi all’URL di base dell’API. L’accesso ai dataset e ai documenti dipende dall’organizzazione e dalle autorizzazioni.

| Metodo e percorso | Input necessari | Scopo |
| --- | --- | --- |
| `GET /document_type/get_document_types` | Chiave autenticata | [Testare la connessione](#prima-di-iniziare) ed elencare i tipi. |
| `POST /document/process_documents` | Modulo: `org_id`, `files` | [Caricare](#caricare-un-documento-e-controllarne-lo-stato) uno o più file. |
| `GET /document/status/by-id/{doc_id}` | Percorso `doc_id`, query `org_id` | [Controllare lo stato](#caricare-un-documento-e-controllarne-lo-stato). |
| `GET /document/by-id/{doc_id}` | Percorso `doc_id`, query `org_id` | [Recuperare i dati estratti](#esportazione-ricevere-una-notifica-e-recuperare-un-documento). |
| `GET /master_data_lookup/get_dataset_types` | Chiave autenticata | [Elencare i dataset](#importazione-inviare-dati-di-fornitori-e-ordini-di-acquisto). |
| `GET /master_data_lookup/get_dataset_fields` | Query `dataset_name` | [Esaminare i campi](#importazione-inviare-dati-di-fornitori-e-ordini-di-acquisto). |
| `POST /master_data_lookup/import_data` | Modulo `data_type` e CSV in `file` o `csv_data` | [Importare dati anagrafici](#importazione-inviare-dati-di-fornitori-e-ordini-di-acquisto). |
| `GET /master_data_lookup/get_data` | Query `data_type` | [Leggere una pagina](#rileggere-e-riconciliare). |
| `GET /master_data_lookup/download_csv` | Query `data_type`, impostare `delimiter` | [Scaricare CSV](#rileggere-e-riconciliare). |
| `GET /resource/document/{doc_id}/{filename}` | Percorso `doc_id`, `filename`; query `token` per l’autenticazione | [Recuperare un file](#esportazione-ricevere-una-notifica-e-recuperare-un-documento). |

## Caricare un documento e controllarne lo stato

Il caricamento è un flusso in entrata separato. Con un PDF di test approvato `invoice.pdf`, inviate una richiesta multipart. Ripetete `files` per altri file. `org_id` e `files` sono obbligatori; un eventuale `sub_org_id` deve appartenere all’organizzazione.

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/document/process_documents" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "org_id=$DOCBITS_ORG_ID" \
  -F "files=@invoice.pdf;type=application/pdf"
```

La risposta è un elenco di risultati per file; acquisite ogni `doc_id` restituito e controllate ogni risultato per individuare errori. Un ID restituito identifica il documento inviato; non significa che l’elaborazione o l’esportazione siano terminate. Per i tentativi ripetuti, `X-Idempotency-Key` offre una protezione dai duplicati **best-effort**, non una garanzia exactly-once: il contratto OpenAPI descrive un’implementazione basata su Redis che lascia proseguire le richieste se il controllo non è disponibile. Tracciate gli invii e indagate sugli esiti incerti prima di reinviare.

Per controllare un ID noto senza recuperare l’intera estrazione:

```bash
curl --fail-with-body --get \
  "$DOCBITS_API_BASE_URL/document/status/by-id/$DOC_ID" \
  --data-urlencode "org_id=$DOCBITS_ORG_ID" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Una risposta riuscita abbreviata ha questa struttura; stato e nome del file effettivi dipendono dal documento:

```json
{"success": true, "status": "<status>", "name": "<filename>", "is_locked": false}
```

Un documento assente può restituire `{"success": false, "message": "No record found"}`. Controllate il corpo della risposta oltre allo stato HTTP. Eseguite il polling solo alla frequenza concordata e interrompetelo o richiedete assistenza in caso di errore o timeout. Non impostate il documento su finished come conferma di ricezione.

## Esportazione: ricevere una notifica e recuperare un documento

![Flusso di notifica webhook e recupero del documento](../../.gitbook/assets/api-integration-export-it.png)

**Distinguete i due flussi webhook.** Un webhook di esportazione configurato in DocBits può inviare dati del documento trasformati in JSON durante l’esportazione; non è automaticamente una notifica dello stato finished contenente soltanto l’ID. Può essere eseguito prima dello stato finished finale. Ricevete e confermate subito la richiesta, accodate il lavoro in modo asincrono ed evitate di attendere finished all’interno della richiesta: l’esportazione può richiedere la vostra risposta prima di terminare. Per una notifica dello stato finished contenente un ID, concordate e configurate con DocBits il trigger e il payload specifici. Non presumete che il webhook di esportazione standard abbia tale contratto. L’operazione amministrativa `POST /export-configurations/webhook` è un contratto di configurazione separato; esaminatene schema e autorizzazioni in Swagger prima dell’uso.


La notifica segnala alla vostra integrazione di recuperare il documento. Per un flusso di documenti con stato finished, configurate il webhook concordato e usate l’ID documento fornito nella notifica. La struttura JSON esatta e il comportamento di consegna devono essere confermati per la vostra configurazione; non presumete che la notifica contenga i dati estratti o il file del documento.

1. Ricevete e autenticate la notifica secondo il contratto concordato. Estraete l’ID documento e registratelo insieme all’evento per la diagnosi degli errori.
2. Recuperate il documento usando il suo ID e l’ID dell’organizzazione. Quando costruite le richieste tramite codice, applicate la codifica URL ai valori dei parametri:

   ```bash
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/document/by-id/$DOC_ID" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     -H "X-API-KEY: $DOCBITS_API_KEY"
   ```

3. Esaminate la risposta nello Swagger del vostro ambiente e confrontate i campi di intestazione estratti, le tabelle, il tipo e lo stato del documento con il documento in DocBits. Procedete con l’esportazione solo se lo stato restituito corrisponde allo stato finished previsto; indagate sugli stati inattesi. Mappate i campi richiesti dal sistema ricevente. Controllate il corpo della risposta per individuare errori, incluso `success: false` anche con stato HTTP 200. Una risposta HTTP riuscita, da sola, non dimostra che il trasferimento successivo sia riuscito.
4. Per il file del documento, esaminate `GET /resource/document/{doc_id}/{filename}` in Swagger. Accetta i parametri di query `token`, `org_id` e il parametro facoltativo `download` e restituisce un flusso di file. Questa rotta verifica il token della query con lo stesso validatore usato dall’autenticazione tramite intestazione con chiave API; la sola intestazione `X-API-KEY` non viene letta da questa rotta. Confermate con DocBits le credenziali accettate e il nome esatto del file nel vostro ambiente. Per un test con token e nome file approvati, impostate `DOCBITS_FILE_TOKEN` ed esportate `DOCBITS_FILENAME` come variabile d’ambiente, quindi applicate la codifica URL al componente di percorso prima di costruire l’URL:

   ```bash
   ENCODED_FILENAME=$(python3 -c 'import os, urllib.parse; print(urllib.parse.quote(os.environ["DOCBITS_FILENAME"], safe=""))')
   curl --fail-with-body --get \
     "$DOCBITS_API_BASE_URL/resource/document/$DOC_ID/$ENCODED_FILENAME" \
     --data-urlencode "org_id=$DOCBITS_ORG_ID" \
     --data-urlencode "token=$DOCBITS_FILE_TOKEN" \
     --data-urlencode "download=true" \
     --output downloaded-document
   ```

   Le credenziali nella query possono comparire negli argomenti dei processi client, nei log del proxy, nella cronologia del browser e nel monitoraggio; limitatene l’accesso e oscuratele. Confermate quale file rappresenta il documento originale o elaborato e se sono necessari allegati. L’implementazione può provare percorsi alternativi: verificate il contenuto restituito invece di dedurne la provenienza dal nome richiesto.
5. Trasferite i dati e il file alla destinazione e registrate il risultato associandolo all’ID documento DocBits. Rendete il ricevitore e il trasferimento successivo resistenti alle notifiche duplicate; controllate se la destinazione contiene già il documento prima di ripetere il trasferimento.

Testate l’intero flusso con un documento noto con stato finished. Confrontate ID e valori estratti in DocBits, nel webhook, nella risposta API e nella destinazione. Testate anche un documento assente o non autorizzato, un errore temporaneo della destinazione e una notifica ripetuta. Concordate come individuare e recuperare notifiche mancanti o non riuscite; non presumete una particolare politica di ripetizione di DocBits.

## Importazione: inviare dati di fornitori e ordini di acquisto

![Flusso di importazione e verifica dei dati anagrafici](../../.gitbook/assets/api-integration-import-it.png)

L’importazione dei dati anagrafici accetta CSV come dati di modulo multipart. Il sistema chiamante fornisce i dati; in questo flusso DocBits non li preleva dal sistema sorgente. L’importazione usa l’organizzazione associata alla chiave API autenticata; il parametro facoltativo `sub_org_id` seleziona una sotto-organizzazione, se consentito. In Swagger, cercate `POST /master_data_lookup/import_data` e controllate lo schema e i tipi supportati nel vostro ambiente.

| Campo del modulo | Scopo |
| --- | --- |
| `data_type` | Selezionate `supplier` o `purchase_order`. |
| `file` | File CSV da importare. Lasciate `csv_data` vuoto quando usate un file: un valore `csv_data` non vuoto ha la precedenza. |
| `delimiter` | Separatore CSV: `,` o `;`. Impostatelo in modo che corrisponda al file. |
| `replace_all` | Il valore predefinito è `false`. `true` rimuove i dati esistenti del tipo selezionato prima dell’importazione; per fornitori e ordini di acquisto può interessare i record esistenti dell’organizzazione. Non usatelo per un’importazione incrementale. |
| `on_conflict` | Il valore predefinito è `REPLACE`; `IGNORE` salta i record esistenti dove supportato. Non impedisce l’eliminazione quando `replace_all=true`. Confermate il comportamento nella versione distribuita. |
| `sub_org_id` | Ambito facoltativo della sotto-organizzazione. Confermate con l’amministratore l’ambito previsto e l’accesso. |

Individuate prima i dataset e i campi disponibili. Ad esempio, elencate i dataset e poi esaminate quello dei fornitori:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_types" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_dataset_fields" \
  --data-urlencode "dataset_name=supplier" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Se è prevista una sotto-organizzazione, aggiungete `--data-urlencode "sub_org_id=$DOCBITS_SUB_ORG_ID"` alle richieste GET pertinenti e includete `-F "sub_org_id=$DOCBITS_SUB_ORG_ID"` nell’importazione. Confermate nomi dei dataset, mappatura dei campi e autorizzazioni nel vostro ambiente.

### Progettare il flusso di fornitori e ordini

Definite innanzitutto identificativi stabili e come ogni campo sorgente viene mappato in DocBits. Importate i fornitori prima degli ordini e verificate che il fornitore corrispondente sia presente. Concordate con l’amministratore DocBits come il `supplier_id` dell’ordine identifica il fornitore nella vostra configurazione; non presumete che un identificativo ERP sorgente corrisponda automaticamente. Un piano di mappatura tipico è:

| Valore sorgente | CSV fornitori | CSV ordini di acquisto | Controllo dell’integrazione |
| --- | --- | --- | --- |
| Identificativo fornitore | `supplier_number` | `supplier_id` | Confermate la relazione tra identificativi in DocBits prima di importare gli ordini. |
| Nome fornitore | `supplier_name` | `supplier_name` | Mantenete i nomi coerenti con il fornitore identificato. |
| Identificativo azienda/cliente | `customer_number` | Secondo la mappatura concordata | Mantenete coerente l’ambito di organizzazione e azienda. |
| Identificativo ordine | — | `purchase_order_number` | Usate un valore stabile e ripetetelo per ogni posizione. |
| Identificativo posizione | — | `line_number` | Usate un valore stabile distinto per ogni posizione dell’ordine. |
| Articolo, quantità, unità e prezzo | — | `item_id`, `quantity`, `unit_of_measure`, `unit_price` | Mappate unità e decimali sorgente e verificate l’abbinamento in DocBits. |

Per un caricamento iniziale, testate un piccolo lotto, validate i record e ampliate il caricamento per lotti controllati. Per aggiornamenti ricorrenti, inviate i record modificati con `replace_all=false` e scegliete deliberatamente il comportamento di conflitto. `REPLACE` non è un PATCH parziale: l’importatore assegna i valori mappati dalla riga fornita, quindi i campi omessi possono sovrascrivere valori esistenti con valori vuoti. Per gli aggiornamenti inviate un record completo concordato e testatelo nella versione distribuita. Le posizioni esistenti di un ordine di acquisto omesse da un CSV successivo non vengono eliminate automaticamente da questo importatore; concordate e testate una strategia separata per il ciclo di vita delle posizioni rimosse o chiuse. Evitate `replace_all=true` per un delta: elimina il dataset esistente selezionato prima del caricamento, anche con `IGNORE`.

Iniziate con un piccolo file di test approvato. Ad esempio, salvate il contenuto seguente come `suppliers.csv`, sostituendo i valori fittizi con dati di test adatti:

```csv
customer_number,supplier_number,supplier_name,country_code
TEST-CUSTOMER,SUP-001,Example Supplier,DE
```

Inviatelo con un’importazione incrementale:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=supplier" \
  -F "file=@suppliers.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Per un ordine di acquisto, create un CSV separato, ad esempio `purchase-orders.csv`. Ogni riga rappresenta una posizione dell’ordine. La prima riga di un ordine fornisce i valori di intestazione; ripetete lo stesso numero di ordine e valori di intestazione coerenti per ogni posizione. Questi campi sono illustrativi e non costituiscono una mappatura completa per la produzione:

```csv
purchase_order_number,supplier_id,supplier_name,line_number,item_id,description,quantity,unit_of_measure,unit_price,currency
PO-001,SUP-001,Example Supplier,10,ITEM-001,Example item,2,EA,12.50,EUR
PO-001,SUP-001,Example Supplier,20,ITEM-002,Second item,1,EA,5.00,EUR
```

Inviate questo ordine di acquisto usando:

```bash
curl --fail-with-body --request POST \
  "$DOCBITS_API_BASE_URL/master_data_lookup/import_data" \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  -F "data_type=purchase_order" \
  -F "file=@purchase-orders.csv;type=text/csv" \
  -F "delimiter=," \
  -F "replace_all=false" \
  -F "on_conflict=REPLACE"
```

Consultate il [riferimento dei campi CSV](../importing-supplier-and-purchase-order-data-into-docbits-from-csv-files.md#specifiche-csv-per-ordini-di-acquisto) e ottenete la mappatura completa per la vostra organizzazione, in particolare identificativi dei fornitori, unità, stati e identificativi delle posizioni. Verificate l’intestazione creata e ogni posizione in DocBits prima di automatizzare altre importazioni.

Per un nuovo ordine di acquisto con due posizioni, l’implementazione conta l’intestazione e le due posizioni come tre record inseriti. L’importazione restituisce un indicatore JSON di successo e un messaggio, ad esempio per un nuovo fornitore inserito, `{"success": true, "message": "Record(s) inserted: 1,  updated: 0 successfully"}`; i conteggi sono nel messaggio. Esaminate il corpo della risposta oltre allo stato HTTP, inclusi eventuali indicatori di successo, errori e conteggi di inserimenti/aggiornamenti. Controllate il fornitore o l’ordine di acquisto effettivo e le sue posizioni in DocBits, quindi ripetete un’importazione controllata per verificare il comportamento di conflitto scelto. Conservate gli identificativi sorgente e confrontate i conteggi per poter indagare sui lotti non riusciti o incompleti. Pianificate altre importazioni nell’integrazione del cliente solo dopo aver verificato mappatura e comportamento di aggiornamento.

### Rileggere e riconciliare

Recuperate la prima pagina di fornitori; usate `purchase_order` per esaminare gli ordini. Incrementate `skip` della dimensione della pagina fino a verificare tutte le pagine pertinenti. Usate la stessa organizzazione e, se applicabile, la stessa sotto-organizzazione dell’importazione. Confrontate gli ID stabili e i campi effettivi, non solo il numero di righe. Confermate filtri e struttura della risposta nello Swagger del vostro ambiente; le letture anagrafiche possono essere memorizzate nella cache.

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/get_data" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "skip=0" \
  --data-urlencode "limit=10" \
  -H "X-API-KEY: $DOCBITS_API_KEY"
```

Per un’istantanea CSV, l’operazione seguente scrive la risposta in un file locale; selezionate dataset e separatore appropriati. L’implementazione verificata limita questa esportazione a 100.000 record. Per riconciliazioni più ampie usate `get_data` con paginazione. Controllate contenuto e ambito prima di usarli come prova di riconciliazione:

```bash
curl --fail-with-body --get "$DOCBITS_API_BASE_URL/master_data_lookup/download_csv" \
  --data-urlencode "data_type=supplier" \
  --data-urlencode "delimiter=," \
  -H "X-API-KEY: $DOCBITS_API_KEY" \
  --output suppliers-export.csv
```

## Risoluzione dei problemi

| Sintomo | Controllo |
| --- | --- |
| Errore di autenticazione o accesso | URL di base, ambiente, chiave, organizzazione e autorizzazioni; confermate l’autenticazione dell’operazione in Swagger. |
| Documento non trovato | ID della notifica, organizzazione, ambiente e accesso al documento. |
| CSV rifiutato o rilevata una sola colonna | Codifica del file, nomi delle intestazioni e separatore selezionato. Lasciate `csv_data` vuoto quando inviate un file. |
| Importazione accettata ma dati mancanti o inattesi | Corpo della risposta e conteggi, organizzazione/sotto-organizzazione, mappatura dei campi e impostazione di conflitto; controllate i record in DocBits. |
| Notifica ricevuta ma destinazione vuota | Correlate tramite ID documento; controllate separatamente recupero, mappatura e trasferimento alla destinazione. |

Per l’assistenza, fornite ambiente, operazione, data e ora, identificativo del documento o del lotto e una risposta di errore depurata dai dati sensibili. Non condividete chiavi API o dati sensibili dei documenti non oscurati. L’implementazione dell’integrazione e l’assistenza sono soggette all’ambito di servizi concordato.

## Ambito della verifica

I percorsi e i parametri delle operazioni sono stati verificati rispetto al contratto OpenAPI di produzione pubblicato e all’implementazione. Gli esempi non sono stati eseguiti su un’organizzazione cliente con credenziali reali; validate credenziali, autorizzazioni, comportamento del webhook e selezione dei file nel vostro ambiente di test.

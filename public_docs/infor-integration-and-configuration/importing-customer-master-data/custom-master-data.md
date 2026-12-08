---
description: Configurare un modello di dati anagrafici personalizzati o un endpoint API in DocBits.
---

# Dati anagrafici personalizzati

I dati anagrafici personalizzati (**Custom Master Data**) ti permettono di collegare DocBits a un tuo endpoint API e di usare i dati restituiti come dati anagrafici, ad esempio la tua tabella di fornitori o articoli, accanto ai dati gestiti da DocBits. Prima di iniziare, prepara con il tuo amministratore dell'integrazione l'URL dell'API, i dati di autenticazione e una risposta di esempio.

## Attivare i dati anagrafici personalizzati <a href="#activating-custom-master-data" id="activating-custom-master-data"></a>

I dati anagrafici personalizzati sono un modulo. Per attivarlo, vai a **Impostazioni → Elaborazione Documenti → Modulo → Document Integration** e attiva l'interruttore **Custom Master Data** nella sezione **Document type configuration**.

Per ulteriori informazioni sui moduli, vedi [Modulo](../../administration-and-setup/settings/document-processing/module/README.md).

## Aprire la finestra Custom Master Data

Quando il modulo è attivo, vai a **Impostazioni → Elaborazione Documenti → Ricerca di dati anagrafici**. Nell'elenco dei gruppi di dati anagrafici a sinistra, fai clic sull'icona delle **impostazioni** accanto a **Dati API ERP** per aprire la finestra **Dati anagrafici personalizzati**. L'icona più accanto a **Importato** serve per i caricamenti CSV, non per gli endpoint API.

La finestra elenca le tue tabelle di dati anagrafici personalizzati con **Nome**, **Mode**, **Metodo** e **Tipo Di Corpo** e offre due modi per aggiungerne una nuova:

- **Crea modello**: definisce una preimpostazione riutilizzabile che puoi scegliere quando crei gli endpoint.
- **Creare un punto finale**: collega una tabella di dati anagrafici che DocBits popola dalla tua API.

<figure><img src="../../.gitbook/assets/custom-master-data-dialog-20261207-it.png" alt="Finestra Dati anagrafici personalizzati con i pulsanti Crea modello e Creare un punto finale e l'elenco degli endpoint esistenti"><figcaption><p>La finestra <strong>Dati anagrafici personalizzati</strong> con <strong>Crea modello</strong> e <strong>Creare un punto finale</strong>. I nomi degli endpoint sono valori di esempio.</p></figcaption></figure>

Ogni connessione esistente ha quattro azioni di riga:

* **Edit** apre la configurazione dell'endpoint.
* **Trigger Endpoint** esegue subito la chiamata API invece di attendere la successiva ricerca automatica.
* **Clear data** elimina tutti i record del set di dati, inclusi quelli provenienti da altre fonti, come un caricamento CSV. La configurazione dell'endpoint viene mantenuta, quindi puoi attivarlo di nuovo; fino ad allora le ricerche che usano il set di dati non restituiscono risultati.
* **Delete** rimuove la connessione da DocBits. L'origine dati sul tuo lato non viene modificata.

## Creare un modello

Fai clic su **Crea modello** per definire una preimpostazione che puoi riutilizzare in più endpoint. I modelli si gestiscono nella pagina **Create Preset** (**Impostazioni → Ricerca di dati anagrafici → Create Preset**).

Il primo passaggio è **Select Preset**: scegli se la preimpostazione deve usare il file **ION API** della tua organizzazione oppure **OAUTH2**. Con ION API carichi nella schermata successiva il file JSON ION API dell'organizzazione; con OAUTH2 inserisci le credenziali durante la configurazione della preimpostazione.

<figure><img src="../../.gitbook/assets/native-custom-master-data-preset-it-20261023.png" alt="Pagina Create Preset con il passaggio Select Preset che offre ION API e OAUTH2"><figcaption><p>Create Preset, Select Preset: ION API o OAUTH2</p></figcaption></figure>

Nel passaggio **Configure Preset** assegna alla preimpostazione un nome senza spazi, scegli il tipo di corpo e il metodo della richiesta, quindi inserisci l'URL di base e l'URL della chiamata API. Le altre schede descrivono la chiamata stessa:

- **Params**: parametri di query come coppie chiave/valore.
- **Headers**: campi di intestazione HTTP come coppie chiave/valore.
- **Authorization**: il tipo di autenticazione e i relativi dati JSON; il campo di caricamento accetta un file JSON di autenticazione.
- **Body**: il corpo della richiesta, inviato per i metodi che ne prevedono uno.

Prosegui con **Select Tabledata Path** e **Create Table with Response** come descritto di seguito per un endpoint e concludi con **Done**. La preimpostazione salvata compare poi nel passaggio **Select Preset** della procedura guidata dell'endpoint.

## Creare un endpoint

Fai clic su **Creare un punto finale** per collegare una tabella di dati anagrafici. La procedura guidata ha quattro passaggi.

### Passaggio 1: Select Preset

Scegli il punto di partenza: **Blank** per configurare tutto da te, **ION API** per precompilare l'autenticazione dal file ION API della tua organizzazione, **OAUTH2** per precompilare l'autenticazione OAuth2, oppure uno dei tuoi modelli salvati.

<figure><img src="../../.gitbook/assets/native-custom-master-data-template-it-20261023.png" alt="Pagina Create con il passaggio Select Preset che offre Blank, ION API, OAuth2 e i modelli salvati"><figcaption><p>Create Endpoint, Select Preset: Blank, ION API, OAuth2 o un modello salvato</p></figcaption></figure>

### Passaggio 2: Configure API Endpoint

Inserisci un **Endpoint Name** senza spazi; questo nome diventa il nome della tua tabella di dati anagrafici.

Attiva **Dynamic Lookup Population Based on Document Fields** se la ricerca deve dipendere dal documento in elaborazione. DocBits compila quindi i segnaposto nella chiamata API (nell'URL, nei parametri di query o nelle intestazioni) con valori presi dal documento corrente, così la chiamata può restituire dati pertinenti a quel documento.

Seleziona il **Body Type** e il **Method** della chiamata e inserisci il **Base URL**. Le schede sottostanti descrivono la chiamata:

- **Params**: parametri di query come coppie chiave/valore; con la compilazione dinamica i valori possono provenire dai campi del documento.
- **Headers**: campi di intestazione HTTP come coppie chiave/valore, aggiunti con **Add New**.
- **Authorization**: il tipo di autenticazione e i relativi dati JSON. I tipi disponibili dipendono dalla preimpostazione selezionata.
- **Body**: il corpo della richiesta per i metodi che ne inviano uno. **Beautify** formatta il JSON per una lettura più facile.

Usa **Continue** per proseguire; **Back** torna al passaggio precedente senza perdere i dati inseriti.

### Passaggio 3: Select Tabledata Path

Inserisci il **JSON path**, in notazione a punti, del campo della risposta API che contiene i dati della tabella. La pagina mostra la risposta API accanto ai dati estratti, così puoi verificare se il percorso seleziona le voci corrette. Per ulteriori informazioni sulla notazione a punti, vedi [Writing JSONPath expressions](https://docs.hevodata.com/sources/engg-analytics/streaming/rest-api/writing-jsonpath-expressions/).

### Passaggio 4: Create Table with Response

Associa i valori della risposta alle colonne che desideri creare: inserisci un nome per la colonna e il valore corrispondente della risposta, quindi fai clic su **Add**. Usa **Test Extraction** per verificare che DocBits legga i valori attesi prima di salvare.

Infine, fai clic su **Done** per creare e popolare la nuova tabella di dati anagrafici.

Per aiuto nel trovare e usare i dati anagrafici dopo la configurazione, vedi [Ricerca di dati anagrafici](../../administration-and-setup/settings/document-processing/master-data-lookup.md).

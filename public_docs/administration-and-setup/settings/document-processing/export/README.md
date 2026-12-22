# Esportazione

Per la configurazione specifica per l'ERP e i controlli di accettazione, vedi [Infor LN Integration](../../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md) e [Infor CSD Integration](../../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md). Queste esportazioni di documenti sono separate dalla [Supplier Portal export](../../supplier-setting/README.md).

Le esportazioni inviano i documenti approvati e i loro dati estratti a un sistema di destinazione: il tuo ERP, un archivio come Infor IDM, un file server o qualsiasi sistema che accetti un Webhook. Qui definisci una o più configurazioni di esportazione per tipo di documento. Quale configurazione viene eseguita per un documento dipende dal suo tipo di documento e, facoltativamente, dalla sua sotto-organizzazione.

## Dove trovarlo

**Settings → Document Processing → Export** (gruppo **Document Processing** della barra laterale).

<figure><img src="../../../../.gitbook/assets/s150-export_settings_menu_access-it.png" alt="The Export entry in the Document Processing group of the settings sidebar"><figcaption><p>Apri le configurazioni di esportazione dal gruppo Document Processing in Settings.</p></figcaption></figure>

## L'elenco delle esportazioni

La pagina Export mostra tutte le esportazioni configurate e se sono attive. Ogni riga mostra:

* **Status indicator**: verde significa che l'esportazione è attiva, rosso che è disattivata.
* **Name**: il nome della configurazione di esportazione.
* **Document Type**: il tipo di documento per cui è configurata l'esportazione.
* **Sub-Organization**: impostata se l'esportazione è limitata a una sotto-organizzazione.
* **Export Method**: dove viene inviato il documento (ad esempio Infor, IDM, SFTP).
* **Actions**: modifica, elimina, oppure attiva/disattiva la configurazione.

### Regole per le esportazioni attive

Per ogni tipo di documento all'interno di un'organizzazione o sotto-organizzazione:

* Puoi avere **una sola esportazione Infor attiva**.
* Puoi avere **una sola esportazione non Infor attiva** (ad esempio Webhook o SFTP).

Puoi avere contemporaneamente un'esportazione Infor attiva e un'esportazione non Infor attiva per lo stesso tipo di documento. Puoi anche configurare esportazioni diverse per sotto-organizzazioni diverse, ad esempio un'esportazione Infor per la Sub-Org A e un'altra per la Sub-Org B.

## Creare una nuova esportazione

1. Seleziona **New**.
2. Seleziona il **Export Type** (vedi la tabella sotto).
3. Compila i campi comuni e i campi specifici del tipo di esportazione.
4. Salva la configurazione.

<figure><img src="../../../../.gitbook/assets/s150-export_create_new_button-it.png" alt="The New export configuration form with its basic information"><figcaption><p>Il modulo per una nuova configurazione di esportazione.</p></figcaption></figure>

## Quale tipo di esportazione mi serve?

| Tipo di esportazione | Usalo quando |
| --- | --- |
| **Webhook** | Un tuo sistema accetta documenti tramite un URL HTTP. |
| **SFTP** | Consegni file a un server SFTP, eventualmente trasformati con un file XSLT. |
| **SMB** | Consegni file a una condivisione di rete Windows, eventualmente trasformati con un file di mappatura JPL. |
| **Infor Export to SFTP** | Invii l'output della mappatura Infor (IDM e BOD) a una cartella SFTP. |
| **Infor IDM** | Archivi documenti in Infor IDM. |
| **Infor ION** | Invii documenti a Infor tramite ION come BOD. |
| **Infor IDM + ION BOD** | Archivi in IDM e invii un BOD tramite ION in un'unica configurazione. |
| **Infor IDM + LN** | Archivi in IDM e registri in Infor ERP (LN) per CloudSuite. |
| **Infor IDM + M3** | Archivi in IDM e registri in Infor M3 per CloudSuite. |
| **Infor IDM + M3 (toml)** | Come sopra, ma la mappatura M3 è un file TOML (ad esempio creato con il rule manager). |

## Campi comuni

Questi campi esistono in ogni tipo di esportazione:

| Campo | Descrizione |
| --- | --- |
| **Title** | Nome della configurazione di esportazione, mostrato nell'elenco delle esportazioni. |
| **Sub-Organization** (facoltativo) | Se vuoto, l'esportazione vale per l'organizzazione principale. Se selezionato, vale solo per quella sotto-organizzazione. |
| **Document Type** | Il tipo di documento a cui si applica questa esportazione. |

## Campi per tipo di esportazione

### Webhook

<figure><img src="../../../../.gitbook/assets/prior-t006-it.png" alt="Webhook export configuration"><figcaption><p>Configurazione di esportazione Webhook</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **Export URL** | L'URL di destinazione a cui viene inviato il documento. |

### SFTP

<figure><img src="../../../../.gitbook/assets/prior-t007-it.png" alt="SFTP export configuration"><figcaption><p>Configurazione di esportazione SFTP</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **Username** | Nome utente per il server SFTP. |
| **Password** | Password dell'account SFTP. L'account deve avere accesso in scrittura alla cartella. |
| **Server URL** | Nome host o indirizzo IP del server SFTP. |
| **Port** | Porta del server SFTP. |
| **Folder** | Percorso sul server in cui vengono caricati i documenti (ad esempio `/incoming/invoices/`). La cartella deve esistere ed essere scrivibile. |
| **XSLT File (optional)** | Trasforma il formato di esportazione predefinito di DocBits. Usalo solo se il sistema ricevente richiede una struttura diversa. Lascialo vuoto se il formato predefinito è sufficiente. |

**Impostazioni avanzate**

| Impostazione | Descrizione |
| --- | --- |
| **Filename Export Mode** | Se il file esportato mantiene il nome file originale o viene rinominato con l'ID documento DocBits. |
| **Include Document History** | Se abilitato, il file esportato include la cronologia del documento, basata sui log disponibili nella Dashboard. |

<figure><img src="../../../../.gitbook/assets/prior-u016-it.png" alt="Advanced SFTP export options"><figcaption><p>Opzioni avanzate di esportazione SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../../.gitbook/assets/prior-u017-it.png" alt="Infor Export to SFTP configuration"><figcaption><p>Configurazione di Infor Export to SFTP</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Percorso sul server in cui vengono caricati i documenti (ad esempio `/incoming/invoices/`). La cartella deve esistere ed essere scrivibile. |

### SMB

<figure><img src="../../../../.gitbook/assets/prior-u018-it.png" alt="SMB export configuration"><figcaption><p>Configurazione di esportazione SMB</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **Username** | Nome utente per la condivisione SMB. |
| **Password** | Password per l'autenticazione SMB. |
| **Server URL** | Indirizzo del server SMB. |
| **Port** | Porta della condivisione SMB. |
| **Folder** | Percorso della cartella all'interno della condivisione in cui vengono salvati i documenti (ad esempio `/incoming/invoices/`). La cartella deve esistere ed essere scrivibile. |
| **JPL Mapping File (optional)** | Trasforma i dati esportati prima che vengano scritti sulla condivisione. Usalo solo se i dati devono corrispondere a una formattazione esterna o alle aspettative del sistema. Lascialo vuoto se non serve alcuna trasformazione. |

### Infor IDM

<figure><img src="../../../../.gitbook/assets/prior-u019-it.png" alt="Infor IDM export configuration"><figcaption><p>Configurazione di esportazione Infor IDM</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor ION

<figure><img src="../../../../.gitbook/assets/prior-u020-it.png" alt="Infor ION export configuration"><figcaption><p>Configurazione di esportazione Infor ION</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor IDM + ION BOD

<figure><img src="../../../../.gitbook/assets/prior-u021-it.png" alt="Infor IDM + ION BOD export configuration"><figcaption><p>Configurazione di esportazione Infor IDM + ION BOD</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [BOD Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u022-it.png" alt="Infor IDM + LN export configuration"><figcaption><p>Configurazione di esportazione Infor IDM + LN</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [LN Mapping Example](../../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../../.gitbook/assets/prior-u023-it.png" alt="Infor IDM + M3 export configuration"><figcaption><p>Configurazione di esportazione Infor IDM + M3</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [M3 Mapping Example](../../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

Per la struttura di mappatura, la configurazione e la verifica, vedi [Esportazione M3 con una mappatura TOML](../../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md).

<figure><img src="../../../../.gitbook/assets/prior-u024-it.png" alt="Infor IDM + M3 export configuration with TOML"><figcaption><p>Configurazione di esportazione Infor IDM + M3 con TOML</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [IDM Mapping Guide](../../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Seleziona un file di mappatura dal file manager, oppure usa l'opzione **Select TOML** per usare un file TOML creato con il rule manager. Vedi la [Rule Manager Guide](../rule-manager/). |

## Video tutorial: configurare e testare un'esportazione ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.mp4" %}
Configura e testa un'esportazione ERP
{% endembed %}

[Guarda con sottotitoli e navigazione per capitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/en.html)

Il video utilizza una configurazione di test dedicata con fatture sintetiche e un destinatario di prova che non effettua registrazioni in un ERP di produzione. Alcune etichette native del prodotto possono rimanere in un'altra lingua; gli ID tecnici dei campi sono conservati.

### Passaggi mostrati nel video

1. Nella configurazione di esportazione, controlla il tipo di documento, l'organizzazione e il tipo di esportazione. L'esempio usa un'esportazione API generica nel cloud. Le credenziali (JSON) e la mappatura dei campi TOML sono file separati.
2. Carica il file di mappatura TOML corretto e salva la configurazione. Riaprila per confermare che la modifica sia stata salvata.
3. Torna alla fattura con l'esportazione non riuscita e riavvia l'esportazione una sola volta. Attendi la fine dell'elaborazione; la sola accettazione della richiesta non dimostra che il trasferimento sia riuscito.
4. Verifica che DocBits mostri la fattura come completata e che la ricevuta del destinatario corrisponda alla fattura (numero di fattura, fornitore, importo, valuta).

<figure><img src="../../../../.gitbook/assets/admin-configuration-it-recovery-export-v1.png" alt="Export configuration scoped to the training document type"><figcaption><p>Configurazione di esportazione limitata al tipo di documento di formazione.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-receipt-it-recovery-export-v1.png" alt="Receipt at the test receiver; no ERP posting"><figcaption><p>Ricevuta presso il destinatario di test. Una ricevuta conferma il trasferimento, non una registrazione nell'ERP.</p></figcaption></figure>

{% hint style="info" %}
Nel video, il numero di fattura inviato al destinatario proviene dal campo DocBits `invoice_id`. Il test copre solo i dati di intestazione. Le righe di fattura e le registrazioni nell'ERP richiedono controlli aziendali propri per ogni progetto. Nei progetti reali, il sistema di destinazione, i permessi e la sotto-organizzazione devono corrispondere al processo previsto.
{% endhint %}

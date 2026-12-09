# Esportazione

Le esportazioni inviano i documenti approvati e i loro dati estratti a un sistema di destinazione: il tuo ERP, un archivio come Infor IDM, un file server o qualsiasi sistema che accetti un webhook. Qui definisci una o più configurazioni di esportazione per tipo di documento. Quale configurazione viene eseguita per un documento dipende dal suo tipo di documento e, facoltativamente, dalla sua sotto-organizzazione.

## Dove trovarlo

**Impostazioni** → **Elaborazione documenti** → **Esportazione** (gruppo **Elaborazione documenti** della barra laterale).

<figure><img src="../../../.gitbook/assets/s150-export_settings_menu_access-it.png" alt="Accesso alla configurazione delle esportazioni dalle impostazioni."><figcaption><p>Accesso alla configurazione delle esportazioni dalle impostazioni.</p></figcaption></figure>

## L'elenco delle esportazioni

La pagina Esportazione mostra tutte le esportazioni configurate e se sono attive. Ogni riga mostra:

* **Indicatore di stato**: verde significa che l'esportazione è attiva, rosso che è disattivata.
* **Nome**: il nome della configurazione di esportazione.
* **Tipo di documento**: il tipo di documento per cui è configurata l'esportazione.
* **Sotto-organizzazione**: indicata se l'esportazione è limitata a una sotto-organizzazione.
* **Metodo di esportazione**: dove viene inviato il documento (ad esempio Infor, IDM, SFTP).
* **Azioni**: modificare, eliminare, oppure attivare/disattivare la configurazione.

### Regole per le esportazioni attive

Per ogni tipo di documento all'interno di un'organizzazione o sotto-organizzazione:

* Puoi avere **una sola esportazione Infor attiva**.
* Puoi avere **una sola esportazione non Infor attiva** (ad esempio Webhook o SFTP).

Puoi avere contemporaneamente un'esportazione Infor attiva e un'esportazione non Infor attiva per lo stesso tipo di documento. Puoi anche configurare esportazioni diverse per sotto-organizzazioni diverse, ad esempio un'esportazione Infor per la Sotto-Org A e un'altra per la Sotto-Org B.

## Attivazione dalla schermata di modifica

Una configurazione esistente ha un interruttore **Attivo** nel piè di pagina della schermata di modifica, accanto a **Salva**.

1. Aprite la configurazione in modifica (**Modifica**).
2. Portate l'interruttore **Attivo** nello stato desiderato e selezionate **Salva**.

DocBits attiva o disattiva quindi la configurazione con lo stesso controllo usato dall'elenco: se per lo stesso tipo di documento è già attiva un'altra configurazione, l'attivazione viene rifiutata. Salvare il modulo non modifica più da solo lo stato memorizzato; l'interruttore nel piè di pagina e lo stato mostrato nell'elenco coincidono sempre.

<figure><img src="../../../.gitbook/assets/core2163-export-edit-active-toggle-it.png" alt="Schermata di modifica di una configurazione di esportazione con l'interruttore Attivo nel piè di pagina tra Annulla e Salva"><figcaption><p>L'interruttore Attivo accanto a Salva nella schermata di modifica della configurazione di esportazione.</p></figcaption></figure>

## Creare una nuova esportazione

1. Seleziona **Nuovo**.
2. Seleziona il **Tipo di esportazione** (vedi la tabella sotto).
3. Compila i campi comuni e i campi specifici del tipo di esportazione.
4. Salva la configurazione.

<figure><img src="../../../.gitbook/assets/s150-export_create_new_button-it.png" alt="Bozza non salvata di una configurazione di esportazione."><figcaption><p>Bozza non salvata di una configurazione di esportazione.</p></figcaption></figure>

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

<figure><img src="../../../.gitbook/assets/prior-t006-it.png" alt="Bozza di configurazione dell’esportazione tramite Webhook."><figcaption><p>Bozza di configurazione dell’esportazione tramite Webhook.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **Export URL** | L'URL di destinazione a cui viene inviato il documento. |

### SFTP

<figure><img src="../../../.gitbook/assets/prior-t007-it.png" alt="Bozza di configurazione dell’esportazione tramite SFTP."><figcaption><p>Bozza di configurazione dell’esportazione tramite SFTP.</p></figcaption></figure>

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
| **Include Document History** | Se attivo, il file esportato include la cronologia del documento, basata sui log disponibili nella dashboard. |

<figure><img src="../../../.gitbook/assets/prior-u016-it.png" alt="Opzioni avanzate non salvate dell’esportazione SFTP."><figcaption><p>Opzioni avanzate non salvate dell’esportazione SFTP.</p></figcaption></figure>

### Infor Export to SFTP

<figure><img src="../../../.gitbook/assets/prior-u017-it.png" alt="Bozza di esportazione tramite Infor SFTP."><figcaption><p>Bozza di esportazione tramite Infor SFTP.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Folder** | Percorso sul server in cui vengono caricati i documenti (ad esempio `/incoming/invoices/`). La cartella deve esistere ed essere scrivibile. |

### SMB

<figure><img src="../../../.gitbook/assets/prior-u018-it.png" alt="Bozza di esportazione tramite SMB; mantenere il protocollo previsto. L’etichetta PMI indica qui il protocollo SMB ed è una traduzione errata."><figcaption><p>Bozza di esportazione tramite SMB; mantenere il protocollo previsto. L’etichetta PMI indica qui il protocollo SMB ed è una traduzione errata.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **Username** | Nome utente per la condivisione SMB. |
| **Password** | Password per l'autenticazione SMB. |
| **Server URL** | Indirizzo del server SMB. |
| **Port** | Porta della condivisione SMB. |
| **Folder** | Percorso della cartella all'interno della condivisione in cui vengono salvati i documenti (ad esempio `/incoming/invoices/`). La cartella deve esistere ed essere scrivibile. |
| **JPL Mapping File (optional)** | Trasforma i dati esportati prima che vengano scritti sulla condivisione. Usalo solo se i dati devono corrispondere a una formattazione esterna o alle aspettative del sistema. Lascialo vuoto se non serve alcuna trasformazione. |

### Infor IDM

<figure><img src="../../../.gitbook/assets/prior-u019-it.png" alt="Bozza di esportazione verso Infor IDM. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor ION

<figure><img src="../../../.gitbook/assets/prior-u020-it.png" alt="Bozza di esportazione verso Infor ION. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor ION. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor IDM + ION BOD

<figure><img src="../../../.gitbook/assets/prior-u021-it.png" alt="Bozza di esportazione verso Infor IDM ION BOD. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM ION BOD. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **BOD Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura BOD](../../../infor-integration-and-configuration/exporting-to-infor/creating-a-bod-mapping-file.md). |
| **Cloud / On-Prem toggle** | Cloud: selezionalo per Infor CloudSuite. On-Prem: selezionalo se Infor è self-hosted. |

### Infor IDM + LN (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u022-it.png" alt="Bozza di esportazione verso Infor IDM LN. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM LN. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **LN Mapping File** | Seleziona un file di mappatura dal file manager. Vedi l'[Esempio di mappatura LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/example-export-ln/). |

### Infor IDM + M3 (CloudSuite)

<figure><img src="../../../.gitbook/assets/prior-u023-it.png" alt="Bozza di esportazione verso Infor IDM M3. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM M3. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 Mapping File** | Seleziona un file di mappatura dal file manager. Vedi l'[Esempio di mappatura M3](../../../infor-integration-and-configuration/exporting-to-infor/m3/example-export-m3.md). |

### Infor IDM + M3 (toml) (CloudSuite)

[Esportare in M3 con una mappatura TOML](../../../infor-integration-and-configuration/exporting-to-infor/m3/toml-mapping.md)

<figure><img src="../../../.gitbook/assets/prior-u024-it.png" alt="Bozza di esportazione verso Infor IDM M3 con TOML. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM M3 con TOML. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

| Campo | Descrizione |
| --- | --- |
| **ION Mapping File** | Seleziona un file di mappatura dal file manager. |
| **IDM Mapping File** | Seleziona un file di mappatura dal file manager. Vedi la [Guida alla mappatura IDM](../../../infor-integration-and-configuration/exporting-to-infor/creating-an-idm-mapping-file.md). |
| **M3 toml Mapping File** | Seleziona un file di mappatura dal file manager, oppure usa l'opzione **Select TOML** per usare un file TOML creato con il rule manager. Vedi la [Guida al Rule Manager](rule-manager/README.md). |

## Video tutorial: configurare e testare l'esportazione verso l'ERP

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/it.mp4" %}
Configurare e testare l'esportazione verso l'ERP
{% endembed %}

[Guarda con sottotitoli e capitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/erp-export-admin/v1/it.html)

Il video usa una configurazione di test dedicata con fatture sintetiche e un destinatario di prova che non effettua registrazioni in un ERP di produzione. Alcune etichette native del prodotto possono rimanere in un'altra lingua; gli identificatori tecnici dei campi sono conservati.

### Passaggi mostrati nel video

1. Nella configurazione di esportazione, controlla il tipo di documento, l'organizzazione e il tipo di esportazione. L'esempio usa un'esportazione API generica nel cloud. Le credenziali (JSON) e la mappatura dei campi TOML sono file separati.
2. Carica il file di mappatura TOML corretto e salva la configurazione. Riaprila per verificare che la modifica sia stata salvata.
3. Torna alla fattura con l'esportazione non riuscita e riavvia l'esportazione una sola volta. Attendi la fine dell'elaborazione; la sola accettazione della richiesta non dimostra che la trasmissione sia riuscita.
4. Verifica che DocBits mostri la fattura come completata e che la ricevuta del destinatario corrisponda alla fattura (numero di fattura, fornitore, importo, valuta).

<figure><img src="../../../.gitbook/assets/admin-configuration-it-recovery-export-v1.png" alt="Configurazione di esportazione limitata al tipo di documento di formazione"><figcaption><p>Configurazione di esportazione limitata al tipo di documento di formazione.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/admin-receipt-it-recovery-export-v1.png" alt="Ricezione presso il destinatario di test; nessuna registrazione nell'ERP"><figcaption><p>Ricevuta presso il destinatario di test. Una ricevuta conferma la trasmissione, non una registrazione nell'ERP.</p></figcaption></figure>

{% hint style="info" %}
Nel video, il numero di fattura inviato al destinatario deriva dal campo DocBits `invoice_id`. Il test riguarda solo i dati di intestazione. Le righe di fattura e le registrazioni nell'ERP richiedono verifiche aziendali separate per ogni progetto. Nei progetti reali, il sistema di destinazione, le autorizzazioni e la sotto-organizzazione devono corrispondere al processo previsto.
{% endhint %}

## Fatture per Infor LN e CSD

Consultare le guide [Infor LN](../../../infor-integration-and-configuration/exporting-to-infor/ln/README.md), [Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) e la [checklist](../../../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md). Usare interfaccia e mapping concordati per l’ERP destinatario.

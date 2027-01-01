# Impostazioni

[Configurazione e collaudo](../../practice/implementation.md) · [Automazione dei Test delle Fatture con DocBits](../../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md)

[Infor LN](../../practice/erp-ln.md) · [Infor M3](../../practice/erp-m3.md) · [Infor CSD](../../practice/erp-csd.md) · [SAP](../../practice/erp-sap.md)

Verifica ogni giorno importazioni ed esportazioni in sospeso. Ogni settimana raggruppa gli errori per origine e regola. Ogni mese controlla i permessi dei gruppi e le deleghe. Registra organizzazione, valore iniziale ed effetto previsto di ogni modifica.

[Cosa vuoi fare in DocBits?](../../practice/README.md) · [Assistente impostazioni](settings-assistant/README.md) · [50 casi pratici per attività](../../practice/50-cases.md)

Serve aiuto su un'impostazione? Chiedi al [Settings Assistant](settings-assistant/README.md).

## Video tutorial: panoramica delle Impostazioni e dei moduli

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/it.mp4" %}
Panoramica delle Impostazioni e dei moduli in DocBits
{% endembed %}

Il video mostra i cinque gruppi della panoramica delle Impostazioni, la ricerca e i collegamenti rapidi, e cosa controllano le tre pagine dei moduli.

<figure><img src="../../.gitbook/assets/site-extra-settings-overview-it.png" alt="Panoramica delle Impostazioni con i cinque gruppi, il campo di ricerca e i collegamenti rapidi"><figcaption><p>La panoramica delle Impostazioni con i cinque gruppi e i collegamenti rapidi.</p></figcaption></figure>

Le **Impostazioni** sono il punto in cui gli amministratori configurano DocBits per la propria organizzazione: chi può lavorarci, come i documenti vengono importati, elaborati ed esportati, quali messaggi vengono inviati e come DocBits si collega ad altri sistemi. Le Impostazioni sono destinate agli amministratori. Una modifica ha effetto sui documenti in lavorazione e sugli altri utenti non appena viene salvata, quindi prova le nuove configurazioni prima in un'organizzazione di test.

## Da dove comincio?

| Voglio... | Apri Settings → | Pagina |
|---|---|---|
| Cambiare ragione sociale, indirizzo o identificativi legali | Organization & Access → Company Information | [Company Information](global-settings/company-information/README.md) |
| Aggiungere un utente o cambiare un ruolo | Organization & Access → Users | [Users](global-settings/groups-users-and-permissions/users/README.md) |
| Limitare chi vede quali documenti | Organization & Access → Groups and Permissions | [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md) |
| Dare all'app i colori della mia azienda | Organization & Access → Appearance | [Appearance](appearance.md) |
| Configurare un nuovo tipo di documento (campi, tabelle, script) | Document Processing → Document Types | [Document Types](global-settings/document-types/README.md) |
| Ricevere documenti via email, FTP o caricamento | Document Processing → Import | [Import](document-processing/import/README.md) |
| Inviare i documenti elaborati all'ERP | Document Processing → Export | [Export](document-processing/export/README.md) |
| Ottenere una chiave API o configurare il Single Sign-On | System & Administration → Integration & SSO | [Integration](global-settings/integration/README.md) |
| Collegare Infor ION o Vertex Tax | Sistema e amministrazione → Integrazioni di terze parti | [Integrazioni di terze parti](third-party-integrations.md) |
| Cambiare chi riceve gli avvisi email | Communication & Notifications → Email Notification | [Email Notification](global-settings/email-notification/README.md) |

Usa il campo di ricerca in alto nella panoramica delle Impostazioni per trovare qualsiasi pagina per nome; i collegamenti rapidi portano alle pagine usate più spesso.

## I cinque gruppi

Il menu a sinistra e la panoramica raggruppano le pagine per scopo. Alcune pagine hanno sottopagine, ad esempio Document Types contiene Classification and Extraction e OCR Settings.

## 1. Organizzazione e accesso

Gestisci il profilo aziendale e controlla chi può accedere a cosa.

* **Company Information**: ragione sociale, indirizzo, partita IVA e altri identificativi legali. Vedi [Company Information](global-settings/company-information/README.md).
* **Users**: aggiungi, modifica o disattiva account utente e assegna ruoli (Admin, System Admin). Vedi [Users](global-settings/groups-users-and-permissions/users/README.md).
* **Sub-Organizations**: crea e gestisci sub-organizzazioni per configurazioni multi-società. Vedi [Sub-Organizations](global-settings/groups-users-and-permissions/sub-organizations/README.md).
* **Groups and Permissions**: definisci gruppi di utenti e configura permessi granulari per ogni gruppo. Vedi [Groups and Permissions](global-settings/groups-users-and-permissions/groups-and-permissions/README.md).
* **Subscription Plan**: il tuo piano, le app incluse e il tuo utilizzo. Vedi [Subscription Plan](global-settings/subscription-plan/README.md).
* **Infrastructure**: i componenti di DocBits e la regione in cui opera la tua organizzazione. Vedi [Infrastructure](infrastructure.md).
* **Appearance**: colori, raggio degli angoli, densità e carattere dell'organizzazione; l'intera app segue questo tema in modalità chiara e scura. Vedi [Appearance](appearance.md).

## 2. Elaborazione dei documenti

Configura come i documenti vengono importati, elaborati ed esportati.

* **Documents Expiry**: imposta regole di eliminazione automatica dei documenti (ad esempio eliminazione dopo 48 ore o 1 settimana). Vedi [Documents Expiry](document-processing/documents-expiry.md).
* **Document Types**: definisci e configura i tipi di documento elaborati da DocBits (Invoices, Orders, Delivery Notes e così via), inclusi campi, colonne di tabella e script. Vedi [Document Types](global-settings/document-types/README.md).
  * **Classification and Extraction**: separazione dei documenti, formato degli importi, metodi di estrazione tabelle, regole di classificazione e modelli AI. Vedi [Classification and Extraction](document-processing/classification-and-extraction/README.md).
  * **OCR Settings**: soglie di qualità OCR, uso di E-Text, versione di AI OCR e comportamento dell'estrazione tabelle. Vedi [OCR Settings](document-processing/ocr-settings.md).
* **Import**: come i documenti entrano in DocBits, via email (IMAP/Office 365), FTP o caricamento di file, inclusi tipi di file e limiti di pagina. Vedi [Import](document-processing/import/README.md).
* **Lookup Master Data**: come i dati estratti vengono validati rispetto ai dati anagrafici del tuo ERP (ad esempio conti fornitori e ordini di acquisto). Vedi [Master Data Lookup](document-processing/master-data-lookup.md).
  * **List of Values**: elenchi di valori predefiniti usati nei menu a discesa e nella validazione dei dati. Vedi [List of Values](document-processing/list-of-values.md).
  * **Rule Management**: regole di risoluzione dei conflitti per la riconciliazione fattura-ordine, incluse tolleranze e flussi di approvazione. Vedi [Rule Manager](document-processing/rule-manager/README.md).
* **E-Documents**: regole di validazione, instradamento delle notifiche e mappatura dei codici fiscali per le fatture elettroniche. Vedi [E-Documents](document-processing/e-documents/README.md).
* **Export**: come e dove vengono inviati i documenti elaborati, tramite Webhook, SFTP, SMB o le integrazioni Infor (IDM, ION, M3). Qui si configurano le destinazioni Infor ERP / SAP. Vedi [Export](document-processing/export/README.md).
* **Due Date Calculation**: come vengono calcolate le scadenze delle fatture e degli sconti. Vedi [Due Date Calculation](document-processing/due-date-calculation.md).
* **Module**: attiva o disattiva funzioni opzionali come PO Dashboard, Auto Accounting, Supplier Portal, Workflow Builder e QR-Code Extraction. Vedi [Module](document-processing/module/README.md).
* **Decision Trees**: logica decisionale basata su regole costruita con un designer visuale, con più policy (Unique, First, Priority, Collect e altre). Vedi [Decision Trees](document-processing/decision-trees/README.md).

## 3. Comunicazione e notifiche

Controlla come DocBits comunica con gli utenti.

* **Email Notification**: avvisi email per eventi di elaborazione dei documenti e cambi di stato. Vedi [Email Notification](global-settings/email-notification/README.md).
* **Email Templates**: modelli email riutilizzabili per le notifiche, organizzati per tipo di documento. Vedi [E-Mail templates](global-settings/e-mail-templates.md).

## 4. Sistema e amministrazione

Gestisci le integrazioni, monitora l'attività del sistema e mantieni la sicurezza.

* **Integration & SSO**: chiavi API per le integrazioni esterne e Single Sign-On con provider di identità. Vedi [Integration](global-settings/integration/README.md).
* **[Integrazioni di terze parti](third-party-integrations.md)** – Configura le connessioni a Infor ION e Vertex Tax e scegli quali dati Infor può leggere DocBits.
* **Watchdog**: import automatico dei documenti da directory locali. Vedi [Watchdog](../setup/watchdog/README.md).
* **Dashboard**: comportamento della dashboard, come filtri, impostazioni di export, permessi sulle azioni e visualizzazione degli stati. Vedi [Dashboard](global-settings/dashboard/README.md).
* **Activity & Audit**: eventi di sistema e tracce di audit di accessi e modifiche nella tua organizzazione. Vedi [Access Audit](log-settings/access-audit.md) e [Analytics](log-settings/analytics.md).
* **System Licenses**: informazioni sulle licenze API e sul loro utilizzo. Vedi [System Licenses](api-licenses.md).
  * **Cache Management**: intervalli automatici (TTL) per svuotare le cache. Vedi [Cache Management](cache-management.md).
  * **Fulltext Search Settings**: ricerca full-text su documenti e dati (richiede il modulo Fulltext Search). Vedi [Fulltext Search Settings](log-settings/fulltext-search-settings.md).

## 5. Impostazioni fornitori

Configura il Supplier Portal e i flussi di lavoro legati ai fornitori. Vedi [Supplier Settings](supplier-setting/README.md).

* **Supplier General Settings**: campi di invito, stati del flusso (Not Invited, Open, Pending Registration, Approved, Rejected) e impostazioni di approvazione.
* **Email Templates**: modelli email per la comunicazione con i fornitori.
* **Supplier Layout**: layout e aspetto del Supplier Portal.
* **Export Configuration**: come i dati dei fornitori vengono esportati verso sistemi esterni.
* **Supplier Group**: gruppi che classificano i fornitori.
* **User and Supplier Group Mapping**: collega utenti interni a gruppi di fornitori per controllare visibilità e accesso.

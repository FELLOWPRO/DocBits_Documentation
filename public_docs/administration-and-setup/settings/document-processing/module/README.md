# Modulo

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-it.png" alt="Moduli per ordini e finanze. L’opzione con il testo «ordine di pagamento» riguarda il confronto con l’ordine di acquisto (PO). Nessuna opzione è stata modificata."><figcaption><p>Moduli per ordini e finanze. L’opzione con il testo «ordine di pagamento» riguarda il confronto con l’ordine di acquisto (PO). Nessuna opzione è stata modificata.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-it.png" alt="Moduli di integrazione dei documenti, inclusi i dati anagrafici personalizzati e DocBits Operator. Nessun modulo è stato attivato durante la cattura."><figcaption><p>Moduli di integrazione dei documenti, inclusi i dati anagrafici personalizzati e DocBits Operator. Nessun modulo è stato attivato durante la cattura.</p></figcaption></figure>

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/module-dashboards-card-en-20261109.png" alt="La scheda Dashboards di Settings → Document Processing → Module → Dashboards &amp; Analytics: gli interruttori Advance Shipment Dashboard, Invoice Dashboard con il suo Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log e Touchless Intelligence e, sotto l'ultimo interruttore, i quattro campi del report Touchless."><figcaption><p>La scheda Dashboards con gli interruttori e i campi del report Touchless.</p></figcaption></figure>
<!-- English source image: module-dashboards-card-en-20261109.png -->

I moduli sono funzioni opzionali che attivi o disattivi per la tua organizzazione. Attivare un modulo rende disponibile la sua funzione agli utenti; alcuni moduli richiedono anche ulteriore configurazione o un abbonamento aggiuntivo, come indicato di seguito.

Aprili in **Settings → Document Processing → Module** (gruppo **Document Processing** della barra laterale). I moduli sono distribuiti su tre pagine: **Order & Finance**, **Dashboards & Analytics** e **Document Integration**. Quando un modulo ha una propria guida, è collegata nelle tabelle.

## Ordine di acquisto

Impostazioni per PO Matching e validazione.

| Impostazione | Descrizione |
|---------|-------------|
| **Auto Export if PO matched 100%** | Esporta automaticamente il documento quando il PO Matching raggiunge il 100%. Vedi [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Attiva il dashboard degli ordini d'acquisto. Include il campo **PO Date Limit** per limitare i dati degli ordini per data. |
| **PO Shipment Order** | Attiva l'elaborazione degli ordini di spedizione collegati agli ordini d'acquisto. Vedi [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Attiva un dashboard dedicato agli ordini di spedizione. |

## Contabilizzazione automatica

| Impostazione | Descrizione |
|---------|-------------|
| **Auto Accounting** | Attiva la contabilizzazione automatica dei documenti. Seleziona il tipo di ERP (ad esempio Infor ERP / SAP o M3). |

## Dashboard

| Impostazione | Descrizione |
|---------|-------------|
| **Advance Shipment Dashboard** | Dashboard per il monitoraggio delle attività di spedizione anticipata. |
| **Invoice Dashboard** | Dashboard per il monitoraggio e l'analisi delle fatture. Con l'interruttore attivo, **Invoice Date Limit** limita le fatture caricate dal dashboard a quelle a partire da quella data. |
| **Full Text Search** | Attiva la ricerca full-text in tutti i documenti. Vedi [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Attiva il dashboard di panoramica analitica e il suo report Touchless Intelligence. |
| **Change log** | Attiva il Change Log. |
| **Touchless Intelligence** | Attiva il report Touchless Intelligence. I valori di obiettivo e di costo del report si impostano nei campi sotto l'interruttore. |

### Impostazioni del report Touchless

Il report Touchless mostra quanti documenti sono passati senza un intervento di elaborazione e quanto costa un intervento. Servono due gruppi di valori: l'obiettivo rispetto al quale misura e la vista dei costi. Entrambi sono impostazioni dell'organizzazione.

I quattro campi sotto l'interruttore **Touchless Intelligence** sono visibili finché **Analytics dashboard** è attivo. Lascia vuoto un campo per usare il valore predefinito mostrato nel suo segnaposto: 70 %, 6 min, 40 all'ora, EUR. DocBits salva un campo non appena lo lasci e non salva un valore che non può usare.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="L'interruttore Touchless Intelligence della scheda Dashboards con il suggerimento «Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)» e i campi Touchless target (pure rate) con il segno di percentuale, Minutes per AP intervention con il suffisso min, Cost per AP hour e Currency (ISO code)."><figcaption><p>I campi del report Touchless compaiono sotto l'interruttore Touchless Intelligence.</p></figcaption></figure>
<!-- English source image: module-touchless-report-settings-en-20261109.png -->

| Impostazione | Predefinito | Cosa controlla |
|---------|------------------|------------------|
| **Touchless target (pure rate)** | 70 % | La quota di documenti che dovrebbe passare senza un intervento di elaborazione. Il report la usa come linea dell'obiettivo nel grafico del tasso. |
| **Minutes per AP intervention** | 6 min | Il tempo di cui un collaboratore della contabilità fornitori (AP) ha bisogno per correggere e rilasciare un documento. |
| **Cost per AP hour** | 40 | Il costo di un'ora di lavoro AP, nella valuta indicata sotto. |
| **Currency (ISO code)** | EUR | La valuta della vista dei costi, come codice ISO 4217 di tre lettere, ad esempio `EUR`, `CHF` o `USD`. DocBits memorizza il codice in maiuscolo e rifiuta un valore che non è un codice di valuta. |

Il report e il suo calcolo sono descritti nella [guida a Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Accesso al database

| Impostazione | Descrizione |
|---------|-------------|
| **DB Access** | Attiva l'accesso diretto al database per l'organizzazione. Vedi [Accesso diretto al database](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## Dashboard IA

Questi interruttori sono raggruppati nella sezione **AI Dashboard** della pagina **Settings → Document Processing → Module → Dashboards & Analytics**. **AI Document Warehouse** richiede un abbonamento Clickhouse; **Clickhouse Direct Access** e **Supplier Statistics** compaiono solo dopo aver attivato **AI Document Warehouse**.

| Impostazione | Descrizione |
|---------|-------------|
| **AI Document Warehouse** | Analisi del magazzino documentale basata sull'IA. |
| **Clickhouse Direct Access** | Attiva l'accesso diretto al database Clickhouse. |
| **Supplier Statistics** | Attiva statistiche e report a livello di fornitore. Vedi la guida utente [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Spedizione e fornitore

| Impostazione | Descrizione |
|---------|-------------|
| **Supplier Portal** | Attiva il portale fornitori per la collaborazione con i fornitori. |

## Tipo di documento

| Impostazione | Descrizione |
|---------|-------------|
| **Workflow Builder** | Crea e personalizza i workflow di elaborazione dei documenti. |
| **Annotation Mode** | Consente agli utenti di annotare i documenti nella vista di validazione. Vedi [Annotation Mode](annotation-mode.md). |
| **Show Report** | Attiva la generazione di report per i documenti. |
| **Inbound Emails** | Attiva la gestione delle email in entrata per tipo di documento. Vedi [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Gestisci i modelli IA e le etichette per il riconoscimento dei documenti. |
| **Document Script** | Attiva gli script personalizzati per l'elaborazione dei documenti. |
| **Document Scan** | Attiva la funzionalità di scansione dei documenti. Vedi [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Estrae i dati dei codici a barre/QR code dai documenti. Seleziona i tipi di codice supportati. Vedi [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Attiva i campi personalizzati dei dati anagrafici. |
| **Tasks & Notifications** | Attiva la gestione delle attività e le notifiche. Include l'interruttore **Dashboard Tasks Count**. Vedi [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Attiva l'automazione del browser DocBits Operator. |
| **DocNet** | Attiva il networking documentale DocNet. |
| **IDM ACL Updater** | Aggiorna le liste di controllo degli accessi (ACL) di Infor Document Management. Carica un file ION-Mapping e configura le associazioni tra Infor-Doctype e ACL. Vedi [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Attiva l'assegnazione dei codici a barre ai documenti. Vedi [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Applica automaticamente il segno negativo agli importi delle note di credito. Vedi [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## Flusso di connessione BOD

| Impostazione | Descrizione |
|---------|-------------|
| **BOD Connection Stream** | Attiva l'integrazione BOD (Business Object Document). Mostra lo **Stream Name** usato per la connessione. |

## Analisi

| Impostazione | Descrizione |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Passa da Prometheus (in tempo reale, si azzera a ogni deploy) a PostgreSQL (persistente per 90 giorni, analisi dei trend, campi con le prestazioni peggiori). |

## Integrazione fiscale Vertex

| Impostazione | Descrizione |
|---------|-------------|
| **Vertex Tax Integration** | Attiva il calcolo delle imposte con Vertex. Configura **Base URL**, **Client ID** e **Client Secret**. Usa **Test Connection** per verificare. |

## Video tutorial: panoramica delle impostazioni e dei moduli

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/it.mp4" %}
Panoramica delle impostazioni e dei moduli in DocBits
{% endembed %}

Il video mostra i cinque gruppi della panoramica delle Impostazioni, la ricerca e i collegamenti rapidi e ciò che controllano le tre pagine dei moduli.

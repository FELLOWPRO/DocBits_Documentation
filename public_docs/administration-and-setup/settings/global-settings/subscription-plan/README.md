# Piano di abbonamento

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Piano di abbonamento"><figcaption><p>Pagina Piano di abbonamento</p></figcaption></figure>

La pagina **Piano di abbonamento** offre agli amministratori una panoramica completa dell'abbonamento DocBits in un unico posto: il piano stesso, gli abbonamenti alle app e alle funzioni abilitati per la tua organizzazione e il consumo di token. Aprila da **Impostazioni → Organizzazione e accesso → Piano di abbonamento**.

> **Accesso:** la pagina è disponibile solo per gli amministratori.

La pagina ha quattro sezioni comprimibili. **Abbonamenti alle funzioni** e **Analisi dell'utilizzo** sono aperte quando arrivi; **Piano di abbonamento** e **Utilizzo dell'abbonamento** partono compresse. Due sezioni mostrano il consumo: **Analisi dell'utilizzo** confronta il tuo consumo con il quantitativo incluso e ti avvisa prima che si esaurisca, mentre **Utilizzo dell'abbonamento** elenca nel dettaglio il consumo per periodo.

## Piano di abbonamento

Questa sezione parte compressa. Mostra una scheda per ogni abbonamento principale. L'intestazione della scheda è il nome del piano dell'abbonamento (per esempio **DocBits**) con il numero di giorni rimanenti e le date di inizio e fine. Senza un abbonamento la scheda riporta **Nessun abbonamento**. Sotto ci sono tre schede con valori in tempo reale della tua organizzazione, ciascuna con una riga **Conteggio**:

| Scheda | Descrizione |
|------|-------------|
| **Utenti** | Numero di utenti nella tua organizzazione. |
| **Sotto-organizzazione** | Numero di sotto-organizzazioni. |
| **Fornitori** | Numero di fornitori (organizzazioni fornitrici che ti sono state rilasciate). |

## Abbonamenti alle funzioni

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Abbonamenti alle funzioni"><figcaption></figcaption></figure>

Questa sezione è aperta per impostazione predefinita. Elenca un insieme fisso di 11 app e funzioni di DocBits e indica se ciascuna è sottoscritta per la tua organizzazione: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector e DocScan.

| Colonna | Descrizione |
|--------|-------------|
| **App** | L'app o la funzione di DocBits. |
| **Abbonamento** | Il piano sottoscritto per quell'app, oppure **Non sottoscritto**. |
| **Stato** | Vedi la tabella degli stati qui sotto. |
| **Inizio / Fine** | Il periodo dell'abbonamento (due colonne). |
| **Giorni rimanenti** | Giorni fino alla data di fine. |
| **Azioni** | Menu della riga (tre puntini). Le voci dipendono dallo stato dell'app, vedi sotto. |

| Stato | Significato |
|---|---|
| **Attivo** | L'abbonamento è in corso e si rinnova automaticamente. |
| **In fase di annullamento** | L'abbonamento è ancora attivo, ma il rinnovo automatico è disattivato, perciò termina alla data di fine. |
| **Scaduto** | L'abbonamento non è più attivo. |
| **Nessuno** | L'app non è mai stata sottoscritta. |

### Azioni per app

| Azione | Mostrata quando | Cosa fa |
|---|---|---|
| **Sottoscrivi** | Lo stato è **Nessuno** o **Scaduto** | Apre la finestra **Scegli il tuo piano**. |
| **Maneggio** | Lo stato è **Attivo** | Apre la stessa finestra per cambiare il piano di questa app. |
| **Riprendi abbonamento** | Lo stato è **In fase di annullamento** | Riattiva subito l'abbonamento, che quindi prosegue invece di terminare. |
| **Cambia inizio contratto** | L'app ha un abbonamento, e solo per gli amministratori globali di DocBits | Modifica la data a partire dalla quale i token rimanenti vengono conteggiati per anno contrattuale. |

La finestra **Scegli il tuo piano** mostra una scheda per ogni piano disponibile con il suo nome e la durata in giorni. Un badge contrassegna il piano attualmente **Attivo** e il piano **Consigliato**. Usa **Annulla** per uscire senza modifiche.

> **Avviso:** **Conferma** in questa finestra crea o modifica un abbonamento reale per la tua organizzazione. Non usarlo per esplorare la pagina.

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-it.png" alt="Abbonamenti alle funzionalità con il menu Azioni di un'app aperto"><figcaption><p>Il menu Azioni di un'app. Non usare Conferma nella finestra del piano solo per esplorare.</p></figcaption></figure>

Un abbonamento in fase di annullamento resta attivo fino alla data di fine. Controlla la data di fine prima di annullare un'app da cui dipendono i tuoi processi.

## Analisi dell'utilizzo

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Analisi dell'utilizzo"><figcaption><p>Scheda Analisi dell'utilizzo</p></figcaption></figure>

Questa sezione è aperta per impostazione predefinita. Mostra quanto del quantitativo di token incluso hanno utilizzato le tue app sottoscritte nel periodo di fatturazione corrente. La riga di intestazione indica quel periodo, per esempio `Periodo di fatturazione corrente: 1 gen 2026 – 31 dic 2026`. Il periodo è il tuo anno contrattuale: va da un anniversario dell'inizio dell'abbonamento al successivo, perciò è un anno solare solo se il contratto inizia il 1° gennaio. Sono inclusi solo gli abbonamenti propri della tua organizzazione che non sono scaduti.

Ogni app con un quantitativo di token ha una riga:

| Elemento | Descrizione |
|---|---|
| **App** e piano | L'app e l'abbonamento a cui appartiene il quantitativo (per esempio AI Workforce, DocNet). |
| Barra di avanzamento | Quota dei token inclusi già utilizzata. |
| Testo di utilizzo | Token utilizzati sul totale incluso, con la percentuale, per esempio `5.040.000 di 12.000.000 token utilizzati (42%)`. |
| Stato | **Entro il limite**, **In avvicinamento al limite** a partire dall'80% del quantitativo incluso oppure **Limite superato** a partire dal 100%. |

Quando una riga ha superato il limite, aggiunge la riga **Superato il quantitativo incluso di N token**. Se per un abbonamento l'utilizzo non è ancora stato calcolato, la riga riporta **L'utilizzo non è ancora disponibile per questo abbonamento**, e se il caricamento non riesce la scheda mostra **Impossibile caricare i dati di utilizzo. Riprova più tardi.** La nota a piè di scheda indica le soglie: avviso a partire dall'80% del quantitativo incluso, limite superato a partire dal 100%.

La pagina riporta solo lo stato. Questa documentazione non afferma nulla su cosa accada all'elaborazione quando un limite viene superato; chiedi al tuo referente DocBits se il contratto prevede conseguenze.

### Utilizzo negli ultimi sei mesi

Il grafico sotto le righe mostra il consumo mensile di token di una singola app, per il mese corrente e i cinque mesi precedenti. Scegli l'app nell'elenco **App** sopra il grafico.

Se nessun abbonamento ha un quantitativo di token, la scheda mostra **Nessun abbonamento attivo con quantitativo di token** e il grafico mostra **Nessun utilizzo registrato negli ultimi sei mesi**.

## Utilizzo dell'abbonamento

La sezione **Utilizzo dell'abbonamento** (sottotitolo: Monitora l'utilizzo di token e flussi di lavoro) parte compressa. Aprila per vedere quanto ha consumato la tua organizzazione in un periodo.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-20261207-it.png" alt="Sezione Utilizzo dell'abbonamento aperta con la tabella dell'utilizzo per tipo, periodo e token"><figcaption><p>La sezione Utilizzo dell'abbonamento aperta.</p></figcaption></figure>

| Colonna | Descrizione |
|--------|-------------|
| **Tipo** | La categoria di utilizzo. **Documento** è sempre elencato. **Flusso di lavoro**, **Flusso di lavoro avanzato** e **DocNet** sono elencati solo quando la rispettiva funzione è attivata per la tua organizzazione. |
| **Da / A** | Il periodo per cui viene riportato l'utilizzo. |
| **Token utilizzati** | Token consumati nel periodo. |
| **Token rimanenti** | Il credito residuo del tuo abbonamento attivo. Questo valore non dipende dal periodo selezionato e può essere negativo quando sono stati utilizzati più token di quelli inclusi. |

Per impostazione predefinita la tabella copre il mese solare corrente. Usa **Selezionare** per aprire un calendario e scegliere un altro intervallo, quindi conferma con **OK** (oppure esci con **Chiudere**). Selezionando un solo giorno viene riportato solo quel giorno. Per ordinare, fai clic sulla piccola freccia verso l'alto o verso il basso accanto all'etichetta di **Tipo**, **Da**, **A** o **Token rimanenti**; fare clic sull'etichetta stessa non ordina.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-it.png" alt="Tabella Utilizzo dell'abbonamento con il calendario Seleziona aperto"><figcaption><p>Il calendario Seleziona per scegliere un altro periodo.</p></figcaption></figure>

**Guide correlate** · [Impostazioni globali](../README.md)

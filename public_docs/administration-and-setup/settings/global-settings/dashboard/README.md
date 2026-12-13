# Dashboard

## Panoramica

Le impostazioni della Dashboard consentono agli amministratori di controllare il comportamento della dashboard di DocBits per l'organizzazione: quando i filtri vengono azzerati, chi può assegnare o riavviare i documenti, quali filtri di stato vengono offerti e per quanto tempo gli ordini consegnati restano visibili. Le modifiche riguardano tutti gli utenti dell'organizzazione, quindi concordale con le persone che lavorano ogni giorno sulla dashboard.

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-general-history-action-en-20261101.png" alt="Controlli generali della dashboard per il ripristino dei filtri, l'aggiornamento automatico e l'esportazione dei dati, seguiti dalle autorizzazioni delle azioni e dai controlli dei documenti"><figcaption><p><em>Immagine · inglese</em> — Le sezioni Generale e Azione delle impostazioni della Dashboard.</p></figcaption></figure>

## Accedere alle Impostazioni della Dashboard

Per accedere alle impostazioni della dashboard, vai a:\
**Impostazioni → Sistema e amministrazione → Cruscotto**

Espandi una sezione per esaminarne i controlli. Le impostazioni vengono salvate quando si modifica un interruttore, una selezione o un valore numerico; **Applica** salva la selezione personalizzata degli stati.

## **Generale**

* **Reimposta filtri**: tre interruttori (**After document upload**, **After document restart**, **After document export**) stabiliscono quando vengono azzerati i filtri impostati da un utente sulla dashboard. Per impostazione predefinita sono tutti disattivati, quindi i filtri restano come l'utente li ha lasciati. Attiva un interruttore se gli utenti devono rivedere l'elenco completo dopo quel passaggio.
* **Dati dashboard**:
  * **Auto refresh dashboard on document updates**: un interruttore che controlla se la dashboard ricarica automaticamente i dati quando i documenti vengono aggiornati. Se è attivo, le modifiche ai documenti, ad esempio un cambio di stato effettuato da un altro utente, vengono rilevate automaticamente, quindi l'elenco mostra sempre lo stato corrente senza aggiornamento manuale.
  * **Esporta Dati Dashboard**: questa funzione aggiunge un nuovo pulsante **Esporta** alla barra degli strumenti della dashboard, consentendoti di esportare la vista corrente della dashboard come file **.csv** o **.xlsx**. Per una guida passo passo, vedi [Esportare i dati della dashboard](../../document-processing/module/export-dashboard-data.md).

## **Cronologia Esportazioni**

Nella **Cronologia Esportazioni** vedrai una tabella che elenca tutte le esportazioni passate insieme alle informazioni chiave su ogni richiesta.

<figure><img src="../../../../.gitbook/assets/core-6845-export-history-compact-it.png" alt="Cronologia delle esportazioni con righe compatte e chip dei filtri su una sola riga"><figcaption><p>Righe della cronologia esportazioni con chip dei filtri e contatori +N per i filtri aggiuntivi. Gli indirizzi dei destinatari sono nascosti.</p></figcaption></figure>

Sono inclusi i seguenti dettagli:

* **Email**: l'indirizzo e-mail del destinatario registrato per l'esportazione.
* **Stato**: lo stato corrente dell'esportazione (In attesa, Completata o Non riuscita).
* **Richiesto il**: la data e l'ora in cui l'esportazione è stata avviata.
* **Completato il**: la data e l'ora in cui l'esportazione è stata completata.
* **Formato**: il formato del file utilizzato per l'esportazione (CSV, XLSX).
* **Filtri Usati**: fino a tre filtri attivi compaiono come chip su una sola riga. Se sono stati applicati altri filtri, un chip **+N** indica quanti altri ce ne sono. Passa il puntatore sulla cella dei filtri per vedere l'elenco completo in un suggerimento. I filtri con valore **None** non vengono mostrati.

{% hint style="info" %}
Per esportare i dati della dashboard, l'opzione **Esporta Dati Dashboard** nella sezione [Generale](./#generale) deve essere attiva.
{% endhint %}

## **Azione**

* **Assegna a**: definisce chi può assegnare i documenti. Il valore predefinito è **Solo per Admin**.
  * **Solo per Admin**: solo gli utenti admin possono assegnare documenti, indipendentemente dalle autorizzazioni concesse agli utenti non admin.
  * **Tutti gli Utenti**: tutti gli utenti a cui sono state concesse le necessarie [autorizzazioni](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) possono assegnare documenti.
* **Riavvia**: definisce chi può riavviare i documenti. Il valore predefinito è **Solo Admin e Assegnatario**.
  * **Solo per Admin**: solo gli utenti con privilegi di Admin possono riavviare i documenti, indipendentemente dalle autorizzazioni concesse agli utenti non admin.
  * **Solo Admin e Assegnatario**: solo gli utenti con privilegi di Admin e l'utente assegnato possono riavviare il documento.
  * **Tutti gli Utenti**: tutti gli utenti a cui sono state concesse le necessarie [autorizzazioni](../groups-users-and-permissions/groups-and-permissions/activating-permissions.md) possono riavviare i documenti.
  * Cosa scarta un riavvio e quando la voce viene offerta è descritto in [Azioni di riga](../../../../end-user-and-partner-section/end-user-section/dashboard/row-actions.md#riavvio).

* **Accesso ai dati in sospeso (giorni)**: stabilisce per quanti giorni la persona a cui è stata chiesta un'informazione nel flusso di attività può aprire il documento in sola lettura; dopo, il link non funziona più. Il valore predefinito è 14 giorni e l'accesso termina anche appena il documento prosegue. Vedi [Pending Input](../../../../end-user-and-partner-section/end-user-section/pending-input.md).
* **Return to Validation (Exported Docs)**: un interruttore che consente di rimandare in convalida i documenti esportati, ad esempio per correggere un valore dopo l'esportazione. È disattivato per impostazione predefinita.
* **Lock finished documents**: il testo di aiuto spiega che, una volta bloccati, i documenti completati possono essere solo archiviati o impostati su uno stato di errore. I workflow che devono proseguire dopo l'esportazione utilizzano lo stato **Esportato**.
* **Keep failed exports as error until repeated**: per una configurazione di esportazione inattiva avviata da un workflow, mantiene l'**errore di esportazione** finché tale configurazione non esporta di nuovo con successo. Come spiegato nel testo di aiuto del controllo, il solo riavvio dell'esportazione non elimina l'errore.

## **Filtri**

**Stile del filtro di stato** controlla quali filtri di stato offre la dashboard: **All**, **Static** (un elenco predefinito più breve) o **Custom** (gli stati che scegli e salvi con **Applica**). I passaggi sono descritti nella pagina [Filtro di stato della dashboard](status-filter.md).

<figure><img src="../../../../.gitbook/assets/dbdc-121-dashboard-filters-advance-shipment-en-20261101.png" alt="Filtri della dashboard con stile Custom, selezione degli stati e Applica, seguiti da Visibilità Ordini Consegnati"><figcaption><p><em>Immagine · inglese</em> — La sezione Filtri e l'impostazione Dashboard Spedizioni Anticipate.</p></figcaption></figure>

## Dashboard Spedizioni Anticipate

* **Visibilità Ordini Consegnati**: il numero di giorni per cui gli ordini consegnati restano visibili nella dashboard delle spedizioni anticipate. Inserisci un numero intero di giorni. Questa impostazione è rilevante solo se la tua organizzazione utilizza la dashboard delle spedizioni anticipate.

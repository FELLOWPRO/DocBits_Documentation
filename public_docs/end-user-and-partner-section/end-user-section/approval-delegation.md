# Delega delle approvazioni

> **Anteprima · Disponibilità da confermare per V2612**

Durante la tua assenza, un’altra persona può approvare i documenti per tuo conto. I documenti restano assegnati a te. Puoi continuare ad approvarli personalmente.

## Esempio di ferie

Seleziona da lunedì a venerdì. Il delegato può approvare anche venerdì. Il permesso scade sabato. Se rientri giovedì, revoca la delega nel calendario e verifica le approvazioni nella cronologia.

## Accedere alle deleghe

Apri **Delegazioni** nella barra laterale per accedere direttamente a **La mia delegazione**. Per i responsabili dei team e gli amministratori, il gruppo **Delegazioni** contiene due voci, **La mia delegazione** e **La mia squadra**. Quando la barra laterale è compressa, una sola icona apre il sottomenu.

Usa la ricerca `/sitemap?q=Vertretung` per trovare le pagine disponibili per il tuo ruolo. Se la voce non compare, chiedi all’amministratore della tua organizzazione se la funzione è attiva.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-menu-entry-de.png" alt="Deleghe nella barra laterale compressa con il sottomenu aperto" width="282"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-cal-dec26-it.png" alt="Le mie deleghe di dicembre. Ogni barra indica un periodo di sostituzione. Seleziona una barra per vedere i dettagli."><figcaption><p>Le mie deleghe di dicembre. Ogni barra indica un periodo di sostituzione. Seleziona una barra per vedere i dettagli.</p></figcaption></figure>

## Pianificare la propria sostituzione

1. In **La mia delegazione**, seleziona il pulsante **Istituire una delegazione**. Il campo **Persona rappresentata** ha il valore fisso **Voi**.
2. Nel campo **Periodo**, scegli un solo intervallo. Comprende giornate intere nel fuso orario indicato, incluso l’ultimo giorno. Per aggiungere un altro periodo, riapri la finestra di dialogo.
3. In **Delegare**, cerca per nome e seleziona una persona disponibile.
4. Controlla l’anteprima. Solo se il periodo comprende la giornata odierna, **Attualmente aperte: N** indica il numero di approvazioni attualmente in sospeso. Se il numero è zero, non viene visualizzato. Per i periodi futuri non sono previste stime.
5. Seleziona **Salva il vice**. La delega termina automaticamente alla fine dell’ultimo giorno.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-dialog-preview-de.png" alt="Nuova delega con e-mail attivata" width="800"><figcaption></figcaption></figure>

Solo una persona al giorno può sostituirti. Se i periodi si sovrappongono e la regola esistente è disponibile, DocBits mostra il nome di chi ti sostituisce e il relativo periodo. Seleziona **Aprire la delega esistente** o modifica le date.

### Avvisi e commenti

In **La mia delegazione** trovi la scheda **Avvisi**. Un punto nella barra laterale segnala gli avvisi non letti. Non c’è una campanella separata per le deleghe.

{% hint style="info" %}
Per avvisare chi ti sostituisce, attiva l’opzione e-mail prima di salvare. Per impostazione predefinita è disattivata. Il delegato riceve un avviso al salvataggio e un promemoria il primo giorno. Entrambi possono includere la tua nota. Se la delega inizia oggi, entrambi i messaggi possono arrivare oggi.
{% endhint %}

### Modificare o revocare una delega

Apri la voce nel calendario. Seleziona **vice responsabile editoriale** per modificare il periodo. Se rientri in anticipo, seleziona **Revoca del vice**. La persona rappresentata, l’attuale responsabile del suo team e gli amministratori dell’organizzazione possono gestire la regola. Il delegato non può modificarla né revocarla.

## Approvare per conto di altre persone

{% hint style="info" %}
Passa il puntatore sull’icona arancione della delega nella dashboard per vedere chi sostituisci. Fai clic per mostrare solo le approvazioni in sospeso che puoi gestire per queste persone. Fai di nuovo clic per rimuovere il filtro. Se tutte le deleghe iniziano in futuro, l’icona è grigia. Un clic filtra l’elenco nella dashboard. L’elenco resta vuoto fino all’inizio della prima delega. Per gestire le deleghe, usa il menu laterale.
{% endhint %}

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-inbox-for-others-de.png" alt="Dashboard filtrata per due persone" width="800"><figcaption></figcaption></figure>

1. Apri il documento con il tuo account. Verifica nel modulo di approvazione per conto di chi agisci e a quale livello.
2. Controlla il documento. Come delegato puoi usare solo **Approvare** e **Approvare e correggere**. Le opzioni **Rifiuto**, **In sospeso** e **Rifiutare e correggere** sono escluse.
3. Consulta la cronologia delle approvazioni. Indica che hai preso tu la decisione e mostra per conto di chi hai approvato il documento.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-history-de.png" alt="Cronologia delle approvazioni con il delegato e la persona rappresentata" width="521"><figcaption></figcaption></figure>

### Quando la delega non si applica

* Puoi delegare solo i passaggi assegnati a singole persone. Un passaggio assegnato a un gruppo resta di competenza del gruppo anche quando è indicata una singola persona oltre al gruppo.
* La persona rappresentata deve essere autorizzata ad approvare il passaggio. Devi disporre dell’autorizzazione per lo stesso livello e lo stesso tipo di documento. Non puoi trasferire la delega ad altri.
* Il server applica la **regola dei quattro occhi**. Se hai già preso una decisione nello stesso ciclo di approvazione di questo documento, non puoi approvare un altro passaggio come delegato. Dopo aver approvato come delegato, non puoi più prendere decisioni direttamente nello stesso ciclo.
* Se il server non può verificare un limite di importo o una valuta, non consente l’approvazione per delega. Attualmente il server non legge questi valori quando viene presa la decisione. Le regole con una di queste restrizioni non coprono quindi **nessun documento**.

{% hint style="warning" %}
In una vista memorizzata nella cache, una nuova delega potrebbe comparire solo alla scadenza della cache. A quel punto ricarica la vista. Non è stato confermato un tempo di attesa fisso.
{% endhint %}

## Pianificare la sostituzione di un membro del team

1. Apri **Delegazioni > La mia squadra > Calendario**. I responsabili dei team vedono il proprio ramo della gerarchia e gli amministratori dell’organizzazione vedono l’intera organizzazione. Il calendario copre quattro settimane.
2. Cerca per nome o seleziona un responsabile in **Ambito di applicazione**. Il calendario mostra il ramo di quel responsabile. Con **Stato** puoi filtrare, ad esempio, le persone con o senza delegato.
3. Seleziona il primo giorno nella riga della persona. Imposta il periodo e scegli il delegato. Seleziona **Attiva ora** o, per iniziare più avanti, **Programma per …**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-team-calendar-de.png" alt="Calendario del team di quattro settimane con filtri per ambito e stato" width="800"><figcaption></figcaption></figure>

{% hint style="warning" %}
**Senza vice** non implica automaticamente **Scoperto oggi**. Perché venga segnalata una mancata copertura, l’assenza della persona per oggi deve essere confermata e non deve esserci una delega efficace. In produzione non è attualmente collegata alcuna fonte di dati sulle assenze. Senza questi dati, la vista delle assenze scoperte non mostra alcun caso. Verifica personalmente le assenze note nel calendario.
{% endhint %}

## Configurare la delega per la propria organizzazione

Solo gli amministratori dell’organizzazione possono attivare e disattivare la funzione. Per impostazione predefinita è disattivata.

1. Apri **Impostazioni > Informazioni sulla società**.
2. Apri la sezione **Delega nel flusso di lavoro di approvazione** e attiva **Abilitare le deleghe**.

<figure><img src="../../.gitbook/assets/approval-delegation/approval-delegation-admin-switch-it.png" alt="Interruttore delle deleghe nelle informazioni sulla società" width="800"><figcaption></figcaption></figure>

Se disattivi la funzione, le voci di menu e le pagine scompaiono. Le regole salvate vengono mantenute. DocBits torna a verificare le approvazioni come prima dell’attivazione. Nessuno può più approvare per delega.

### Modificare la gerarchia nell’organigramma

Come amministratore dell’organizzazione, apri **Delegazioni > La mia squadra > Organigramma > Schede**. L’assegnazione consente al responsabile di gestire le deleghe del proprio team. Non concede accesso ai documenti né diritti di approvazione.

Se la tua organizzazione ha attivato l’assistente per le impostazioni, come amministratore puoi aprirlo nella vista delle tue deleghe, nella vista del team e nell’organigramma. Chiedi come assegnare un responsabile, usare i suggerimenti dei gruppi o importare un file CSV. Apporta tu le modifiche nell’organigramma.

* **Posizionare una scheda.** Trascina una persona da **Senza manager** in uno spazio libero dell’organigramma. Sposta la scheda nella posizione desiderata. Il browser memorizza la posizione per il tuo account e la tua organizzazione. Per salvare il rapporto gerarchico del team, rilascia la scheda su quella del responsabile.
* **Creare un collegamento.** Traccia una linea dal punto di connessione inferiore della scheda del responsabile a quello superiore della scheda del membro del team. Puoi anche partire dall’alto della scheda del membro del team e trascinare la linea fino al responsabile.
* **Rimuovere un collegamento.** Fai clic sulla linea e poi su **×**. Per ripristinare il collegamento, seleziona **Disfare**.
* **Assegnare le persone.** Trascina una persona da **Senza manager** sulla scheda del responsabile. Per assegnare più persone, seleziona i nomi, scegli **Assegna selezione** e cerca il responsabile.

DocBits rifiuta le assegnazioni che creano un ciclo, superano la profondità massima della gerarchia o attribuiscono a una persona più responsabili diretti. Le opzioni **Importa CSV** e **Suggerimenti dai gruppi** in **Creare organizzazione** offrono un punto di partenza. Controlla le assegnazioni prima di applicarle.

<figure><img src="../../.gitbook/assets/approval-delegation/delegation-org-dec26-it.png" alt="Le linee dell’organigramma del team indicano a chi risponde ogni persona. A sinistra trovi le persone senza responsabile."><figcaption><p>Le linee dell’organigramma del team indicano a chi risponde ogni persona. A sinistra trovi le persone senza responsabile.</p></figcaption></figure>

## Pagine correlate

* [Approvare o rifiutare una fattura](approve-or-reject-invoices.md)
* [Configurare e testare le approvazioni delle fatture](../../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)
* [Opzioni di Configurazione Utente](user-configuration-options.md)
# Sotto-organizzazioni

Le sotto-organizzazioni permettono di suddividere un'organizzazione DocBits in più parti, per esempio per reparto, sede o unità aziendale, in modo da tenere separati utenti e documenti. Usale per configurazioni multi-entità in cui ogni unità deve lavorare solo con i propri documenti. Aprile da **Impostazioni → Organizzazione e accesso → Sotto-organizzazioni**. La pagina è disponibile solo per gli amministratori.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/it.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Elenco delle sotto-organizzazioni con le colonne Nome, Descrizione e Azioni e il pulsante Nuovo"><figcaption><p>Impostazioni → Organizzazione e accesso → Sotto-organizzazioni.</p></figcaption></figure>

## Sotto-organizzazioni o gruppi?

| Usa… | Quando vuoi… |
|---|---|
| **Sotto-organizzazioni** | Separare persone e documenti per unità aziendale. Un utente lavora in una sotto-organizzazione alla volta e vede i documenti di quell'unità. |
| **[Gruppi e autorizzazioni](../groups-and-permissions/README.md)** | Controllare che cosa possono fare gli utenti (visualizzare, modificare, approvare, eliminare) e a quali documenti possono accedere all'interno dell'organizzazione. |

I due strumenti possono essere combinati. Non creare una sotto-organizzazione solo per limitare ciò che un ruolo può fare; per questo usa un gruppo.

## Vantaggi principali

* **Organizzazione strutturata**: raggruppa utenti e documenti per reparto, sede o unità aziendale.
* **Assegnazione chiara**: un utente vede i documenti della sotto-organizzazione a cui è assegnato. Le sotto-organizzazioni non hanno diritti propri; ciò che un utente può fare si imposta con [Gruppi e autorizzazioni](../groups-and-permissions/README.md).

## Elenco delle sotto-organizzazioni

La tabella mostra tutte le sotto-organizzazioni esistenti con:

| Colonna | Descrizione |
|--------|-------------|
| **Nome** | Il nome della sotto-organizzazione. |
| **Descrizione** | Una breve descrizione dello scopo della sotto-organizzazione; mostrata come "-" se vuota. |
| **Azioni** | Menu della riga con **Gestire gli utenti**, **Modifica** e **Cancellare**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-it.png" alt="Elenco delle sotto-organizzazioni con il menu Azioni della riga aperto, che mostra Gestire gli utenti, Modifica e Cancellare"><figcaption><p>Il menu **Azioni** della riga con **Gestire gli utenti**, **Modifica** e **Cancellare**. Alcuni nomi e descrizioni sono segnaposto.</p></figcaption></figure>


Usa la barra **Cerca sotto-organizzazione** per trovare le sotto-organizzazioni in base al nome; l'elenco si filtra mentre scrivi. Le colonne si possono ordinare e riordinare trascinandole; DocBits ricorda il tuo ordinamento.

## Creare una sotto-organizzazione

1. Fai clic sul pulsante **+ Nuovo** nell'angolo in alto a destra.
2. Inserisci il **Nome del campo** (il nome della sotto-organizzazione, obbligatorio) e una **Descrizione** facoltativa.
3. Fai clic su **Salva**.

Regole per il nome:

* DocBits memorizza il nome in **lettere maiuscole**, qualunque cosa digiti ("nord" diventa NORD).
* Il modulo accetta lettere, cifre, trattini bassi e spazi; altri caratteri, come il trattino, vengono rifiutati.
* Il nome deve essere univoco all'interno della tua organizzazione; altrimenti DocBits segnala che esiste già un'altra sotto-organizzazione con questo nome.
* Il nome può avere fino a 80 caratteri e la descrizione fino a 255.

La creazione di una sotto-organizzazione aggiunge solo nome e descrizione; non copia impostazioni o documenti da un'altra unità.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-it.png" alt="Finestra per creare una sotto-organizzazione con i campi per il nome e la descrizione"><figcaption><p>Inserisci il nome e la descrizione della sotto-organizzazione, poi seleziona «Salva».</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-it.png" alt="Finestra Creare una nuova sotto-organizzazione con un trattino nel nome e il messaggio di convalida Il campo può contenere solo caratteri"><figcaption><p>Un nome con un carattere non consentito, qui un trattino, viene rifiutato con un messaggio sotto il campo.</p></figcaption></figure>

## Gestire gli utenti di una sotto-organizzazione

Scegli **Gestire gli utenti** nel menu **Azioni** della riga per vedere gli utenti della sotto-organizzazione. La finestra ha un campo di ricerca per il nome utente e un pulsante **Aggiungi utente**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="Elenco degli utenti di una sotto-organizzazione"><figcaption><p>Gli utenti di una sotto-organizzazione.</p></figcaption></figure>

Per aggiungere un utente, selezionalo nella finestra **Aggiungi utente**. L'opzione **Rimuovere da altre sotto-organizzazioni** decide se l'utente viene tolto contemporaneamente dalle sue altre sotto-organizzazioni; lasciala disattivata se l'utente deve lavorare in più unità.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-it.png" alt="Finestra Aggiungi utente sopra l'elenco utenti di una sotto-organizzazione, con il campo Selezionare l'utente e la casella Rimuovere da altre sotto-organizzazioni"><figcaption><p>Aggiungere un utente a una sotto-organizzazione. I nomi nell'elenco dietro la finestra sono segnaposto.</p></figcaption></figure>

Per togliere un utente dalla sotto-organizzazione, apri il menu della riga dell'utente nella finestra e scegli **Elimina**. In questo modo viene rimossa solo l'assegnazione; l'account utente resta. Gli account utente stessi (nome, diritti, stato attivo) si modificano nella pagina [Utenti](../users/README.md).

## Modificare o eliminare una sotto-organizzazione

* **Modifica** nel menu **Azioni** della riga cambia **Nome** e **Descrizione**.
* **Cancellare** chiede una conferma prima di rimuovere la sotto-organizzazione. La sotto-organizzazione viene contrassegnata come eliminata e scompare dall'elenco, ma insieme a essa nulla viene spostato o eliminato: assegnazioni degli utenti, documenti e configurazione non vengono migrati. Un utente che attualmente lavora nella sotto-organizzazione eliminata viene riportato all'organizzazione principale. In questa pagina non puoi annullare l'eliminazione, perciò controlla quali utenti e documenti appartengono all'unità prima di eliminarla.

## Opzione «Mostra organizzazione incrociata» (Cross)

Questa impostazione è un interruttore nella parte superiore della pagina Sotto-organizzazioni. Si applica all'intera organizzazione e viene salvata immediatamente. Quando è attiva, **CROSS** può essere selezionato nel selettore dell'organizzazione (mostrato quando esistono sotto-organizzazioni) e la dashboard mostra allora i documenti di tutte le sotto-organizzazioni in un'unica vista combinata, anziché di una sola.

### Come utilizzare Cross

1. Vai alla **dashboard**.
2. Nell'angolo in alto a destra, dove è possibile passare da una sotto-organizzazione all'altra, seleziona **CROSS**.
3. La pagina viene ricaricata e mostra i documenti di tutte le sotto-organizzazioni.
4. Per tornare alla vista di una singola sotto-organizzazione, seleziona una sola sotto-organizzazione nel selettore.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Selettore delle sotto-organizzazioni incrociate"><figcaption><p>Selezione di Cross nel selettore di organizzazione in alto a destra</p></figcaption></figure>

Questo è utile per gli amministratori che necessitano di una panoramica centrale di tutti i documenti dell'organizzazione.

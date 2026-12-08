# Utenti

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/it.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-it.png" alt="Elenco degli utenti nelle Impostazioni con le colonne Nome, Posta elettronica, Ultimo accesso, Admin, Amministratore di sistema, Attivo e Azioni; nomi e indirizzi e-mail sono segnaposto"><figcaption><p>Impostazioni → Organizzazione e accesso → Utenti. Nomi e indirizzi e-mail sono segnaposto.</p></figcaption></figure>

La pagina Utenti è il punto in cui gli amministratori gestiscono le persone che lavorano nella tua organizzazione DocBits: aggiungere un utente, concedere o togliere i diritti di amministratore e disattivare gli account quando qualcuno lascia l'azienda. Aprila da **Impostazioni → Organizzazione e accesso → Utenti**. Chi può vedere quali documenti non si decide qui, ma con [Gruppi e autorizzazioni](../groups-and-permissions/README.md).

## Elenco degli utenti

La tabella degli utenti mostra le seguenti colonne:

| Colonna | Descrizione |
|--------|-------------|
| **Nome** | Il nome completo dell'utente. |
| **Posta elettronica** | L'indirizzo email dell'utente, usato come identificativo di accesso. |
| **Ultimo accesso** | Data e ora dell'accesso più recente dell'utente. La colonna non può essere ordinata. |
| **Admin** | Casella di selezione per i privilegi di amministratore. Gli Admin possono accedere a tutte le impostazioni e gestire gli altri utenti. Puoi selezionarla o deselezionarla direttamente nell'elenco; la modifica viene salvata **immediatamente**, senza domanda di conferma (un breve messaggio la conferma). |
| **Amministratore di sistema** | Casella di selezione che indica l'unico System Admin dell'organizzazione, ovvero l'account che DocBits utilizza per le azioni automatiche eseguite dietro le quinte (come importazioni ed esportazioni automatiche). Un System Admin dispone sempre anche dei privilegi di Admin. Di sola lettura nell'elenco. Consulta [Privilegi di amministratore](admin-privileges.md#amministratore-e-amministratore-di-sistema) per la differenza tra Admin e System Admin. |
| **Attivo** | Indica se l'account utente è attualmente attivo (di sola lettura nell'elenco). Gli utenti inattivi non possono accedere. Modificalo con **Account attivo** nella finestra di modifica. |
| **Azioni** | Menu della riga con **Modifica** e **Cancellare**. Facendo clic su una riga si apre la pagina di dettaglio dell'utente, che offre anche **Reinvia l'e-mail per impostare la password**. Vedi [Modifica dei dati utente](modifying-user-details.md). |

Usa la barra di **Ricerca** in alto per trovare gli utenti per nome, cognome o indirizzo e-mail (non per ID). L'elenco si aggiorna dopo una breve pausa nella digitazione, oppure subito quando premi Invio. Le altre colonne si possono ordinare facendo clic sull'intestazione e riordinare trascinandole; DocBits ricorda l'ordine nel tuo browser. L'elenco non ha paginazione.

## Cronologia degli accessi

La pagina Utenti mostra solo la data dell'ultimo accesso. Per la cronologia completa degli accessi riusciti e falliti, apri **Impostazioni → Sistema e amministrazione → Attività e audit** e scegli la scheda **Accesso**. Vedi [Accessi (Attività e audit)](login-analytics.md).

## Aggiungere un nuovo utente

1. Fai clic sul pulsante **Aggiungi utente** nell'angolo in alto a destra.
2. Compila la finestra:
   * **Nome** e **Cognome**: il nome completo dell'utente. Il cognome è obbligatorio.
   * **Posta elettronica**: usata come identificativo di accesso e per le notifiche. Deve essere un indirizzo e-mail valido e non può essere modificata in seguito. Se l'indirizzo è già in uso, DocBits mostra un errore.
   * **Admin** e **Amministratore di sistema**: seleziona **Admin** per concedere i diritti di amministratore. Lascia entrambe deselezionate per un utente standard. Selezionare **Amministratore di sistema** concede anche i diritti di Admin.
3. Fai clic su **Salva** per creare l'account utente. Il nuovo utente riceve un'e-mail con un link per impostare la prima password sulla pagina Imposta password. Se l'e-mail non arriva, apri l'utente e usa **Reinvia l'e-mail per impostare la password**. Consulta [Ottenere l'accesso e accedere](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#first-password-for-admin-created-accounts).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-it.png" alt="Finestra Aggiungi utente con i campi Nome, Cognome e Posta elettronica e le opzioni Admin e Amministratore di sistema"><figcaption><p>La finestra Aggiungi utente.</p></figcaption></figure>

Non esiste alcun campo per un nome utente o una password: l'utente accede con l'indirizzo e-mail e imposta la password tramite il link nell'e-mail.

> **Nota:** ogni organizzazione può avere un solo System Admin e selezionarlo concede automaticamente anche i diritti di Admin. Puoi impostarlo o rimuoverlo anche in seguito nella finestra **Modifica utente**, ma non per il tuo account. Consulta [Privilegi di amministratore](admin-privileges.md#amministratore-e-amministratore-di-sistema) per sapere quando usarlo.

## Passi successivi

* Modificare o rimuovere un utente: [Modifica dei dati utente](modifying-user-details.md).
* Decidere che cosa l'utente può vedere e fare: [Gruppi e autorizzazioni](../groups-and-permissions/README.md).
* Capire i ruoli: [Privilegi di amministratore](admin-privileges.md).

# Modifica dei dati utente

Usa questa pagina per modificare i dati o i diritti di un utente, per disattivare un account quando qualcuno lascia l'azienda o per rimuovere definitivamente un utente. Servono i diritti di amministratore. Apri **Impostazioni → Organizzazione e accesso → Utenti**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-it.png" alt="Elenco utenti con il menu Azioni della riga aperto, che mostra Modifica e Cancellare"><figcaption><p>Impostazioni → Organizzazione e accesso → Utenti. Fai clic su una riga per aprire l'utente oppure usa il menu Azioni della riga con Modifica e Cancellare.</p></figcaption></figure>

## Modificare un utente

1. Apri **Impostazioni → Organizzazione e accesso → Utenti**.
2. Trova l'utente (se l'elenco è lungo, usa la barra **Ricerca**, che cerca per nome e indirizzo e-mail) e scegli **Modifica** nel menu della riga, oppure fai clic sulla riga e usa **Modifica** nella pagina di dettaglio.
3. Modifica i campi nella finestra **Modifica utente**:

   | Campo | Che cosa fa |
   |---|---|
   | **Nome**, **Cognome** | Il nome dell'utente come mostrato in DocBits. Il cognome è obbligatorio. |
   | **Posta elettronica** | Di sola lettura. L'indirizzo e-mail non può essere modificato. |
   | **Password** e **Conferma password** | Facoltative. Compilale solo se vuoi impostare una nuova password per l'utente. La password richiede almeno 8 caratteri con una lettera minuscola, una maiuscola, una cifra e un carattere speciale; la finestra mostra quali regole sono soddisfatte e avvisa se le due voci non coincidono. Una nuova password impostata qui termina le sessioni attuali dell'utente. |
   | **Account attivo** | Disattivalo per impedire all'utente di accedere senza eliminare l'account. |
   | **È possibile accedere solo tramite SSO** | Limita l'utente al tuo identity provider e disattiva l'accesso con password. Vedi [Accesso solo tramite SSO](../../company-information/sso-only-sign-in.md). |
   | **Admin** | Concede i diritti di amministratore: accesso a tutte le impostazioni e alla gestione degli utenti. Selezionando **Amministratore di sistema** viene impostato automaticamente. |
   | **Amministratore di sistema** | L'unico account che DocBits usa per le azioni automatiche. Se l'organizzazione ne ha già uno, DocBits rifiuta un secondo account. Non puoi modificarlo per il tuo account. Vedi [Privilegi di amministratore](admin-privileges.md#amministratore-e-amministratore-di-sistema). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-it.png" alt="Finestra Modifica utente con nome, e-mail, password, Account attivo e campi dei ruoli"><figcaption><p>La finestra Modifica utente.</p></figcaption></figure>

4. Fai clic su **Salva**.

Una modifica del ruolo ha effetto su ciò che l'utente può fare nelle Impostazioni. Se concedi o togli i diritti di **Admin**, verifica poi che l'utente possa ancora svolgere il suo lavoro. I documenti che l'utente vede sono controllati separatamente da [Gruppi e autorizzazioni](../groups-and-permissions/README.md).

## La pagina di dettaglio dell'utente

Fai clic su una riga per aprire la pagina di dettaglio. Mostra il nome, un badge **Attivo** o **Inattivo**, l'indirizzo e-mail e l'ultimo accesso, e offre i pulsanti **Reinvia l'e-mail per impostare la password**, **Modifica** ed **Elimina utente**. Sotto, alcune schede mostrano le informazioni dell'account (data di creazione, azienda, ruolo, se l'utente è Admin o System Admin), i gruppi e le sotto-organizzazioni a cui l'utente appartiene e l'attività recente (ultimo accesso, chi ha modificato per ultimo l'account, cronologia degli accessi).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-it.png" alt="Pagina di dettaglio dell'utente con i pulsanti Reinvia l'email di impostazione della password, Modifica ed Elimina utente e le schede Informazioni sull'account, Accesso e iscrizione e Attività recenti; nome e indirizzo e-mail sono segnaposto"><figcaption><p>La pagina di dettaglio dell'utente. Nome e indirizzo e-mail sono segnaposto.</p></figcaption></figure>

**Reinvia l'e-mail per impostare la password** invia un nuovo link dopo una conferma. Il link è valido per 24 ore; un link precedente resta valido. DocBits consente un'e-mail per utente e per minuto e non la invia per gli account disattivati.

## Disattivare un utente invece di eliminarlo

Quando qualcuno lascia l'azienda o è assente per un periodo lungo, disattiva **Account attivo**. L'utente non può più accedere e l'account resta nell'elenco (mostrato con la casella **Attivo** deselezionata), così potrai riattivarlo in seguito. Le appartenenze alle sotto-organizzazioni vengono mantenute. Preferisci questa soluzione all'eliminazione.

## Eliminare un utente

L'eliminazione è definitiva e rimuove l'utente dalla tua organizzazione e da tutte le sue sotto-organizzazioni. Non puoi eliminare il tuo stesso account. DocBits ti avvisa: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Prima di eliminare, controlla quali attività o documenti sono assegnati all'utente e affidali a un collega, così che nulla resti incompiuto.
2. Scegli **Cancellare** nel menu della riga dell'utente (oppure **Elimina utente** nella pagina di dettaglio).
3. Conferma con **Elimina utente**.

# Ruoli Admin e System Admin

DocBits ha due ruoli di amministratore, che si impostano per ogni utente nella pagina [Utenti](README.md) (**Impostazioni → Organizzazione e accesso → Utenti**): **Admin** e **System Admin**. Questa pagina spiega la differenza, così da assegnare il ruolo giusto all'account giusto.

## Amministratore e amministratore di sistema

Sembrano simili, ma svolgono compiti diversi.

### Admin — una persona che gestisce la tua organizzazione

Un **Admin** è una persona reale del tuo team a cui è consentito gestire DocBits. Gli Admin possono:

* Aprire tutte le aree delle **Impostazioni** e modificare il funzionamento della tua organizzazione.
* Aggiungere nuovi utenti, modificarli, attivarli o disattivarli e decidere chi altro diventa Admin.
* Configurare gruppi, permessi, integrazioni e flussi di lavoro.

Puoi avere **tutti gli Admin di cui hai bisogno** e puoi assegnare o revocare il ruolo di Admin a qualsiasi utente in qualsiasi momento. La maggior parte degli amministratori del tuo team è di questo tipo.

### System Admin — l'account che DocBits utilizza per operare in autonomia

Un **System Admin** è **un unico account speciale per ogni organizzazione** che DocBits utilizza per le azioni che avvengono **automaticamente, senza che nessuno faccia clic su un pulsante** — ad esempio quando i documenti vengono importati dall'email, esportati verso un altro sistema o trasferiti in background da un servizio collegato.

Pensalo come l'account "robot" dell'organizzazione. Quando il sistema esegue qualcosa per conto proprio, lo fa **in qualità di System Admin**, in modo che l'attività automatica sia facile da riconoscere e non venga confusa con il lavoro dei membri reali del tuo team.

Un System Admin è speciale per tre motivi:

* **È sempre anche un Admin.** Scegliere System Admin conferisce automaticamente a quell'account anche i diritti completi di Admin.
* **Ne esiste uno solo per organizzazione.** Una volta che esiste un System Admin, non puoi designare un altro utente come System Admin.
* **Puoi impostarlo quando aggiungi l'utente o in seguito.** Seleziona **Amministratore di sistema** nella finestra **Aggiungi utente** o **Modifica utente**. Se l'organizzazione ha già un System Admin, DocBits rifiuta un secondo account; deseleziona prima la casella sul System Admin attuale. Non puoi modificare lo stato di System Admin del tuo account.

> **Consiglio:** crea un account dedicato a questo scopo — ad esempio `system@your-company.com` — e contrassegnalo come System Admin. In questo modo, tutto ciò che DocBits fa automaticamente appare chiaramente come **System Admin** nei tuoi registri e nella cronologia dei documenti, separato dai tuoi utenti reali.

### In sintesi

| | Admin | System Admin |
|---|---|---|
| Accesso completo per gestire l'organizzazione | Sì | Sì |
| Quanti puoi averne | Tutti quelli necessari | Solo uno |
| Modificabile dopo la creazione dell'utente | Sì, in qualsiasi momento | Sì, nella finestra Modifica utente (non per il tuo account) |
| Usato per azioni automatiche dietro le quinte | No | Sì |
| Dispone sempre dei diritti di Admin | — | Sì |

## Raccomandazioni

* **Mantieni ridotto il numero di Admin.** Concedi i diritti di Admin solo a chi gestisce davvero l'organizzazione. Gli Admin possono aprire tutte le impostazioni, perciò ogni Admin in più è un rischio in più. Controlla di tanto in tanto la colonna **Admin** nella pagina Utenti.
* **Proteggi gli account Admin con un secondo fattore.** Usa l'[autenticazione a due fattori](../../company-information/two-factor-authentication.md), così una password rubata da sola non basta.
* **Usa un unico account System Admin dedicato** (per esempio `system@your-company.com`) e non usarlo per il lavoro quotidiano.
* **Controlla che cosa hanno fatto gli Admin.** L'[Audit degli accessi](../../../log-settings/access-audit.md) registra le azioni di creazione, aggiornamento ed eliminazione nella tua organizzazione; la scheda **Accessi** di [Attività e audit](login-analytics.md) mostra quando le persone hanno effettuato l'accesso e quali tentativi sono falliti.

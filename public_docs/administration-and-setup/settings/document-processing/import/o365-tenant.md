# Collegare una casella Microsoft 365 con la propria app Entra (Tenant)

Usa questa guida per collegare una casella Microsoft 365 di proprietà dell'organizzazione tramite un'applicazione Microsoft Entra che registri e controlli tu stesso (**OAuth Office365 - Tenant**). Questa opzione è diversa da quella standard **OAuth Office365**, in cui un utente accede con un codice del dispositivo e non serve alcuna applicazione Entra propria; vedi [Importazione](README.md#aggiungere-una-nuova-connessione-oauth-office365). Un amministratore deve avere accesso al tenant Entra previsto e alla corrispondente organizzazione DocBits. Concorda la casella di posta, la destinazione dei documenti e il responsabile delle credenziali prima di abilitare l'importazione.

## 1. Preparare l'applicazione Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

Nell'[interfaccia di amministrazione Microsoft Entra](https://entra.microsoft.com/) apri **Identity → Applications → App registrations → New registration** nel tenant previsto. Scegli un nome riconoscibile e il tipo di account approvato dal tuo amministratore dell'identità. Un'applicazione usata solo all'interno della tua organizzazione di norma usa l'opzione di account a tenant singolo. Annota la **Directory (tenant) ID** e la **Application (client) ID**. Per i passaggi nel portale segui le [istruzioni di registrazione attuali](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) di Microsoft.

Il modulo tenant di DocBits richiede un client secret. In **Certificates & secrets** crea il secret secondo la politica di scadenza approvata e annota il suo **Value** finché è disponibile. Conservalo in modo sicuro e assegna la responsabilità della rotazione prima della scadenza. Inserisci questo Value in **Client App Value** in DocBits. Tieni i secret fuori da screenshot, ticket e documentazione.

Lascia disattivati i flussi per client pubblici per questa configurazione basata su secret, a meno che il tuo amministratore dell'identità non abbia stabilito un requisito diverso. Le [indicazioni di Microsoft sul tipo di client](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) spiegano perché le applicazioni client pubbliche non possono custodire in sicurezza i secret dell'applicazione.

## 2. Approvare l'autorizzazione e l'ambito della casella

Fai approvare all'amministratore Microsoft 365 le operazioni di posta e l'ambito della casella per questa applicazione. L'**autorizzazione dell'applicazione Mail.ReadWrite** di Microsoft Graph consente di accedere alla posta e modificarla senza un utente connesso e richiede il consenso dell'amministratore. Mail.ReadWrite non concede l'autorizzazione a inviare posta; le funzioni di invio richiedono una verifica separata delle autorizzazioni. Vedi il [riferimento delle autorizzazioni di Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

{% hint style="warning" %}
Una concessione dell'applicazione Mail.ReadWrite senza restrizioni copre le caselle di posta dell'intera organizzazione. Limitala alla casella prevista prima di abilitare l'origine.
{% endhint %}

Esamina l'accesso limitato alle caselle con l'amministratore di Exchange usando [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Le concessioni di autorizzazioni Entra e quelle RBAC di Exchange si combinano: aggiungere solo una concessione RBAC limitata non restringe una concessione Entra esistente valida per l'intero tenant. Fai confermare all'amministratore l'accesso effettivo alla casella prevista prima di abilitare l'origine.

## 3. Configurare la connessione tenant di DocBits

Apri **Settings** → **Document Processing** → **Import** → **Email Import** nell'organizzazione DocBits prevista e seleziona **New**.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Sezione Email Import con New, il controllo del registro di importazione e le intestazioni della tabella; i dati della tabella e l'indirizzo in entrata generato sono coperti."><figcaption><p>New apre la procedura guidata per la posta. I dati esistenti della tabella e l'indirizzo in entrata generato sono coperti in questa immagine della documentazione.</p></figcaption></figure>

Seleziona **OAuth Office365 - Tenant** in **Protocol** e scegli **Document Routing** per la destinazione prevista. Compila i campi del tenant forniti dal tuo amministratore:

| Campo DocBits    | Inserisci                                                             |
| ---------------- | --------------------------------------------------------------------- |
| Tenant ID        | Directory (tenant) ID del tenant Entra previsto.                      |
| Client App ID    | Application (client) ID dell'applicazione registrata.                 |
| Client App Value | Il Value del client secret di quella registrazione.                   |
| Tenant Type      | L'ambiente cloud del tenant, ad esempio Commercial o GCC High. Seleziona il valore che corrisponde al tuo cloud Microsoft 365; il menu a discesa in DocBits elenca i tipi disponibili. |

<figure><img src="../../../../.gitbook/assets/dbdc-198-email-tenant-wizard-en-20261030.png" alt="Procedura guidata con OAuth Office365 - Tenant, instradamento DocBits, tre campi credenziali vuoti, tipo di tenant Commercial, Test connection e Save."><figcaption><p>La variante Tenant ha un proprio modulo di credenziali. Questo esempio usa l'instradamento DocBits e il tipo di tenant Commercial; tutti e tre i campi credenziali sono vuoti. Test connection e Save non sono stati usati per questa acquisizione della documentazione.</p></figcaption></figure>

Usa **Test connection** con le credenziali del tenant autorizzate prima di **Save**. Il test contatta il servizio configurato; Save invia la configurazione del tenant. Un test di connessione riuscito non dimostra che un messaggio o un documento sia stato importato. Se stai solo ispezionando il modulo, usa **Cancel** o il controllo di chiusura.

## 4. Verificare l'origine salvata

Per un rollout autorizzato, usa una casella di prova designata e un allegato di esempio innocuo. Dopo aver salvato l'origine, invia un messaggio di prova a quella casella, controlla l'elenco Email Import e i registri di importazione e verifica che il documento arrivi alla destinazione selezionata. Esamina con l'amministratore, se necessario, le opzioni di casella condivisa e di spostamento dei messaggi. Registra nel runbook interno la rotta, la casella e il responsabile della scadenza del secret, senza il secret.

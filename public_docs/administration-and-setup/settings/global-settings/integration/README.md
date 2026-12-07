# Integrazione e SSO

La pagina **Integrazione e SSO** è il punto in cui gli amministratori permettono ad altri sistemi e a provider di identità di collegarsi a DocBits: le **chiavi API** danno accesso a script, al tuo ERP o ad applicazioni partner senza che un utente effettui l'accesso, mentre il **single sign-on (SSO)** permette ai tuoi utenti di accedere con le credenziali aziendali. Aprila da **Impostazioni → Sistema e amministrazione → Integrazione e SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-it.png" alt="Pagina Integrazione e SSO con le sezioni Chiave API, ID, Impostazioni del fornitore di servizi SSO e Impostazioni del fornitore di servizi di identità"><figcaption><p>La pagina Integrazione e SSO.</p></figcaption></figure>

| Sezione della pagina | A che cosa serve | Dettagli |
|---|---|---|
| **Chiave API** | Creare, assegnare un nome, modificare, revocare ed eliminare le chiavi che altri sistemi usano per chiamare l'API di DocBits | [Gestione delle chiavi API](api-key-management.md), [Chiamate API ed Esempi](api-calls-and-examples.md) |
| **ID** | Mostra il tuo **ID Org** e l'**ID della sub-organizzazione** in cui stai lavorando. Ti servono quando contatti il supporto o quando un'integrazione richiede la tua organizzazione | vedi sotto |
| **Impostazioni del fornitore di servizi SSO** | I valori di DocBits (Entity ID, SSO URL, SLO URL, certificato, metadati) che fornisci al tuo provider di identità. Visibile agli amministratori | [Configurazione del Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) |
| **Impostazioni del fornitore di servizi di identità** | Il punto in cui inserisci il Tenant ID e carichi l'XML dei metadati del tuo provider di identità. Visibile agli amministratori | [Configurazione del provider di servizi di identità](identity-service-provider-configuration.md) |

## ID

| Campo | Descrizione |
|-------|-------------|
| **ID Org** | L'identificatore univoco della tua organizzazione. |
| **ID della sub-organizzazione** | L'ID della sotto-organizzazione attualmente selezionata. Cambia quando passi a un'altra sotto-organizzazione. |

## Pianificare un'integrazione

Prima di configurare un'integrazione, individua quali sistemi devono scambiarsi dati e quali flussi di lavoro vuoi automatizzare. Usa una chiave API per sistema, così potrai disattivarne una senza disturbare le altre. Vedi [Risoluzione dei problemi comuni](troubleshooting-common-issues.md).

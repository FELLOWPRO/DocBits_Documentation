# Integrazione e SSO

La pagina **Integration & SSO** è il punto in cui gli amministratori consentono ad altri sistemi e provider di identità di connettersi a DocBits: le **API keys** danno a script, al vostro ERP o alle applicazioni partner accesso senza che un utente effettui il login, e il **single sign-on (SSO)** consente ai vostri utenti di accedere con il login aziendale. Aprirla in **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>La pagina Integration & SSO.</p></figcaption></figure>

| Sezione della pagina | A cosa serve | Dettagli |
|---|---|---|
| **API Key** | Creare, denominare, modificare, revocare ed eliminare le chiavi che altri sistemi usano per chiamare l'API DocBits | [Gestire le API keys](api-key-management.md), [Chiamate API ed esempi](api-calls-and-examples.md) |
| **ID** | Mostra il vostro **Org ID** e il **Sub Org ID** della sotto-organizzazione in cui state lavorando. Servono quando contattate l'assistenza o quando un'integrazione chiede la vostra organizzazione | sotto |
| **SSO Service Provider Settings** | I valori DocBits (Entity ID, SSO Url, SLO Url, certificato, metadati) che fornite al vostro provider di identità. Visibili agli amministratori | [Configurare il single sign-on (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Dove inserite il Tenant ID e caricate l'XML dei metadati del vostro provider di identità. Visibile agli amministratori | [Configurare l'Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| Campo | Descrizione |
|-------|-------------|
| **Org ID** | L'identificativo univoco della vostra organizzazione. |
| **Sub Org ID** | L'ID della sotto-organizzazione attualmente selezionata. Cambia quando si cambia di sotto-organizzazione. |

## Pianificare un'integrazione

Prima di configurare un'integrazione, stabilite quali sistemi devono scambiarsi dati e quali workflow volete automatizzare. Usate una API key per sistema, così potete disattivarne una senza disturbare le altre. Vedere [Gestire le API keys](api-key-management.md) e [Risolvere i problemi comuni](troubleshooting-common-issues.md).

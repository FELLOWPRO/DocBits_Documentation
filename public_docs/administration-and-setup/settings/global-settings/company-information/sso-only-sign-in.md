# Accesso solo tramite SSO

## Panoramica

Puoi limitare singoli utenti al **single sign-on (SSO)**. Un utente limitato accede tramite l'identity provider della tua organizzazione e non può più usare una password DocBits, una passkey o l'accesso con Microsoft, Google o LinkedIn.

Lo decidi per ogni utente. Tutti gli altri mantengono i metodi di accesso attuali, così almeno un amministratore può raggiungere DocBits se il tuo identity provider non è disponibile.

## Prima di iniziare

* Configura SAML per la tua organizzazione e provalo con un utente. Vedi [Configurazione del Single Sign-On (SSO)](../integration/configuring-single-sign-on-sso/README.md). Senza una configurazione SAML, DocBits rifiuta la limitazione.
* Preferisci essere guidato? L'assistente ti accompagna nella configurazione e può convertire più utenti in una volta: [Configurare l’SSO con il Settings Assistant](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Mantieni almeno un amministratore che possa accedere senza SSO. DocBits non consente di limitare l'ultimo.
* Non puoi limitare il tuo account, né un utente che appartiene anche a un'altra organizzazione. Le sotto-organizzazioni della tua organizzazione non contano come un'altra organizzazione.

## Limitare un utente all'SSO

1. Vai su **Impostazioni → Organizzazione e accesso → Utenti**.
2. Trova l'utente e scegli **Modifica** nel menu della riga.
3. Seleziona **È possibile accedere solo tramite SSO** e fai clic su **Salva**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-it.png" alt="Finestra Modifica utente con l'opzione È possibile accedere solo tramite SSO selezionata"><figcaption><p>La finestra Modifica utente con <strong>È possibile accedere solo tramite SSO</strong> selezionato.</p></figcaption></figure>

{% hint style="warning" %}
Il salvataggio termina le sessioni attive dell'utente. L'utente deve accedere di nuovo tramite il tuo identity provider.
{% endhint %}

L'elenco degli utenti contrassegna gli utenti limitati con **Solo SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-it.png" alt="Elenco degli utenti con l'etichetta Solo SSO accanto al nome di un utente"><figcaption><p>L'etichetta <strong>Solo SSO</strong> nell'elenco degli utenti.</p></figcaption></figure>

Per rimuovere la limitazione, deseleziona l'opzione e salva. L'utente può quindi accedere di nuovo con una password.

## Limitare automaticamente i nuovi utenti

DocBits può creare un account quando qualcuno accede per la prima volta tramite il tuo identity provider. Per limitare questi nuovi account all'SSO fin dall'inizio:

1. Vai su **Impostazioni → Organizzazione e accesso → Informazioni sulla società**.
2. Apri la sezione **Accesso solo tramite SSO**.
3. Attiva **I nuovi utenti che accedono tramite SSO possono utilizzare solo SSO** e fai clic su **Salva**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-it.png" alt="Sezione Accesso solo tramite SSO con l'interruttore I nuovi utenti che accedono tramite SSO possono utilizzare solo SSO"><figcaption><p>La sezione Accesso solo tramite SSO in Informazioni sulla società.</p></figcaption></figure>

L'interruttore non modifica gli utenti esistenti.

## Che cosa vedono gli utenti limitati

* Fanno clic su **Accedi con SSO** nella pagina di accesso e inseriscono il proprio indirizzo e-mail aziendale. DocBits li porta al tuo identity provider.
* Se provano ad accedere con una password, DocBits li invita a usare l'SSO.
* Se richiedono la reimpostazione della password, ricevono invece un'e-mail con un link all'accesso SSO.

## Pagine correlate

* [Modifica dei dati utente](../groups-users-and-permissions/users/modifying-user-details.md)
* [Autenticazione a due fattori (Admin)](two-factor-authentication.md)

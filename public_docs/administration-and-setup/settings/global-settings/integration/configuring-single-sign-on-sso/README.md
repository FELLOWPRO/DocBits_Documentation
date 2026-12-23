# Configurazione del Single Sign-On (SSO)

Con il single sign-on i tuoi utenti accedono a DocBits con le credenziali aziendali invece che con una password DocBits separata. DocBits agisce come service provider (SP) SAML; il tuo identity provider (IdP) garantisce l'identità dell'utente. Configuri entrambi i lati: fornisci al tuo IdP i valori di DocBits e fornisci a DocBits i metadati del tuo IdP.

Servono l'accesso amministrativo a DocBits e al tuo identity provider. Solo gli amministratori DocBits vedono le sezioni SSO.

{% hint style="warning" %}
Mantieni disponibile un accesso amministrativo esistente finché un utente di prova non ha effettuato correttamente l'accesso tramite SSO. Una configurazione errata può impedire agli utenti di accedere.
{% endhint %}

{% hint style="success" %}
**Consigliato:** lasciati guidare dall'assistente. Mostra ogni valore, controlla il file del provider, attende un accesso di prova e ti aiuta a rendere più sicuro l'accesso: [Configurare l’SSO con il Settings Assistant](set-up-sso-with-the-assistant.md).
{% endhint %}

## Scegliere il proprio identity provider

| Il tuo identity provider | Guida |
|---|---|
| Microsoft Entra ID | [Microsoft Entra SSO](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (con Infor ERP / SAP o un'interfaccia M3 più datata) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (il portale Infor più recente) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Un altro identity provider SAML 2.0 | Segui i passaggi generali qui sotto e [Configurazione del provider di servizi di identità](../identity-service-provider-configuration.md) |

Se non sei sicuro che il tuo tenant Infor usi Ming.le Portal V1 o il più recente Infor OS Portal V2, chiedilo al tuo amministratore Infor prima di iniziare.

## Aprire le impostazioni SSO

Accedi a DocBits come amministratore e apri **Impostazioni → Sistema e amministrazione → Integrazione e SSO**. La pagina ha due sezioni SSO: **Impostazioni del fornitore di servizi SSO** (i valori di DocBits per il tuo IdP) e **Impostazioni del fornitore di servizi di identità** (dove carichi i metadati del tuo IdP).

<figure><img src="../../../../../.gitbook/assets/dbdc-46-sso-service-provider-en-20261103.png" alt="Impostazioni del fornitore di servizi SSO con i campi di sola lettura Entity ID, SLO Url e SSO Url, un pulsante di copia per ogni campo e i pulsanti Scarica il certificato e Scarica i metadati"><figcaption><p><em>Immagine · inglese</em> — Impostazioni del fornitore di servizi SSO. Usa i valori della tua organizzazione.</p></figcaption></figure>

## Passaggi generali

1. **Leggi i valori del service provider DocBits.** DocBits mostra **Entity ID**, **SSO Url** e **SLO Url** come valori di sola lettura. Copiali, oppure usa i metadati SP, quando configuri l'applicazione DocBits presso il tuo IdP. Non inserire valori sostitutivi in questi campi DocBits. L'**Entity ID** identifica il service provider; l'**SSO Url** è l'endpoint che riceve la risposta SAML (l'URL di risposta o ACS); l'**SLO Url** è l'endpoint di single logout. Non confondere gli URL SSO e SLO.
2. **Scarica certificato e metadati se il tuo IdP li richiede.** **Scarica il certificato** e **Scarica i metadati** descrivono DocBits come service provider. Sono distinti dai metadati dell'IdP che carichi in DocBits al punto 4.
3. **Configura l'IdP.** Presso il tuo IdP configura DocBits con i valori del punto 1 o con i metadati SP scaricati. Usa il Tenant ID di DocBits se il tuo provider lo richiede.
4. **Carica i metadati del tuo IdP in DocBits.** Esporta dal tuo IdP i metadati XML SAML dell'applicazione configurata. In **Impostazioni del fornitore di servizi di identità** inserisci il **Tenant ID**, seleziona il file XML in **Caricare il file** e fai clic su **Configurare**. Non caricare al suo posto i metadati SP di DocBits scaricati.
5. **Prova.** Verifica che un utente di prova possa accedere a DocBits tramite l'IdP. Prova il single logout solo se sia il tuo IdP sia DocBits lo supportano ed è configurato su entrambi i lati. La disconnessione da DocBits non disconnette di per sé l'utente da tutte le altre applicazioni collegate.

## Raccomandazioni

* **Mantieni un accesso amministrativo funzionante** mentre configuri e provi l'SSO, e prova con un utente assegnato prima di passare tutti.
* **Limita gli utenti all'SSO** quando funziona, se non devono più usare una password DocBits. Vedi [Accesso solo tramite SSO](../../company-information/sso-only-sign-in.md).
* **Controlla la scadenza di certificato e metadati** presso il tuo identity provider. Quando il certificato viene rinnovato, esporta i nuovi metadati e importali di nuovo in Impostazioni del fornitore di servizi di identità.
* **Tratta certificati e metadati come riservati** e conservali dove possono accedervi solo gli amministratori.
* **Annota le modifiche** alle impostazioni SSO (chi, quando, quale file di metadati), così da poter tornare alla configurazione precedente se necessario.

## Pagine correlate

* [Configurazione del provider di servizi di identità](../identity-service-provider-configuration.md)
* [Risoluzione dei problemi comuni](../troubleshooting-common-issues.md)

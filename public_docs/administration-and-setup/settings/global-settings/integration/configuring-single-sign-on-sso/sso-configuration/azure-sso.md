---
description: Accedere a DocBits tramite Microsoft Entra ID con single sign-on SAML.
---

# Microsoft Entra SSO

Usa questa guida se la tua organizzazione vuole che gli utenti accedano a DocBits tramite Microsoft Entra ID. Serve un amministratore sia per DocBits sia per il tenant Microsoft Entra. Prova con un solo utente assegnato prima di cambiare l'accesso per tutti.

## 1. Ottenere i dettagli del service provider DocBits

In DocBits apri **Impostazioni → Sistema e amministrazione → Integrazione e SSO**. In **Impostazioni del fornitore di servizi SSO** scegli **Scarica i metadati** per ottenere l'XML dei metadati del service provider. Contiene l'Entity ID, l'URL dell'Assertion Consumer Service (ACS) e l'URL di single logout necessari per la configurazione di Entra. **Scarica il certificato** fornisce il certificato DocBits se il tuo identity provider lo richiede. Usa il file della tua organizzazione e del tuo ambiente; l'immagine nasconde i valori specifici dell'organizzazione.

I pulsanti di copia accanto a **ID entità**, **URL SSO** e **URL SLO** copiano i valori visualizzati. Prima di usarli, confronta ogni indirizzo completo con l'XML scaricato. Se un valore differisce, usa il valore corrispondente dei metadati e segnala la discrepanza. Mantieni schema, host e percorso completi, compreso ogni prefisso di percorso.

<figure><img src="../../../../../../.gitbook/assets/dbdc-191-sso-settings-en-20261030.png" alt="Impostazioni di DocBits Integrazione e SSO in inglese con Entity ID, URL SSO e SLO, download dei metadati, Tenant ID, importazione del file e Configure"><figcaption><p>Impostazioni SSO di DocBits in inglese: controlla i valori del service provider oppure scarica sopra i suoi metadati e il certificato; seleziona sotto l'XML dell'identity provider e configuralo. I valori specifici dell'organizzazione sono nascosti.</p></figcaption></figure>

## 2. Creare l'applicazione Microsoft Entra

Nell'[Microsoft Entra admin center](https://entra.microsoft.com/) crea un'**Enterprise application** con **New application → Create your own application** e l'opzione non-gallery. Apri **Single sign-on → SAML**. In **Basic SAML Configuration** usa l'Entity ID dei metadati DocBits (`EntityDescriptor` → `entityID`) come **Identifier (Entity ID)** di Microsoft. Usa l'indirizzo ACS (`AssertionConsumerService` → `Location`) come **Reply URL (ACS URL)**. Imposta l'URL di logout da `SingleLogoutService` → `Location` se la tua configurazione lo richiede. Verifica con il tuo amministratore delle identità eventuali URL di accesso aggiuntivi e requisiti sui claim.

Assegna un utente o gruppo di prova in **Users and groups**. La [guida Microsoft attuale alla configurazione SAML e all'assegnazione degli utenti](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) mostra i passaggi del portale Entra e spiega questi campi. Gli screenshot del portale Entra sono gestiti da Microsoft.

## 3. Importare in DocBits i metadati Microsoft

Nella configurazione SAML dell'applicazione Entra scarica **Federation Metadata XML**. Microsoft documenta questo file nella sua [guida ai metadati di federazione](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Torna in DocBits a **Impostazioni → Sistema e amministrazione → Integrazione e SSO → Impostazioni del fornitore di servizi di identità**. Inserisci il **Tenant ID** Microsoft. Nella riga **Caricare il file** usa **Importa** per selezionare il file Federation Metadata XML, poi seleziona **Configurare** per caricarlo e salvarlo. Seleziona il file XML prima di scegliere **Configurare**; il solo Tenant ID non basta. Mantieni disponibile un accesso amministrativo funzionante mentre provi l'SSO.

## 4. Provare l'accesso

Chiedi all'utente di prova assegnato di avviare una nuova sessione del browser e di accedere tramite l'account Microsoft configurato. Verifica che l'utente raggiunga l'organizzazione DocBits prevista e abbia l'accesso atteso. Se l'accesso non riesce, confronta Entity ID, URL ACS, tenant, assegnazioni, claim e metadati in entrambi i sistemi prima di modificare la configurazione.

**Guide correlate** · [Configurare il Single Sign-On (SSO)](../README.md) · [Collegare DocBits a Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)

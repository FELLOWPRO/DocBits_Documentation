# Configurazione del Provider di Servizi di Identità

Le **Impostazioni del fornitore di servizi di identità** indicano a DocBits quale identity provider (IdP) fa accedere i tuoi utenti. Configurale dopo aver registrato DocBits presso il tuo IdP, perché il file di metadati dell'IdP necessario qui è disponibile solo a quel punto. La sezione vale per ogni provider SAML, per esempio Microsoft Entra ID o Infor OS Portal.

**Dove:** Impostazioni → Sistema e amministrazione → Integrazione e SSO → Impostazioni del fornitore di servizi di identità. Serve l'accesso amministrativo.

<figure><img src="../../../../.gitbook/assets/image (199).png" alt="Impostazioni del fornitore di servizi di identità con il campo Tenant ID, la riga Caricare il file con il pulsante Importa e il pulsante Configurare"><figcaption><p>Impostazioni del fornitore di servizi di identità: Tenant ID, file di metadati e Configurare.</p></figcaption></figure>

## Campi

| Campo | Cosa inserire |
| --- | --- |
| **ID tenant** | L'identificatore del tenant del tuo identity provider, per esempio l'ID tenant Microsoft o l'ID tenant Infor. |
| **Caricare il file** | I metadati XML SAML esportati dal tuo identity provider. Usa **Importa** per selezionare il file. |
| **Configurare** | Carica il file insieme all'ID tenant e salva la configurazione. |

## Passaggi

1. Registra DocBits presso il tuo identity provider con i valori di **Impostazioni del fornitore di servizi SSO** (Entity ID, SSO Url, SLO Url oppure i metadati del service provider scaricati).
2. Esporta i metadati XML SAML dell'identity provider.
3. In DocBits inserisci l'**ID tenant**, seleziona il file XML con **Importa** e scegli **Configurare**. L'ID tenant da solo non basta; seleziona il file prima di scegliere **Configurare**.
4. Prova l'accesso con un utente assegnato.

Non caricare qui i metadati del service provider DocBits. Descrivono DocBits, non il tuo identity provider.

{% hint style="warning" %}
Un ID tenant o un file di metadati errato può impedire agli utenti di accedere tramite SSO. Tieni aperta una sessione amministrativa mentre configuri e provi, e prova con un utente prima di informare tutti.
{% endhint %}

Per le procedure complete vedi [Microsoft Entra SSO](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) e [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Le note generali sono in [Configurazione del Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md) e [Risoluzione dei problemi comuni](troubleshooting-common-issues.md).

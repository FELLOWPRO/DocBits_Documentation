# Configuration du fournisseur de services d'identité

Les **Identity Service Provider Settings** indiquent à DocBits quel fournisseur d'identité (IdP) authentifie vos utilisateurs. Configurez-les après avoir enregistré DocBits chez votre IdP, car le fichier de métadonnées de l'IdP dont vous avez besoin ici n'est disponible qu'à ce moment-là. La section s'applique à tout fournisseur SAML, par exemple Microsoft Entra ID ou Infor OS Portal.

**Où :** Paramètres → Système et administration → Integration & SSO → Identity Service Provider Settings. Vous avez besoin d'un accès administrateur.

<figure><img src="../../../../.gitbook/assets/image (83).png" alt="Identity Service Provider Settings avec le champ Tenant ID, la ligne Upload file avec le bouton Import et le bouton Configure"><figcaption><p>Identity Service Provider Settings : Tenant ID, fichier de métadonnées et Configure.</p></figcaption></figure>

## Champs

| Champ | Que saisir |
| --- | --- |
| **Tenant ID** | L'identifiant de tenant de votre fournisseur d'identité, par exemple l'ID de tenant Microsoft ou l'ID de tenant Infor. |
| **Upload file** | Le fichier XML de métadonnées SAML exporté depuis votre fournisseur d'identité. Utilisez **Import** pour sélectionner le fichier. |
| **Configure** | Téléverse le fichier avec le Tenant ID et enregistre la configuration. |

## Étapes

1. Enregistrez DocBits chez votre fournisseur d'identité avec les valeurs de **SSO Service Provider Settings** (Entity ID, SSO Url, SLO Url, ou les métadonnées du fournisseur de services téléchargées).
2. Exportez les métadonnées SAML XML du fournisseur d'identité.
3. Dans DocBits, saisissez le **Tenant ID**, sélectionnez le fichier XML avec **Import** et sélectionnez **Configure**. Un Tenant ID seul ne suffit pas ; sélectionnez le fichier avant de choisir **Configure**.
4. Testez la connexion avec un utilisateur affecté.

Ne téléversez pas ici les métadonnées du fournisseur de services DocBits. Elles décrivent DocBits, pas votre fournisseur d'identité.

{% hint style="warning" %}
Un Tenant ID ou un fichier de métadonnées erroné peut empêcher les utilisateurs de se connecter via SSO. Gardez une session d'administrateur ouverte pendant que vous configurez et testez, et testez avec un utilisateur avant d'informer tout le monde.
{% endhint %}

Pour les procédures complètes, voir [SSO Microsoft Entra](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) et [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). Des remarques générales figurent dans [Configurer l'authentification unique (SSO)](configuring-single-sign-on-sso/README.md) et [Dépannage des problèmes courants](troubleshooting-common-issues.md).

# Intégration et SSO

La page **Integration & SSO** est l'endroit où les administrateurs permettent à d'autres systèmes et fournisseurs d'identité de se connecter à DocBits : les **API keys** donnent aux scripts, à votre ERP ou aux applications partenaires un accès sans qu'un utilisateur se connecte, et le **single sign-on (SSO)** permet à vos utilisateurs de se connecter avec l'accès de l'entreprise. Ouvrez-la sous **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>La page Integration & SSO.</p></figcaption></figure>

| Section de la page | À quoi elle sert | Détails |
|---|---|---|
| **API Key** | Créer, nommer, modifier, révoquer et supprimer les clés que d'autres systèmes utilisent pour appeler l'API DocBits | [Gérer les API keys](api-key-management.md), [Appels API et exemples](api-calls-and-examples.md) |
| **ID** | Affiche votre **Org ID** et le **Sub Org ID** de la sous-organisation dans laquelle vous travaillez. Ils sont nécessaires lorsque vous contactez le support ou lorsqu'une intégration demande votre organisation | ci-dessous |
| **SSO Service Provider Settings** | Les valeurs DocBits (Entity ID, SSO Url, SLO Url, certificat, métadonnées) que vous donnez à votre fournisseur d'identité. Visibles pour les administrateurs | [Configurer le single sign-on (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Où vous saisissez le Tenant ID et téléversez le XML de métadonnées de votre fournisseur d'identité. Visible pour les administrateurs | [Configurer l'Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| Champ | Description |
|-------|-------------|
| **Org ID** | L'identifiant unique de votre organisation. |
| **Sub Org ID** | L'ID de la sous-organisation qui est actuellement sélectionnée. Il change lorsque vous changez de sous-organisation. |

## Planifier une intégration

Avant de configurer une intégration, déterminez quels systèmes doivent échanger des données et quels workflows vous voulez automatiser. Utilisez une API key par système, afin de pouvoir en désactiver une sans déranger les autres. Voir [Gérer les API keys](api-key-management.md) et [Résoudre les problèmes courants](troubleshooting-common-issues.md).

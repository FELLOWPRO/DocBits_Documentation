# Intégration et SSO

La page **Integration & SSO** permet aux administrateurs de laisser d'autres systèmes et des fournisseurs d'identité se connecter à DocBits : les **clés API** donnent à des scripts, à votre ERP ou à des applications partenaires un accès sans qu'un utilisateur se connecte, et l'**authentification unique (SSO)** permet à vos utilisateurs de se connecter avec l'identifiant de l'entreprise. Ouvrez-la sous **Paramètres → Système et administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-fr.png" alt="Page Integration et SSO avec les sections Clé API, ID, Paramètres du fournisseur de services SSO et Paramètres du fournisseur de services d'identité"><figcaption><p>La page Integration & SSO.</p></figcaption></figure>

| Section de la page | À quoi elle sert | Détails |
|---|---|---|
| **Clé API** | Créer, nommer, modifier, révoquer et supprimer les clés que d'autres systèmes utilisent pour appeler l'API DocBits | [Gestion des clés API](api-key-management.md), [Appels API et Exemples](api-calls-and-examples.md) |
| **ID** | Affiche votre **Org ID** et le **Sub Org ID** de la sous-organisation dans laquelle vous travaillez. Vous en avez besoin pour contacter le support ou lorsqu'une intégration demande votre organisation | ci-dessous |
| **Paramètres du fournisseur de services SSO** | Les valeurs DocBits (Entity ID, SSO Url, SLO Url, certificat, métadonnées) que vous remettez à votre fournisseur d'identité. Visible par les administrateurs | [Configuration de l'authentification unique (SSO)](configuring-single-sign-on-sso/README.md) |
| **Paramètres du fournisseur de services d'identité** | L'endroit où vous saisissez le Tenant ID et téléversez le fichier XML de métadonnées de votre fournisseur d'identité. Visible par les administrateurs | [Configuration du fournisseur de services d'identité](identity-service-provider-configuration.md) |

## ID

| Champ | Description |
|-------|-------------|
| **Org ID** | L'identifiant unique de votre organisation. |
| **Sub Org ID** | L'identifiant de la sous-organisation actuellement sélectionnée. Il change lorsque vous changez de sous-organisation. |

## Planifier une intégration

Avant de configurer une intégration, déterminez quels systèmes doivent échanger des données et quels flux de travail vous souhaitez automatiser. Utilisez une clé API par système, afin de pouvoir en désactiver une sans perturber les autres. Voir [Résolution des problèmes courants](troubleshooting-common-issues.md).

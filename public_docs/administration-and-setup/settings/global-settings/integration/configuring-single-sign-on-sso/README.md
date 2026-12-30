# Configurer l'authentification unique (SSO)

Avec l'authentification unique, vos utilisateurs se connectent à DocBits avec leur identifiant d'entreprise au lieu d'un mot de passe DocBits distinct. DocBits agit comme fournisseur de services SAML (SP) ; votre fournisseur d'identité (IdP) authentifie l'utilisateur. Vous configurez les deux côtés : vous donnez à votre IdP les valeurs de DocBits, et vous donnez à DocBits les métadonnées de votre IdP.

Vous avez besoin d'un accès administrateur à DocBits et à votre fournisseur d'identité. Seuls les administrateurs DocBits voient les sections SSO.

{% hint style="warning" %}
Conservez une connexion d'administrateur existante disponible jusqu'à ce qu'un utilisateur de test se soit connecté avec succès via SSO. Une configuration erronée peut empêcher les utilisateurs de se connecter.
{% endhint %}

{% hint style="success" %}
**Recommandé :** laissez l'assistant vous guider. Il affiche chaque valeur, vérifie le fichier du fournisseur, attend une connexion de test et vous aide à sécuriser la connexion : [Configurer le SSO avec l’assistant de paramètres](set-up-sso-with-the-assistant.md).
{% endhint %}

## Choisir votre fournisseur d'identité

| Votre fournisseur d'identité | Guide |
|---|---|
| Microsoft Entra ID | [SSO Microsoft Entra](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (avec Infor ERP / SAP ou une ancienne interface M3) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (le portail Infor plus récent) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Un autre fournisseur d'identité SAML 2.0 | Suivez les étapes générales ci-dessous et [Configuration du fournisseur de services d'identité](../identity-service-provider-configuration.md) |

Si vous ne savez pas si votre tenant Infor utilise Ming.le Portal V1 ou le plus récent Infor OS Portal V2, demandez à votre administrateur Infor avant de commencer.

## Ouvrir les paramètres SSO

Connectez-vous à DocBits en tant qu'administrateur et ouvrez **Paramètres → Système et administration → Integration & SSO**. La page comporte deux sections SSO : **SSO Service Provider Settings** (les valeurs DocBits pour votre IdP) et **Identity Service Provider Settings** (où vous téléversez les métadonnées de votre IdP).

<figure><img src="../../../../../.gitbook/assets/site-extra-sso-settings-fr.png" alt="Paramètres du fournisseur de services SSO avec les champs en lecture seule Entity ID, SLO Url et SSO Url, un bouton de copie pour chaque champ et les boutons Download Certificate et Download Metadata"><figcaption><p>Paramètres du fournisseur de services SSO. Utilisez les valeurs de votre propre organisation.</p></figcaption></figure>

## Étapes générales

1. **Lisez les valeurs du fournisseur de services DocBits.** DocBits affiche **Entity ID**, **SSO Url** et **SLO Url** en lecture seule. Copiez-les, ou utilisez les métadonnées du SP, lorsque vous configurez l'application DocBits chez votre IdP. Ne saisissez pas de valeurs de remplacement dans ces champs DocBits. **Entity ID** identifie le fournisseur de services ; **SSO Url** est le point de terminaison qui reçoit la réponse SAML (l'URL de réponse ou ACS) ; **SLO Url** est le point de terminaison de déconnexion unique. Ne confondez pas les URL SSO et SLO.
2. **Téléchargez le certificat et les métadonnées si votre IdP en a besoin.** **Download Certificate** et **Download Metadata** décrivent DocBits en tant que fournisseur de services. Ils sont distincts des métadonnées de l'IdP que vous téléversez dans DocBits à l'étape 4.
3. **Configurez l'IdP.** Chez votre IdP, configurez DocBits avec les valeurs de l'étape 1 ou les métadonnées du SP téléchargées. Utilisez le Tenant ID de DocBits si votre fournisseur l'exige.
4. **Téléversez les métadonnées de votre IdP dans DocBits.** Exportez les métadonnées SAML XML de l'application configurée depuis votre IdP. Dans **Identity Service Provider Settings**, saisissez le **Tenant ID**, sélectionnez le fichier XML sous **Upload file** et cliquez sur **Configure**. Ne téléversez pas à leur place les métadonnées du SP DocBits téléchargées.
5. **Testez.** Vérifiez qu'un utilisateur de test peut se connecter à DocBits via l'IdP. Ne testez la déconnexion unique que si votre IdP et DocBits la prennent en charge et qu'elle est configurée des deux côtés. Se déconnecter de DocBits ne déconnecte pas à lui seul l'utilisateur de toutes les autres applications connectées.

## Recommandations

* **Conservez une connexion d'administrateur fonctionnelle** pendant que vous configurez et testez le SSO, et testez avec un utilisateur affecté avant de basculer tout le monde.
* **Limitez les utilisateurs au SSO** une fois qu'il fonctionne, s'ils ne doivent plus utiliser de mot de passe DocBits. Voir [Connexion SSO uniquement](../../company-information/sso-only-sign-in.md).
* **Surveillez l'expiration du certificat et des métadonnées** chez votre fournisseur d'identité. Lorsque le certificat est renouvelé, exportez les nouvelles métadonnées et importez-les de nouveau sous Identity Service Provider Settings.
* **Traitez les certificats et les métadonnées comme confidentiels** et conservez-les à un endroit accessible uniquement aux administrateurs.
* **Consignez les modifications** des paramètres SSO (qui, quand, quel fichier de métadonnées) afin de pouvoir revenir à la configuration précédente si nécessaire.

## Pages associées

* [Configuration du fournisseur de services d'identité](../identity-service-provider-configuration.md)
* [Dépannage des problèmes courants](../troubleshooting-common-issues.md)

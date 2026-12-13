---
description: Se connecter à DocBits via Microsoft Entra ID avec l'authentification unique SAML.
---

# SSO Microsoft Entra

Utilisez ce guide si votre organisation souhaite que les utilisateurs se connectent à DocBits via Microsoft Entra ID. Vous avez besoin d'un administrateur à la fois pour DocBits et pour le tenant Microsoft Entra. Testez avec un utilisateur affecté avant de modifier la connexion pour tout le monde.

## 1. Obtenir les informations du fournisseur de services DocBits

Dans DocBits, ouvrez **Paramètres → Système et administration → Integration & SSO**. Sous **SSO Service Provider Settings**, choisissez **Download Metadata** pour obtenir le XML de métadonnées du fournisseur de services. Il contient l'Entity ID, l'URL de l'Assertion Consumer Service (ACS) et l'URL de déconnexion unique nécessaires à la configuration d'Entra. **Download Certificate** fournit le certificat DocBits si votre fournisseur d'identité le demande. Utilisez le fichier de votre propre organisation et de votre propre environnement ; l'image masque les valeurs propres à l'organisation.

Les boutons de copie à côté de **Entity ID**, **SSO Url** et **SLO Url** copient les valeurs affichées. Avant de les utiliser, comparez chaque adresse complète avec le XML téléchargé. Si une valeur diffère, utilisez la valeur correspondante des métadonnées et signalez l'écart. Conservez le schéma, l'hôte et le chemin complets, y compris tout préfixe de chemin.

<figure><img src="../../../../../../.gitbook/assets/site-extra-sso-settings-fr.png" alt="Paramètres Intégration et SSO de DocBits avec Entity ID, URL SSO et SLO, téléchargement des métadonnées, Tenant ID, import de fichier et Configure"><figcaption><p>Paramètres SSO de DocBits : consultez les valeurs du fournisseur de services ou téléchargez ses métadonnées et son certificat en haut ; sélectionnez le XML du fournisseur d'identité et configurez-le en bas. Les valeurs propres à l'organisation sont masquées.</p></figcaption></figure>

## 2. Créer l'application Microsoft Entra

Dans le [centre d'administration Microsoft Entra](https://entra.microsoft.com/), créez une **Enterprise application** avec **New application → Create your own application** et l'option hors galerie. Ouvrez **Single sign-on → SAML**. Dans **Basic SAML Configuration**, utilisez l'Entity ID des métadonnées DocBits (`EntityDescriptor` → `entityID`) comme **Identifier (Entity ID)** Microsoft. Utilisez l'adresse ACS (`AssertionConsumerService` → `Location`) comme **Reply URL (ACS URL)**. Définissez l'URL de déconnexion à partir de `SingleLogoutService` → `Location` si votre configuration l'exige. Vérifiez auprès de votre administrateur d'identité toute URL de connexion supplémentaire et les exigences relatives aux claims.

Affectez un utilisateur ou un groupe de test sous **Users and groups**. Le [guide actuel de Microsoft sur la configuration SAML et l'affectation des utilisateurs](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) présente les étapes du portail Entra et explique ces champs. Microsoft maintient les captures d'écran du portail Entra.

## 3. Importer les métadonnées Microsoft dans DocBits

Dans la configuration SAML de l'application Entra, téléchargez le **Federation Metadata XML**. Microsoft documente ce fichier dans son [guide des métadonnées de fédération](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Revenez dans DocBits à **Paramètres → Système et administration → Integration & SSO → Identity Service Provider Settings**. Saisissez le **Tenant ID** Microsoft. Dans la ligne **Upload file**, utilisez **Import** pour sélectionner le fichier Federation Metadata XML, puis sélectionnez **Configure** pour le téléverser et l'enregistrer. Sélectionnez le fichier XML avant de choisir **Configure** ; un Tenant ID seul ne suffit pas. Conservez une connexion d'administrateur fonctionnelle pendant vos tests du SSO.

## 4. Tester la connexion

Demandez à l'utilisateur de test affecté de démarrer une nouvelle session de navigateur et de se connecter avec le compte Microsoft configuré. Vérifiez que l'utilisateur accède à l'organisation DocBits prévue et dispose des accès attendus. Si la connexion échoue, comparez l'Entity ID, l'URL ACS, le tenant, les affectations, les claims et les métadonnées dans les deux systèmes avant de modifier la configuration.

**Guides associés** · [Configurer l’authentification unique (SSO)](../README.md) · [Connecter DocBits avec Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)

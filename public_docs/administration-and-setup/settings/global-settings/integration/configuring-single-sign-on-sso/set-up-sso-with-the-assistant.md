---
description: >-
  Laissez l’assistant de paramètres vous guider dans la configuration du SSO : valeurs, fichiers,
  une vraie connexion de test et, si vous le souhaitez, une connexion plus stricte ensuite.
---

# Configurer le SSO avec l’assistant de paramètres

L’assistant de paramètres vous guide pas à pas dans la configuration de l’authentification unique (SSO). Il affiche les valeurs DocBits dont vous avez besoin chez votre fournisseur d’identité, vérifie le fichier que vous recevez en retour, attend une vraie connexion de test, puis propose de sécuriser la connexion. Vous confirmez chaque étape que vous effectuez chez le fournisseur. DocBits ne modifie rien avant votre clic.

Vous préférez le faire à la main ? Voir [Configurer l’authentification unique (SSO)](README.md).

## Avant de commencer

* Vous êtes administrateur de votre organisation dans DocBits.
* Vous, ou un collègue, avez un accès administrateur au fournisseur d’identité : Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID ou un autre fournisseur SAML 2.0.
* Vous avez un utilisateur test avec la **même adresse e-mail** dans DocBits et chez le fournisseur.

## Démarrer la configuration

Ouvrez l’assistant de paramètres et demandez, par exemple :

* « Configurer le SSO »
* « Comment connecter le SSO Infor ? »
* « Les utilisateurs ne doivent se connecter qu’avec le SSO »

Cliquez ensuite sur **Configurer le SSO pas à pas** sous la réponse.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-fr.png" alt="Réponse de l’assistant de paramètres à une question sur le SSO avec le bouton Configurer le SSO pas à pas"><figcaption><p>L’assistant propose la configuration guidée sous sa réponse.</p></figcaption></figure>

Vous pouvez aussi ouvrir **Paramètres → Système et administration → Integration & SSO** et cliquer sur **Configurer le SSO avec l’assistant**. Le plus rapide : saisissez `/sso` dans le chat, et la configuration s’ouvre aussitôt.

L’assistant vous demande de confirmer ce que vous avez fait chez le fournisseur et marque d’une coche chaque étape terminée. Cliquez sur une étape terminée pour la revoir. Vous pouvez vous arrêter à tout moment : l’assistant reprend à l’étape où vous vous êtes arrêté.

{% hint style="info" %}
Si vous voyez _La configuration SSO n’est pas encore disponible pour cette organisation_, utilisez le [guide manuel](README.md).
{% endhint %}

## Exemple : connecter Infor OS Portal V2

Dans cet exemple, Anna est l’administratrice d’une entreprise de démonstration et Ben est l’utilisateur test.

### 1. Choisir le fournisseur

Sélectionnez **Infor OS Portal V2** et cliquez sur **Suivant**. Toutes les étapes, tous les noms de champs et tous les chemins de menu qui suivent dépendent de ce choix.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-fr.png" alt="Choix du fournisseur avec Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID et Un autre fournisseur SAML"><figcaption><p>Choisissez le fournisseur d’identité de votre organisation.</p></figcaption></figure>

### 2. Obtenir les valeurs de DocBits

L’assistant affiche l’**ID d’entité**, l’**URL SSO** et l’**URL SLO** de votre organisation, et propose le certificat et les métadonnées sous forme de fichiers.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-fr.png" alt="Valeurs DocBits avec ID d’entité, URL SSO et URL SLO et les liens Télécharger le certificat et Télécharger les métadonnées"><figcaption><p>Les valeurs et les fichiers DocBits pour votre fournisseur.</p></figcaption></figure>

### 3. Créer DocBits dans Infor

L’assistant indique le chemin de menu dans Infor et liste chaque champ avec sa valeur. Copiez chaque valeur dans le champ du même nom et utilisez le certificat téléchargé comme **Signing Certificate**. Lorsque le fournisseur de services est enregistré dans Infor, cliquez sur **Oui, créé**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-fr.png" alt="Tableau avec les champs Infor, la valeur DocBits de chaque champ et des boutons de copie, le texte d’aide étant ouvert"><figcaption><p>Chaque champ Infor avec sa valeur DocBits. <strong>J’ai besoin d’aide</strong> ouvre une explication.</p></figcaption></figure>

{% hint style="info" %}
Les noms des champs et les chemins de menu sont affichés en anglais, tels que le fournisseur les utilise. Sous chaque champ, vous pouvez lire ce qu’il signifie.
{% endhint %}

### 4. Exporter les métadonnées dans Infor

Dans Infor, ouvrez le fournisseur de services enregistré et choisissez **View → Export SAML Metadata**. Enregistrez le fichier et cliquez sur **Oui, exporté**.

### 5. Importer les métadonnées dans DocBits

Saisissez l’**ID de locataire** et choisissez le fichier de l’étape 4. DocBits vérifie le fichier et affiche l’émetteur, l’adresse de connexion et la date d’expiration du certificat. Cliquez sur **Enregistrer les métadonnées** s’ils sont corrects.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-fr.png" alt="Résultat de la vérification du fichier avec l’émetteur, l’adresse de connexion et la date d’expiration du certificat, et le bouton Enregistrer les métadonnées"><figcaption><p>DocBits vérifie le fichier avant que vous l’enregistriez.</p></figcaption></figure>

Si vous choisissez le mauvais fichier, l’assistant vous le signale. La confusion la plus fréquente concerne le fichier DocBits de l’étape 2 :

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-fr.png" alt="Message indiquant que le fichier choisi est le fichier DocBits de l’étape 2 et que les métadonnées du fournisseur sont nécessaires"><figcaption><p>Le fichier DocBits a été choisi au lieu du fichier Infor.</p></figcaption></figure>

Vous pouvez annuler l’importation pendant 15 minutes avec **Annuler**.

### 6. Domaine SSO

Le domaine SSO est la partie des adresses e-mail de vos utilisateurs située après le @, par exemple _entreprise.com_. **DocBits le saisit et le confirme**, cette étape ne vous retarde donc pas. Si le domaine manque, contactez le support DocBits.

### 7. Affecter l’utilisateur test

Donnez à Ben l’accès à DocBits dans Infor et cliquez sur **Oui, affecté**.

### 8. Tester la connexion

Copiez le lien de connexion et ouvrez-le dans une **fenêtre privée**, afin que votre propre session reste ouverte. Ben se connecte avec l’identifiant de l’entreprise. L’assistant détecte la connexion tout seul.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-fr.png" alt="Étape de test avec le lien de connexion et le message indiquant que l’assistant attend la connexion de test"><figcaption><p>L’assistant attend une vraie connexion.</p></figcaption></figure>

Si aucune connexion n’arrive dans les cinq minutes, l’assistant liste les causes habituelles. Voir [Si le test ne fonctionne pas](#si-le-test-ne-fonctionne-pas).

### 9. Ajouter la vignette du portail (facultatif)

Uniquement pour Infor OS Portal V2 : ajoutez DocBits comme vignette. Utilisez l’adresse DocBits habituelle, pas l’URL SSO. Si vous n’avez pas besoin de vignette, cliquez sur **Continuer (ajoutée ou pas nécessaire)**.

### 10. Confirmer le résultat

L’assistant indique qui s’est connecté et quand. Si c’est correct, cliquez sur **Oui, c’est correct**. Le SSO est maintenant configuré.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-fr.png" alt="Confirmation que le SSO fonctionne, avec le nom de l’utilisateur test et l’heure de la connexion"><figcaption><p>La connexion de test est arrivée.</p></figcaption></figure>

## Sécuriser la connexion

Après la confirmation, l’assistant propose quatre points. Chacun est facultatif.

| Point | Effet |
|---|---|
| **Administrateurs de secours** | Indique quels administrateurs peuvent toujours se connecter avec un mot de passe. Il doit en rester au moins un, afin que vous puissiez accéder à DocBits si votre fournisseur est indisponible. |
| **SSO uniquement** | Les utilisateurs sélectionnés ne peuvent plus utiliser de mot de passe. |
| **Nouveaux utilisateurs** | Les nouveaux utilisateurs qui se connectent par SSO ne peuvent utiliser que le SSO dès le départ. |
| **Double authentification obligatoire** | Les utilisateurs doivent configurer la double authentification. |

**Exemple.** Anna veut que tout le monde, sauf les administrateurs de secours, utilise uniquement le SSO :

1. Sous **SSO uniquement**, elle clique sur **Basculer**. Les administrateurs de secours sont déjà cochés : une coche signifie que l’utilisateur **conserve** son mot de passe.
2. Elle clique sur **Aperçu**. L’assistant liste chaque utilisateur qui sera basculé et indique pourquoi un utilisateur ne peut pas l’être, par exemple parce qu’il appartient aussi à une autre organisation.
3. Elle clique sur **Oui, exécuter**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-fr.png" alt="Les quatre points pour une connexion sécurisée avec un aperçu qui bascule deux utilisateurs sur SSO uniquement"><figcaption><p>L’aperçu nomme chaque utilisateur avant tout changement.</p></figcaption></figure>

{% hint style="warning" %}
Les utilisateurs que vous basculez sur « SSO uniquement » sont déconnectés immédiatement. Ils se connectent ensuite via votre fournisseur d’identité.
{% endhint %}

Vous pouvez annuler la modification pendant 15 minutes avec **Annuler la modification**. Ensuite, modifiez les utilisateurs un par un comme décrit dans [Connexion SSO uniquement](../../company-information/sso-only-sign-in.md).

À la fin, l’assistant affiche un résumé de ce qui est actif et de ce qui reste à faire.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-fr.png" alt="Résumé SSO avec le nombre d’utilisateurs en SSO uniquement, les administrateurs de secours et le réglage pour les nouveaux utilisateurs"><figcaption><p>Le résumé à la fin de la configuration.</p></figcaption></figure>

## Différences avec les autres fournisseurs

| Fournisseur | Ce qui change |
|---|---|
| Infor Ming.le Portal V1 | Le chemin de menu à l’étape 3 est **User Management → Security Administration → Service Provider**. Il n’y a pas d’étape de vignette. |
| Microsoft Entra ID | Vous créez une application d’entreprise avec connexion SAML. À l’étape 4, vous téléchargez **Federation Metadata XML**. Il n’y a pas d’étape de vignette. |
| Un autre fournisseur SAML | Les noms des champs peuvent différer. Cherchez « IdP metadata » ou « SAML metadata » pour obtenir le fichier de l’étape 5. |

## Si le test ne fonctionne pas

| Cause | Que faire |
|---|---|
| L’URL SSO et l’URL SLO sont inversées | Comparez les deux champs chez le fournisseur avec l’étape 3. |
| Le mauvais fichier a été importé | Cliquez sur **Importer un autre fichier de métadonnées** et choisissez le fichier du fournisseur. |
| L’adresse e-mail est différente | Utilisez la même adresse pour l’utilisateur dans DocBits et chez le fournisseur. |
| L’utilisateur n’est pas affecté | Donnez à l’utilisateur l’accès à DocBits chez le fournisseur. |

## Pages associées

* [Configurer l’authentification unique (SSO)](README.md)
* [Connexion SSO uniquement](../../company-information/sso-only-sign-in.md)
* [Assistant de paramètres : ce que peut faire le chat](../../../settings-assistant/settings-assistant-chat.md)

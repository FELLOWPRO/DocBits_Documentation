# Connexion SSO uniquement

## Aperçu

Vous pouvez limiter certains utilisateurs à l'**authentification unique (SSO)**. Un utilisateur limité se connecte via le fournisseur d'identité de votre organisation et ne peut plus utiliser de mot de passe DocBits, de clé d'accès, ni de connexion Microsoft, Google ou LinkedIn.

Vous en décidez pour chaque utilisateur. Tous les autres conservent leurs moyens de connexion actuels, afin qu'au moins un administrateur puisse accéder à DocBits si votre fournisseur d'identité est indisponible.

## Avant de commencer

* Configurez SAML pour votre organisation et testez-le avec un utilisateur. Voir [Configurer l'authentification unique (SSO)](../integration/configuring-single-sign-on-sso/README.md). Sans configuration SAML, DocBits refuse la restriction.
* Vous préférez être guidé ? L'assistant vous accompagne dans la configuration et peut basculer plusieurs utilisateurs à la fois : [Configurer le SSO avec l’assistant de paramètres](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Conservez au moins un administrateur qui peut se connecter sans SSO. DocBits ne permet pas de limiter le dernier.
* Vous ne pouvez pas limiter votre propre compte, ni un utilisateur qui appartient aussi à une autre organisation. Les sous-organisations de votre propre organisation ne comptent pas comme une autre organisation.

## Limiter un utilisateur au SSO

1. Accédez à **Paramètres → Organisation et accès → Utilisateurs**.
2. Trouvez l'utilisateur et choisissez **Éditer** dans le menu de la ligne.
3. Cochez **Connexion uniquement possible via l'authentification unique (SSO).** et cliquez sur **Enregistrer**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-fr.png" alt="Boîte de dialogue Modifier l'utilisateur avec l'option de connexion uniquement par SSO cochée"><figcaption><p>La boîte de dialogue Modifier l'utilisateur avec l'option de connexion uniquement par SSO cochée.</p></figcaption></figure>

{% hint style="warning" %}
L'enregistrement met fin aux sessions en cours de l'utilisateur. Celui-ci doit se reconnecter via votre fournisseur d'identité.
{% endhint %}

La liste des utilisateurs signale les utilisateurs limités par **SSO uniquement**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-fr.png" alt="Liste des utilisateurs avec l'étiquette SSO uniquement à côté du nom d'un utilisateur"><figcaption><p>L'étiquette <strong>SSO uniquement</strong> dans la liste des utilisateurs.</p></figcaption></figure>

Pour lever la restriction, décochez l'option et enregistrez. L'utilisateur peut alors se reconnecter avec un mot de passe.

## Limiter automatiquement les nouveaux utilisateurs

DocBits peut créer un compte lorsqu'une personne se connecte pour la première fois via votre fournisseur d'identité. Pour limiter ces nouveaux comptes au SSO dès le départ :

1. Accédez à **Paramètres → Organisation et accès → Informations sur l'entreprise**.
2. Ouvrez la section **Connexion SSO uniquement**.
3. Activez **Les nouveaux utilisateurs qui se connectent via l'authentification unique (SSO) ne peuvent utiliser que l'authentification unique.** et cliquez sur **Enregistrer**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-fr.png" alt="Section Connexion SSO uniquement avec l'interrupteur pour les nouveaux utilisateurs"><figcaption><p>La section Connexion SSO uniquement dans les informations sur l'entreprise.</p></figcaption></figure>

L'interrupteur ne modifie pas les utilisateurs existants.

## Ce que voient les utilisateurs limités

* Ils cliquent sur **Se connecter avec l'authentification unique** sur la page de connexion et saisissent leur adresse e-mail professionnelle. DocBits les redirige vers votre fournisseur d'identité.
* S'ils essaient de se connecter avec un mot de passe, DocBits les invite à utiliser le SSO.
* S'ils demandent la réinitialisation de leur mot de passe, ils reçoivent à la place un e-mail contenant un lien vers la connexion SSO.

## Pages associées

* [Modification des détails de l'utilisateur](../groups-users-and-permissions/users/modifying-user-details.md)
* [Authentification à deux facteurs (Admin)](two-factor-authentication.md)

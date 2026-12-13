# Accéder à DocBits et se connecter

Cette page explique comment obtenir un compte DocBits et comment vous connecter :

* [Se connecter avec un compte existant](#se-connecter-avec-un-compte-existant) — les champs de l'écran de connexion et le sélecteur de région.
* [Inscription](#inscription) — créez votre propre compte DocBits.
* [Mot de passe oublié](#mot-de-passe-oublie) — réinitialisez votre mot de passe avec un lien de réinitialisation.
* [Premier mot de passe pour les comptes créés par un administrateur](#premier-mot-de-passe-pour-les-comptes-crees-par-un-administrateur) — définissez le premier mot de passe d'un compte créé pour vous par votre administrateur.

L'authentification à deux facteurs, les passkeys et la deuxième étape de connexion sont décrites dans [Authentification à deux facteurs (2FA)](../../security/two-factor-authentication.md). Utilisez le menu des langues en haut à droite de ces formulaires si vous avez besoin d'une autre langue d'affichage.

## Se connecter avec un compte existant

Ouvrez l'adresse web DocBits fournie à votre organisation — par exemple `https://app.docbits.com` — et connectez-vous sur l'écran de connexion.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/getting-access-login-en-20261107.png" alt="Écran de connexion DocBits en anglais avec les champs E-Mail et Password vides, Remember me, le sélecteur Auth region réglé sur Europe, Log In, Sign in with a passkey, Sign in with Google et Sign in with Microsoft"><figcaption><p><em>Illustration · anglais</em> — L'écran de connexion : e-mail et mot de passe, Remember me, le sélecteur Auth region, Log In, la passkey et les boutons de connexion Google et Microsoft.</p></figcaption></figure>

<!-- Shared English screenshot, do not re-shoot: public_docs/.gitbook/assets/getting-access-login-en-20261107.png -->

1. **E-Mail** — l'adresse avec laquelle votre compte DocBits a été créé.
2. **Password** — votre mot de passe DocBits. L'icône en forme d'œil dans le champ affiche ou masque ce que vous avez saisi.
3. **Remember me** — préremplit votre adresse e-mail la prochaine fois que vous ouvrez l'écran de connexion.
4. **Auth region** — DocBits fonctionne dans deux régions, **Europe** et **United States**, et chacune dispose de son propre service de connexion. Le sélecteur apparaît sur les déploiements qui utilisent les deux (production, dev et sandbox). DocBits présélectionne votre dernier choix, sinon la région correspondant au fuseau horaire de votre ordinateur, sinon Europe. Si votre compte a été créé dans l'autre région, sélectionnez-la ici avant de cliquer sur **Log In**.
5. Cliquez sur **Log In**.

Sous les champs de mot de passe :

* **Sign in with a passkey** — apparaît lorsque votre navigateur prend en charge les passkeys. Elle vous connecte sans votre mot de passe. Voir [Connexion sans mot de passe](../../security/two-factor-authentication.md).
* **Sign in with Google** et **Sign in with Microsoft** — pour les organisations qui utilisent l'authentification unique avec ces fournisseurs. Le fournisseur d'identité gère la connexion, le mot de passe DocBits et l'exigence de double facteur DocBits ne s'appliquent donc pas.
* **Forgot password?** — voir [Mot de passe oublié](#mot-de-passe-oublie) ci-dessous.
* **Register** — voir [Inscription](#inscription) ci-dessous.

{% hint style="info" %}
Choisissez l'**Auth region** utilisée par votre organisation avant de cliquer sur **Log In** : ce choix détermine quel service de connexion de la région reçoit vos identifiants. En cas de doute, demandez à votre administrateur.
{% endhint %}

## Inscription

Vous pouvez créer vous-même un compte DocBits sur la page d'inscription. Ouvrez-la depuis le lien **Register** sur l'écran de connexion, ou accédez à `https://app.docbits.com/register` (utilisez l'adresse web communiquée à votre organisation).

<figure><img src="../../.gitbook/assets/dbdc-8-register-native-fr-20261101.png" alt="Formulaire français d’inscription DocBits avec cinq champs vides, reCAPTCHA non coché, conditions générales, Commencer, Google, Microsoft et Se connecter"><figcaption><p>Inscription : renseignez Prénom, Nom de famille, E-mail, Mot de passe et Confirmer le mot de passe. Résolvez reCAPTCHA s’il apparaît, acceptez les conditions générales et choisissez Commencer. Se connecter revient à la connexion.</p></figcaption></figure>

Remplissez le formulaire :

1. **First name** et **Last name** — votre nom tel qu'il doit apparaître dans DocBits.
2. **E-Mail** — votre adresse e-mail professionnelle. C'est votre identifiant de connexion.
3. **Password** et **Confirm password** — voir les règles de mot de passe ci-dessous. Une liste de contrôle sous le champ du mot de passe indique quelles règles votre mot de passe remplit déjà.
4. Si la page affiche un widget **reCAPTCHA**, complétez-le. Le widget n'apparaît que lorsque le déploiement DocBits de votre organisation dispose d'une protection contre les robots.
5. Cochez la case pour confirmer que vous acceptez les **Terms and Conditions**.
6. Cliquez sur **Get Started**. Si vous avez déjà un compte, cliquez sur **Login** en bas pour revenir à la page de connexion. **Visit website** ouvre le site web de DocBits pour obtenir des informations sur le produit.

Utilisez l'icône en forme d'œil à côté d'un champ de mot de passe pour afficher ou masquer les caractères saisis.

### Règles de mot de passe

Votre mot de passe doit :

* contenir entre **8 et 20 caractères**,
* contenir au moins une lettre **majuscule** et une lettre **minuscule**,
* contenir au moins un **chiffre**,
* contenir au moins un **caractère spécial** (`!@#$%^&*()_+=\[{]\};:,.<>?/\|~-`).

Seules les lettres, les chiffres et ces caractères spéciaux sont autorisés.

### S'inscrire avec Google ou Microsoft

Au lieu d'un mot de passe, vous pouvez cliquer sur le bouton **Google** ou **Microsoft** sous **Or sign up with**. DocBits crée votre compte via votre fournisseur d'identité, et vous vous connecterez plus tard de la même manière.

### Confirmer votre adresse e-mail

Après avoir soumis le formulaire, DocBits affiche une page de confirmation et envoie un **e-mail de vérification** à l'adresse que vous avez saisie. Ouvrez l'e-mail et cliquez sur le lien qu'il contient — il vous amène à une page de confirmation qui vérifie votre adresse. Si l'e-mail n'arrive pas, la page de confirmation propose une option de **renvoi**. Une fois l'adresse vérifiée, cliquez sur **Sign in** et connectez-vous avec votre e-mail et votre mot de passe.

## Mot de passe oublié

DocBits stocke les mots de passe sous forme de hachages salés à sens unique. Un mot de passe existant ne peut pas être récupéré à partir de son hachage ; cette procédure en définit donc un nouveau. Voir [Stockage sécurisé des identifiants](../../security/secure-storage-of-credentials.md).

Si vous avez oublié votre mot de passe :

1. Sur l'écran de connexion, cliquez sur **Forgot password?**.
2. Sur la page **Forgot Password**, saisissez votre adresse **E-Mail** et cliquez sur **Reset Password**. Si un widget reCAPTCHA est affiché, complétez-le d'abord.

   <figure><img src="../../.gitbook/assets/dbdc-8-forget-password-native-fr-20261101.png" alt="Formulaire français Mot de passe oublié avec le champ E-mail vide, reCAPTCHA non coché, Réinitialiser le mot de passe et Retour à la connexion"><figcaption><p>Saisissez votre E-mail et choisissez Réinitialiser le mot de passe pour demander un lien, ou utilisez Retour à la connexion. Résolvez reCAPTCHA lorsqu’il apparaît.</p></figcaption></figure>

   Si vous ne souhaitez pas réinitialiser votre mot de passe, cliquez sur **Back to Login** pour revenir à la page de connexion.

3. DocBits vous envoie par e-mail un **lien de réinitialisation de mot de passe**. Ouvrez l'e-mail et cliquez sur le lien — il ouvre la page de réinitialisation.
4. Saisissez votre **nouveau mot de passe deux fois**. Les mêmes règles de mot de passe que lors de l'[inscription](#regles-de-mot-de-passe) s'appliquent, et une liste de contrôle indique les règles déjà remplies.
5. Cliquez sur **Reset Password**. DocBits confirme la modification et vous ramène à l'écran de connexion, où vous pouvez vous connecter avec le nouveau mot de passe.

{% hint style="info" %}
Les liens de réinitialisation expirent après un court délai. Si le lien ne fonctionne plus, recommencez les étapes ci-dessus pour en demander un nouveau.
{% endhint %}

## Premier mot de passe pour les comptes créés par un administrateur

Lorsque votre administrateur vous ajoute comme utilisateur (voir [Utilisateurs](../../administration-and-setup/settings/global-settings/groups-users-and-permissions/users/README.md)), vous recevez un e-mail avec vos identifiants de connexion et un lien pour définir votre **premier mot de passe**. Le lien ouvre la page **Set Password** :

<figure><img src="../../.gitbook/assets/dbdc-8-set-password-native-fr-20261101.png" alt="Formulaire français Définir le mot de passe avec le message de bienvenue, les deux champs vides, les icônes d’œil, Définir le mot de passe et Aller à la connexion"><figcaption><p>Définition du premier mot de passe d’un compte créé par un administrateur : renseignez Mot de passe et Confirmer le mot de passe, puis choisissez Définir le mot de passe. Aller à la connexion revient à l’identification.</p></figcaption></figure>

1. Cliquez sur le lien dans l'e-mail d'invitation. La page vous accueille avec « Bienvenue sur DocBits ! Votre compte a été créé. Veuillez définir votre mot de passe pour commencer. »
2. Saisissez votre mot de passe deux fois — les mêmes [règles de mot de passe](#regles-de-mot-de-passe) s'appliquent.
3. Cliquez sur **Set Password**. Vous pouvez ensuite vous connecter avec votre e-mail et ce mot de passe.

Les icônes en forme d'œil affichent ou masquent ce que vous avez saisi. Si vous partez avant de définir un mot de passe, **Go to Login** ramène à la page de connexion.

Le lien est lié à votre compte et ne fonctionne qu'une seule fois. S'il expire avant que vous ne l'utilisiez, demandez à votre administrateur de renvoyer l'invitation ou utilisez **Forgot password?** avec votre adresse e-mail.

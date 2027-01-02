# Connecter une boîte aux lettres Microsoft 365 avec votre propre application Entra (Tenant)

Utilisez ce guide pour connecter une boîte aux lettres Microsoft 365 appartenant à l'organisation via une application Microsoft Entra que vous enregistrez et contrôlez vous-même (**OAuth Office365 - Tenant**). Cela diffère de l'option standard **OAuth Office365**, dans laquelle un utilisateur se connecte avec un code d'appareil et où aucune application Entra propre n'est nécessaire ; voir [Importation](README.md#ajouter-une-nouvelle-connexion-oauth-office365). Un administrateur doit avoir accès au tenant Entra concerné et à l'organisation DocBits correspondante. Convenez de la boîte aux lettres, de la destination des documents et du responsable des identifiants avant d'activer l'importation.

## 1. Préparer l'application Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

Dans le [centre d'administration Microsoft Entra](https://entra.microsoft.com/), ouvrez **Identity → Applications → App registrations → New registration** dans le tenant concerné. Choisissez un nom reconnaissable et le type de compte approuvé par votre administrateur d'identité. Une application utilisée uniquement au sein de votre organisation utilise normalement l'option de compte à tenant unique. Notez son **Directory (tenant) ID** et son **Application (client) ID**. Suivez les [instructions d'enregistrement actuelles](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) de Microsoft pour les étapes du portail.

Le formulaire de tenant DocBits demande un secret client. Sous **Certificates & secrets**, créez le secret en respectant la politique d'expiration approuvée et notez sa **Value** tant qu'elle est disponible. Conservez-la en lieu sûr et désignez un responsable de sa rotation avant l'expiration. Saisissez cette valeur dans **Valeur de l'application client** dans DocBits. Ne laissez aucun secret apparaître dans des captures d'écran, des tickets ou la documentation.

Laissez désactivés les flux de client public pour cette configuration basée sur un secret, sauf si votre administrateur d'identité a établi une exigence distincte. Les [indications de Microsoft sur le type de client](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) expliquent pourquoi les applications de client public ne peuvent pas conserver des secrets d'application en toute sécurité.

## 2. Approuver l'autorisation et le périmètre de la boîte aux lettres

Demandez à l'administrateur Microsoft 365 d'approuver les opérations de messagerie et le périmètre de boîte aux lettres pour cette application. L'**autorisation d'application Mail.ReadWrite** de Microsoft Graph permet d'accéder au courrier et de le modifier sans utilisateur connecté, et nécessite le consentement d'un administrateur. Mail.ReadWrite n'accorde pas l'autorisation d'envoyer du courrier ; les fonctions d'envoi nécessitent un examen d'autorisation distinct.

{% hint style="warning" %}
Une autorisation d'application Mail.ReadWrite non restreinte couvre les boîtes aux lettres de toute l'organisation. Limitez-la à la boîte aux lettres concernée avant d'activer la source.
{% endhint %}

Voir la [référence des autorisations Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Examinez avec l'administrateur Exchange l'accès restreint aux boîtes aux lettres à l'aide de [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). Les autorisations Entra et les autorisations RBAC Exchange se cumulent : l'ajout d'une autorisation RBAC restreinte seule ne réduit pas une autorisation Entra existante valable pour tout le tenant. Demandez à l'administrateur de confirmer l'accès effectif à la boîte aux lettres concernée avant d'activer la source.

## 3. Configurer la connexion de tenant dans DocBits

Ouvrez **Paramètres** → **Traitement des documents** → **Importer** → **Importation d'e-mails** dans l'organisation DocBits concernée et sélectionnez **Nouveau**.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-fr.png" alt="Carte Importation d'e-mails avec Nouveau, le bouton du journal d'importation et la liste des connexions"><figcaption><p>La carte <strong>Importation d'e-mails</strong> : <strong>Nouveau</strong> lance l'assistant de connexion. Les noms de boîte aux lettres et les adresses sont des valeurs d'exemple.</p></figcaption></figure>

Dans **Protocole**, sélectionnez **OAuth Office365 - Tenant**. Choisissez la destination sous **Routage des documents**. Dans **Configuration du locataire Azure**, saisissez les informations fournies par votre administrateur.

| Champ DocBits | À saisir |
| --- | --- |
| ID du locataire | Directory (tenant) ID du tenant Entra concerné. |
| ID de l'application client | Application (client) ID de l'application enregistrée. |
| Valeur de l'application client | La valeur (Value) du secret client de cet enregistrement. |
| Type de locataire | L'environnement cloud du tenant, par exemple Commercial ou GCC High. Sélectionnez la valeur qui correspond à votre cloud Microsoft 365 ; la liste déroulante de DocBits propose les types disponibles. |

<figure><img src="../../../../.gitbook/assets/o365-tenant-wizard-fr-20270102.png" alt="Formulaire OAuth Office365 - Tenant avec trois champs vides pour les identifiants et les boutons Test de connexion, Enregistrer et Annuler."><figcaption><p>Dans cet exemple, les documents sont acheminés vers DocBits et le type de locataire sélectionné est Commercial. Les trois champs réservés aux identifiants sont vides.</p></figcaption></figure>

Cliquez sur **Test de connexion** pour contacter le service configuré avec les identifiants autorisés du locataire. Si le test réussit, cliquez sur **Enregistrer** pour sauvegarder la configuration. Le test seul ne confirme pas l’importation d’un message ou d’un document. Pour quitter le formulaire sans enregistrer, cliquez sur **Annuler** ou fermez la fenêtre.

## 4. Vérifier la source enregistrée

Pour un déploiement autorisé, utilisez une boîte aux lettres de test désignée et une pièce jointe d'exemple inoffensive. Après avoir enregistré la source, envoyez un message de test à cette boîte aux lettres, examinez la liste Importation d’e-mails et les journaux d'importation, et vérifiez que le document arrive à la destination sélectionnée. Examinez avec l'administrateur les options de boîte aux lettres partagée et de déplacement des messages si nécessaire. Consignez dans le manuel d'exploitation interne la route, la boîte aux lettres et le responsable de l'expiration du secret, sans le secret.

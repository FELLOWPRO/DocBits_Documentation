# Importation

## Aperçu

Utilisez **Import** pour configurer la manière dont les documents parviennent automatiquement dans DocBits, sans téléversement manuel : depuis un serveur FTP/SFTP, depuis une boîte aux lettres connectée ou par e-mail à l'adresse entrante DocBits. Vous avez besoin d'un compte administrateur pour créer une connexion. Vérifiez l'organisation et l'environnement actuels avant de saisir les détails de connexion.

| Si vos documents... | Utilisez |
| --- | --- |
| sont déposés sous forme de fichiers sur un serveur FTP, FTPS ou SFTP | [FTP Import](#ftp-import) |
| arrivent dans une boîte aux lettres que vous possédez (IMAP ou Microsoft 365) | [Email Import](#email-import) |
| peuvent simplement être envoyés à une adresse DocBits par des expéditeurs approuvés | [Inbound Emails](#inbound-emails) |

<figure><img src="../../../../.gitbook/assets/import-settings-overview-fr-20261109.png" alt="Page des paramètres d'importation avec la liste FTP Import et la liste Email Import, chacune avec son propre bouton New"><figcaption><p>La page Import : la liste FTP Import et la liste Email Import, chacune avec son propre bouton <strong>New</strong>.</p></figcaption></figure>

## Comment y accéder

1. Accédez à **Paramètres** → **Traitement des documents** → **Import**.
2. Développez la section requise. **FTP Import** et **Email Import** disposent chacune de son propre bouton **New**. La section **Inbound Emails** n'est affichée que lorsque l'option Inbound Emails est activée pour votre organisation (voir [Inbound Emails](#inbound-emails)).

## View import flow

Le bouton **View import flow** en haut à droite ouvre **Paramètres** → **Système et administration** → **Infrastructure**, sur l'onglet **Import channels**. Il offre une vue d'ensemble en lecture seule de vos dossiers FTP et boîtes de réception e-mail configurés, avec l'indication de leur état actif. Le bouton **Edit** de cette page vous ramène ici. Voir [Infrastructure](../../infrastructure.md#import-channels).

## FTP Import

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-overview-en-20261030.png" alt="Tableau FTP Import avec le bouton New et des colonnes pour le type, le serveur, le nom d'utilisateur, le port, la sous-organisation et le répertoire"><figcaption><p>Utilisez New dans FTP Import pour ajouter une connexion serveur. Les lignes de connexion existantes sont masquées dans cet exemple.</p></figcaption></figure>

### Conditions requises

* Un serveur FTP, FTPS ou SFTP accessible par le service d'importation.
* L'adresse du serveur, le protocole, le port, le nom d'utilisateur et le mot de passe fournis par votre administrateur.
* Un répertoire d'importation et, si un archivage est requis, un répertoire d'archive approuvé.

### Ajouter une nouvelle connexion

Cliquez sur **New** dans **FTP Import**. La connexion se crée dans un assistant en trois étapes (**Server Configuration**, **Options**, **Config**). Utilisez **Next** et **Back** pour passer d'une étape à l'autre ; **Save** n'est disponible qu'à la dernière étape. Les champs obligatoires sont marqués d'un astérisque. **Cancel** ou l'icône de fermeture quitte l'assistant sans enregistrer.

<figure><img src="../../../../.gitbook/assets/dbdc-179-ftp-blank-form-en-20261030.png" alt="Assistant de nouvelle connexion FTP affichant SFTP, le port 22 et les champs de répertoire"><figcaption><p>L'assistant de connexion FTP. Les champs mot de passe et clé API sont masqués ; cet exemple n'a pas été enregistré.</p></figcaption></figure>

**Étape 1 : Server Configuration**

* **Type** : le protocole de transfert (**FTP**, **FTPS** ou **SFTP**). Par défaut : **SFTP**. Choisissez le protocole requis par votre fournisseur de serveur. Le FTP simple envoie les données sans chiffrement ; utilisez donc SFTP ou FTPS dès que le serveur le permet.
* **Port** : **22** par défaut (le port SFTP standard). Modifiez-le lorsque votre serveur utilise un autre port, par exemple le port FTP habituel 21 ou le port FTPS 990. L'assistant affiche un **Connection Tip** avec cette indication.
* **Server name** : nom d'hôte ou adresse du serveur.
* **Username** et **Password** : l'identifiant du compte technique sur le serveur. Utilisez un compte dédié qui ne voit que le dossier d'importation.
* **Ignore certificate** (uniquement pour **FTP** et **FTPS**) : ignore la vérification du certificat de sécurité du serveur. Par défaut : désactivé. Ne l'activez que pour un serveur doté d'un certificat auto-signé auquel vous faites confiance ; cela supprime la protection contre un serveur usurpé.

**Étape 2 : Options**

* **Primary Directory** : le répertoire de base sur le serveur.
* **Import Directory** : le dossier que DocBits lit. La liste des dossiers est chargée depuis le serveur ; elle n'est donc disponible qu'une fois la connexion enregistrée. Enregistrez la connexion, puis ouvrez **Edit** pour sélectionner le dossier.
* **Include Subfolder Files** : lit aussi les fichiers des sous-dossiers. Par défaut : désactivé.
* **After Import** détermine ce qui arrive à un fichier une fois importé. Les deux options s'excluent mutuellement :
  * **Archive after Import** déplace le fichier vers un **Archive directory** que vous sélectionnez. Recommandé, car vous pouvez toujours contrôler l'original. Lorsque **Include Subfolder Files** est activé, le répertoire d'archive ne doit pas se trouver dans le dossier d'importation ; sinon l'assistant affiche une erreur.
  * **Delete after Import** supprime le fichier du serveur et affiche un avertissement. Ne l'utilisez que si le système source conserve sa propre copie, car le fichier ne peut ensuite plus être récupéré sur le serveur.
  * Si aucune des deux n'est activée, les fichiers restent où ils sont.
* **Document Type** : le type de document affecté aux fichiers importés.
* **File name matching patterns** : limite les noms de fichiers importés. Laissez vide pour prendre en compte tous les fichiers.
* **Retry interval (min)** et **Retry duration (hours)** : à quelle fréquence et pendant combien de temps DocBits réessaie une connexion en échec. Par défaut : **60** minutes et **48** heures. Valeurs autorisées : 5 à 1440 minutes et 1 à 168 heures. Lorsque la durée de nouvelle tentative s'est écoulée sans succès, DocBits désactive automatiquement la connexion et affiche un avis avec la dernière erreur de connexion à la prochaine ouverture.
* **Notification emails (comma-separated)** : adresses notifiées en cas de problèmes de connexion, par exemple la désactivation automatique. Les adresses non valides sont refusées à l'enregistrement.

**Étape 3 : Config**

* **Sub-Organizations** : affecte les documents importés à une sous-organisation.
* **API Key** : la clé d'abonnement d'application existante de votre organisation. L'icône en forme d'œil l'affiche ou la masque ; **Copy** la copie dans le presse-papiers. Ces contrôles ne créent pas de nouvelle clé. Gardez-la confidentielle ; ne l'incluez pas dans les captures d'écran ou les messages au support.
* Pour une connexion déjà enregistrée, l'étape 3 propose aussi **Test connection** (vérifie l'identifiant maintenant) et **Import** (démarre immédiatement une importation ; utilisez-le délibérément).

Cliquez sur **Save** pour créer la connexion. Dans le menu **Actions** de la ligne enregistrée, choisissez **Activate** lorsque les importations sont autorisées à s'exécuter.

### FTP Import Log

Le bouton de journal à côté de **New** dans **FTP Import** ouvre l'**Import Log** de toutes les connexions FTP. Il liste chaque fichier avec son statut (**Completed**, **Failed** ou en cours), l'étape atteinte, le nom du fichier, le chemin source et de destination, la connexion (configuration) à laquelle il appartient, l'heure de création et l'erreur, le cas échéant. Utilisez le filtre de statut et le champ de recherche pour restreindre la liste. Consultez la colonne d'erreur avant de réessayer une importation.

### Actions pour FTP

Le menu **Actions** de la connexion enregistrée propose :

* **Test connection** : contacter le serveur configuré pour vérifier la connexion.
* **Connection Logs** : consulter les tentatives de connexion et les erreurs.
* **Import Log** : afficher les fichiers importés de cette connexion.
* **Activate/Deactivate** : activer ou arrêter le traitement automatique pour cette connexion.
* **Edit** : modifier sa configuration.
* **Delete** : supprimer la connexion.

Le test, l'activation, la modification et la suppression affectent une connexion réelle. Vérifiez la ligne et l'organisation sélectionnées avant de les utiliser.

## Email Import

Une boîte aux lettres connectée est distincte de l'adresse e-mail entrante DocBits décrite sous [Inbound Emails](#inbound-emails). Choisissez la méthode adaptée à votre processus.

La liste affiche, pour chaque connexion, le nom d'utilisateur, l'adresse e-mail, l'adresse e-mail partagée, le protocole, le chiffrement, les sous-organisations, le dossier, le routage des documents, la personne qui l'a modifiée en dernier (**Updated By**) et la date (**Last Modified On**). Le texte d'introduction renvoie vers d'autres informations sur le site web de DocBits.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Tableau Email Import avec New, l'icône du journal d'importation et les colonnes de configuration de la boîte aux lettres"><figcaption><p>Utilisez New pour une connexion de boîte aux lettres ou l'icône de journal pour consulter les importations. Les lignes de connexion existantes et le lien d'information sont masqués.</p></figcaption></figure>

{% hint style="warning" %}
**Note** : seuls les documents des types de fichiers suivants seront importés.
{% endhint %}

* `.pdf`
* `.tiff` / `.tif`
* `.eml`
* `.dat`
* `.xml`
* `.edi`
* `.purchaseorder`

{% hint style="info" %}
**Comment les pièces jointes sont reconnues**

Outre les extensions de fichiers listées ci-dessus, DocBits identifie également un document par son **contenu réel** (signature de fichier), et pas uniquement par le type de contenu déclaré par le système de messagerie expéditeur. Cela compte pour les messages **transférés** : les serveurs de messagerie ou passerelles intermédiaires réétiquettent fréquemment une pièce jointe avec un type générique (`application/octet-stream`) au lieu, par exemple, de `application/pdf` ou `application/xml`. DocBits reconnaît et importe néanmoins correctement ces pièces jointes.

* Les messages **`.eml` transférés** et les pièces jointes Outlook **`winmail.dat`** (TNEF) sont décompressés et les documents qu'ils contiennent sont importés.
* **Encodage XML :** lorsqu'une facture XML est réétiquetée avec un type générique (`application/octet-stream`), DocBits la reconnaît grâce à sa déclaration `<?xml`, en tolérant une marque d'ordre des octets (BOM) **UTF-8** ou **UTF-16** (LE/BE) placée en tête. Actuellement, seuls ces encodages BOM sont détectés automatiquement à partir du contenu. Une pièce jointe qui conserve un nom de fichier `.xml` est importée quel que soit son encodage.
* **Ignorées :** les images intégrées qui accompagnent un message (logos de signature, graphiques incorporés : PNG, JPG, GIF, BMP) sont ignorées silencieusement et ne sont **pas** comptées comme des importations échouées.

Si une pièce jointe ne peut pas être importée et que l'option **“Reply to this email if import can not be done”** est activée pour l'adresse entrante, l'adresse de réponse configurée est notifiée.
{% endhint %}

### Ajouter une nouvelle connexion IMAP

1. Cliquez sur **New** dans **Email Import** et sélectionnez **IMAP** sous **Protocol**.
2. Dans **Email Server Setup**, saisissez le nom du serveur, le port, le chiffrement (**SSL** ou **TLS**), le nom d'utilisateur, l'adresse e-mail et le mot de passe. Utilisez les valeurs requises par votre fournisseur de messagerie ; le port 993 est le port habituel d'IMAP sur SSL, mais il doit correspondre à votre fournisseur.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-step1-en-20261030.png" alt="Email Server Setup IMAP avec protocole, serveur, port, chiffrement, identifiants de compte et Next"><figcaption><p>Complétez les champs serveur et compte requis avant Next. La zone du mot de passe est masquée ; aucun identifiant de boîte aux lettres n'a été soumis dans cet exemple.</p></figcaption></figure>

L'icône de copie à côté de **Password** copie le mot de passe saisi dans le presse-papiers. **Cancel** ou l'icône de fermeture quitte cet assistant de nouvelle connexion sans l'enregistrer.

3. Cliquez sur **Next** pour ouvrir **Options**. Choisissez si vous souhaitez **Merge attached documents** ou **Block duplicate filename import**. **Email Notification** active un e-mail de confirmation après l'importation ; activez-le uniquement lorsque ce comportement est souhaité.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-options-en-20261030.png" alt="Étape Options IMAP affichant la fusion des pièces jointes, le filtrage des noms de fichiers en double, la notification par e-mail, Back et Next"><figcaption><p>Options sépare le comportement d'importation de la notification par e-mail. Les deux cases à cocher et l'interrupteur de notification sont désactivés dans cet exemple non enregistré.</p></figcaption></figure>

4. Cliquez sur **Next** pour ouvrir **Config**. Sélectionnez les **Sub-Organizations** requises, vérifiez la **API Key** existante, définissez le destinataire des erreurs d'importation et vérifiez **Document Routing**. Développez **Advanced Settings** uniquement lorsque le processus nécessite des options supplémentaires.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-imap-config-en-20261030.png" alt="Étape Config IMAP avec organisation, clé API masquée, notifications d'erreur, routage des documents, Advanced Settings et Save"><figcaption><p>Config réunit l'affectation à l'organisation, la clé existante, les notifications d'erreur et le routage. La clé est masquée et Save n'a pas été utilisé.</p></figcaption></figure>

Dans **Config**, l'icône en forme d'œil affiche ou masque la **API Key** existante, et **Copy** la copie dans le presse-papiers. Aucun de ces deux contrôles ne génère de nouvelle clé.

5. Cliquez sur **Save** lorsque la configuration est prête. Utilisez ensuite **Activate** dans le menu **Actions** de la connexion enregistrée pour démarrer le traitement automatique.

Pour une connexion IMAP enregistrée, **Edit** propose des options de dossier et de traitement après importation. Sélectionnez le dossier source et le dossier de destination des e-mails déplacés uniquement après la création de la connexion et lorsque les dossiers disponibles peuvent être chargés.

### Actions pour IMAP

Le menu **Actions** de la connexion enregistrée propose **Test Connection**, **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** et **Delete**. Le test de connexion contacte la boîte aux lettres configurée ; l'activation active le traitement. Consultez les journaux avant de réessayer une importation échouée.

### Ajouter une nouvelle connexion OAuth Office365

1. Cliquez sur **New** dans **Email Import** et sélectionnez **OAuth Office365** sous **Protocol**. Pour une application de locataire gérée par un administrateur, sélectionnez **OAuth Office365 - Tenant** et suivez [O365 Tenant](o365-tenant.md).
2. Vérifiez **Document Routing** avant l'authentification.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-oauth-before-authentication-en-20261030.png" alt="Configuration OAuth Office365 affichant Document Routing et le bouton Authenticate avant l'authentification Microsoft"><figcaption><p>Sélectionnez la route avant Authenticate. Cette vue précède la connexion ; aucune authentification Microsoft n'a été démarrée.</p></figcaption></figure>

3. Cliquez sur **Authenticate** lorsque la connexion à la boîte aux lettres est autorisée. Effectuez la connexion par code d'appareil Microsoft avec le code affiché par DocBits, puis revenez et sélectionnez **Finish Authentication**.
4. Après l'authentification, vérifiez les options d'organisation, de dossier, de boîte aux lettres partagée, de dossier de déplacement et de notification d'erreur proposées pour la connexion. Utilisez **Next** pour continuer vers **Config** lorsqu'elle devient disponible, puis enregistrez les paramètres souhaités.
5. Activez la connexion enregistrée lorsque des importations automatiques doivent s'exécuter. **Import**, lorsqu'il est proposé pour une connexion enregistrée, démarre une importation réelle ; utilisez-le délibérément.

### Actions pour OAuth Office365

Le menu **Actions** de la connexion enregistrée propose **Connection Logs**, **Import Log**, **Activate/Deactivate**, **Edit** et **Delete**. La désactivation arrête le traitement automatique ; la suppression retire la configuration.

### Import Log

Utilisez l'icône de journal en haut à droite de **Email Import** pour consulter les importations de l'ensemble des connexions de boîte aux lettres configurées. Utilisez l'action **Import Log** d'une ligne enregistrée pour cette connexion. Vérifiez l'objet, l'expéditeur, le statut et les détails d'erreur disponibles avant de décider de réessayer.

## Inbound Emails

Inbound Emails est le moyen le plus simple de recevoir des documents : chaque organisation dispose de sa propre adresse de réception DocBits, et toute personne que vous approuvez peut y envoyer des documents. Aucune connexion à une boîte aux lettres n'est nécessaire. Cela est distinct des connexions de boîte aux lettres présentées ci-dessus.

La section **Inbound Emails** n'est affichée que lorsque l'option Inbound Emails est activée pour votre organisation. Un administrateur peut l'activer dans les paramètres de module de l'organisation (**Document Integration**) ; si vous ne voyez pas la section, adressez-vous à votre administrateur ou au support DocBits.

* **Info / E-Mail** : l'adresse de réception de l'organisation et de l'environnement actuels. L'icône de copie la copie. Utilisez exactement l'adresse affichée ici.
* **Senders** : activez pour restreindre l'adresse aux expéditeurs approuvés. Les e-mails d'un expéditeur non approuvé sont rejetés et apparaissent comme des erreurs dans le journal. Utilisez **Add new** pour ajouter un autre expéditeur approuvé et, éventuellement, lui affecter une sous-organisation. Supprimez une ligne avec son bouton de suppression.
* **Receiver** : activez pour saisir une adresse de destinataire pour cette organisation. Le champ d'adresse ne doit pas être vide lorsque l'interrupteur est activé.
* **Notify sender** et **Notify sender on receipt** : interrupteurs pour les messages automatiques à l'expéditeur (le second à la réception du message). Les deux sont désactivés par défaut dans une nouvelle configuration ; ne les activez que si les expéditeurs doivent recevoir des e-mails automatiques.
* **Notify error recipients** : lorsque l'interrupteur est activé, saisissez les adresses informées des importations échouées.
* **Save** enregistre la configuration. L'ajout d'une ligne ou la modification d'un interrupteur ne l'enregistre pas à elle seule. **Logs** ouvre le journal des e-mails entrants.

Dans le journal, **Errors** n'affiche que les messages en échec, **Inbound** et **Outbound** sélectionnent le sens des messages, et le champ de recherche restreint la liste. Développez une ligne avec son chevron pour voir chaque pièce jointe avec son statut, le document créé et la raison d'un échec. L'icône de copie à côté de l'ID de trace copie cet ID pour le dépannage. **Original email**, lorsqu'il est disponible pour une ligne entrante, télécharge le message d'origine sélectionné sous forme de fichier `.eml` ; il ne relance pas l'importation.

<figure><img src="../../../../.gitbook/assets/admin-save-en-accounting-email-v1.png" alt="Expéditeur autorisé enregistré avec notifications désactivées"><figcaption><p>Expéditeur autorisé enregistré avec notifications désactivées</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/admin-error-en-accounting-email-v1.png" alt="Importation échouée avec pièce jointe, motif et trace"><figcaption><p>Importation échouée avec pièce jointe, motif et trace</p></figcaption></figure>

## Tutoriel vidéo : Boîte de réception et recherche d'erreurs

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/fr.mp4" %}
Boîte de réception et recherche d'erreurs
{% endembed %}

[Regarder avec sous-titres et navigation par chapitres](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/email-import-admin/v2/fr.html)

La vidéo présente l'adresse DocBits entrante (distincte d'une boîte aux lettres connectée). Points clés :

* Vérifiez l'adresse de réception affichée. Elle appartient exactement à cette organisation et à cet environnement ; utilisez l'adresse qui y est indiquée.
* Limitez la boîte de réception aux expéditeurs approuvés, enregistrez, puis rouvrez le paramètre pour confirmer que la liste des expéditeurs a été conservée.
* Dans le journal, vérifiez l'objet, l'expéditeur et la pièce jointe, puis ouvrez le document créé et comparez le nom du fichier, le numéro de facture, le fournisseur et le montant. Une importation réussie ne dit rien sur une approbation ni sur une écriture ERP.
* Pour un message rejeté, recherchez-le dans le journal des e-mails entrants avec le filtre d'erreur. Les détails nomment la cause (par exemple un expéditeur non approuvé). Vérifiez la liste des expéditeurs et, pour les erreurs techniques, transmettez l'ID de trace et le message d'erreur au support au lieu de déclencher l'importation à plusieurs reprises.

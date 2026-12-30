# Assistant de paramètres : ce que peut faire le chat

Le chat du [Settings Assistant](README.md) répond aux questions sur vos paramètres, vous avertit lorsqu'une importation cesse de fonctionner et, avec votre confirmation, modifie un paramètre à votre place. Il vous évite de chercher dans le menu Paramètres lorsque vous savez **ce que** vous voulez mais pas **où** se trouve le paramètre, ou lorsque vous vous demandez **pourquoi** quelque chose ne se produit pas.

{% hint style="warning" %}
L'assistant peut modifier des paramètres de votre organisation en production, notamment désactiver des types de documents et supprimer un champ ou une connexion d'importation. Il ne modifie jamais rien de lui-même : vous voyez toujours un aperçu et vous confirmez d'abord. Lisez attentivement l'aperçu, en particulier les valeurs **current → proposed**. Voir [Modifier les paramètres en toute sécurité](#changing-settings-safely).
{% endhint %}

## Ce qu'il peut faire

| Vous voulez… | Exemple | Ce que vous obtenez |
|---|---|---|
| Trouver un paramètre | « Où trouver les paramètres d'importation par e-mail ? » | Le chemin (par exemple Settings / Import) et un bouton **Open setting** qui vous amène au paramètre et le met en évidence |
| Comprendre un paramètre | « Comment activer la détection des codes-barres ? » | Une courte explication de chaque paramètre correspondant : quand l'activer, quand le laisser désactivé |
| Vérifier votre configuration | « Pourquoi le rapprochement avec le BC n'est-il pas actif ? » | La valeur actuelle de chaque paramètre associé dans votre organisation (**Current: On** ou **Current: Off**) et lequel vous bloque |
| Repérer une importation défaillante | Une carte rouge en haut du panneau | Quelle boîte mail ou connexion FTP échoue, à quelle fréquence, et une raison probable |
| Modifier un paramètre en toute sécurité | **Switch off** sur une boîte mail défaillante dans une carte de constat | Un aperçu de la modification. Rien n'est enregistré avant votre confirmation. |
| Découvrir une page | **Watch video explanation** | Une courte vidéo pour la page où vous vous trouvez (certaines pages uniquement) |

## Poser des questions

Saisissez une question dans le champ en bas ("Ask a question about your settings…") et appuyez sur **Enter**. L'assistant montre ce qu'il fait ("Reading configuration…", "Searching documentation…", "Writing answer…") et vous pouvez l'arrêter à tout moment avec **Stop**.

Lorsque vous ouvrez le panneau sur une page de paramètres, il vous accueille pour **cette page** et propose trois questions adaptées. Cliquez sur une question et elle est envoyée immédiatement. Pendant une conversation, la pastille **Help with this page** reste en bas et demande "What can I configure on this page?".

| Page | Exemples de questions |
|---|---|
| Company Information | « Comment modifier l'adresse de notre entreprise ? », « Où téléverser notre logo ? », « Quels domaines sont enregistrés pour notre organisation ? » |
| Import | « L'importation par e-mail est-elle active pour nous ? », « À quelle adresse e-mail envoyons-nous les documents ? », « Comment configurer une importation FTP ou SFTP ? » |
| Classify & Extract | « Quel modèle d'IA est utilisé pour l'extraction ? », « La scission des documents sur les codes-barres est-elle active pour nous ? », « Puis-je utiliser un autre modèle d'IA pour un fournisseur ? » |
| Users | « Comment inviter un nouvel utilisateur ? », « Comment faire d'un utilisateur un administrateur ? », « Comment désactiver un utilisateur ? » |
| Settings overview | « Comment activer la détection des codes-barres ? », « Pourquoi le rapprochement avec le BC n'est-il pas actif ? », « Où trouver les paramètres d'importation par e-mail ? » |

### Choisir un expert

Le bouton à côté du champ de question affiche **Automatic** tant que vous n'avez pas choisi d'expert. Cliquez dessus pour ouvrir **Choose an expert** :

| Expert | Couvre |
|---|---|
| Automatic | En fonction de votre question |
| DocBits Table Expert | Lignes, colonnes et entraînement |
| PO-Matching | Bons de commande et réceptions |
| Export | Erreurs, mappage et Infor IDM |
| Touchless & readiness | Réduire les étapes manuelles |
| Rules & scripts | Concevoir et tester la validation |
| Document types & fields | Reconnaissance, mise en page et champs obligatoires |

Choisissez un expert lorsque vous connaissez déjà le domaine de votre question ; avec **Automatic**, l'assistant décide à partir de votre question. Tant qu'un expert est sélectionné et que la conversation est vide, le panneau propose une question suggérée pour cet expert. L'expert reste sélectionné pour les questions que vous envoyez jusqu'à ce que vous reveniez à **Automatic** ou commenciez une nouvelle conversation. Pendant qu'une réponse est en cours, le sélecteur n'est pas disponible.

### Exemple : trouver un paramètre

Vous demandez **« Comment modifier l'adresse de notre entreprise ? »**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-company-address-fr.png" alt="L'assistant répond avec le chemin vers l'adresse de l'entreprise et un bouton Open setting"><figcaption><p>La réponse nomme l'endroit ; la carte donne le chemin exact et un bouton <strong>Open setting</strong>.</p></figcaption></figure>

Cliquez sur **Open setting** : DocBits ouvre la page, fait défiler jusqu'au paramètre et le met en évidence pendant quelques secondes.

### Exemple : comprendre un paramètre qui a plusieurs noms

Vous demandez **« Comment activer la détection des codes-barres ? »**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-barcode-fr.png" alt="L'assistant explique les trois paramètres de codes-barres et quand activer chacun"><figcaption><p>Lorsqu'un mot correspond à plusieurs paramètres, l'assistant les liste chacun avec <strong>Enable when</strong> et <strong>Leave off when</strong>.</p></figcaption></figure>

« Détection des codes-barres » peut désigner trois paramètres différents ; l'assistant demande donc *Vouliez-vous dire : QR Code Extraction, Barcode Assignment ou Split Document on Barcode ?* et explique chacun :

* **QR Code Extraction** : lit automatiquement les codes-barres et codes QR pris en charge pendant le traitement. Activez-la lorsque vos documents portent des codes utiles.
* **Barcode Assignment** : permet à un réviseur d'attribuer à la main des valeurs de codes-barres décodées à des champs pendant la validation. Elle exige que l'extraction détecte d'abord le code et ne rend pas le traitement touchless.
* **Split Document on Barcode** : scinde un fichier téléversé en documents séparés aux pages de séparation. N'utilisez-la que lorsque les codes de séparation sont fiables.

### Exemple : découvrir pourquoi quelque chose ne se produit pas

Vous demandez **« Pourquoi le rapprochement avec le BC n'est-il pas actif ? »**

<figure><img src="../../../.gitbook/assets/settings-assistant-answer-po-matching-fr.png" alt="L'assistant montre la valeur actuelle de chaque paramètre de rapprochement avec le BC"><figcaption><p>Pour une question « pourquoi », l'assistant lit votre configuration et montre chaque paramètre avec sa valeur <strong>Current</strong>.</p></figcaption></figure>

Dans cet exemple, le rapprochement avec le BC est **On** pour les quatre types de documents, et le paramètre **Auto export if PO matched 100%** est **Off** ; le rapprochement et l'exportation automatiques ne s'exécutent donc pas. Chaque carte affiche **Current: On / Off** et un bouton **Open setting**, pour que vous puissiez corriger tout de suite. Pour les règles de rapprochement et les tolérances, voir [Règles de correspondance des bons de commande](../global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md). Pour voir pourquoi les documents d'un fournisseur ne sont pas rapprochés, ouvrez [Touchless Intelligence : Diagnostic du rapprochement avec le BC](../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Exemple : règles de validation personnalisées

Sur **Settings → Document Types → Custom Validation Rules**, le panneau suggère des questions pour cette page, telles que **Quelles règles de validation existent pour ce type de document ?** et **Que se passe-t-il lorsqu'une règle de validation échoue ?**

<figure><img src="../../../.gitbook/assets/settings-assistant-in-custom-validation-rules-fr.png" alt="La page Règles de validation personnalisées avec la liste des règles au milieu et l'Assistant de paramètres avec trois questions suggérées à droite"><figcaption><p>La page <strong>Custom Validation Rules</strong> avec l'assistant à droite.</p></figcaption></figure>

Utilisez ici l'assistant pour trouver le bon paramètre et pour apprendre ce que fait une règle. Pour créer ou modifier une règle, travaillez sur la page elle-même : voir [Règles de validation personnalisées](../global-settings/document-types/custom-validation-rules.md) et [Dupliquer une règle de validation personnalisée](../global-settings/document-types/duplicate-a-custom-validation-rule.md). Ne confondez pas **Custom Validation Rules** (règles pour les champs d'un type de document) avec **E-Invoice Validation** (le contrôle des fichiers XRechnung, ZUGFeRD et Factur-X).

### Liens et captures d'écran dans les réponses

* Les réponses peuvent contenir des liens **View documentation**. Ils pointent uniquement vers docs.docbits.com et s'ouvrent dans un nouvel onglet. Ils apparaissent lorsque la recherche dans la documentation est disponible pour votre environnement.
* Les réponses peuvent afficher des **captures d'écran** issues de la documentation. Cliquez sur une miniature pour l'agrandir.
* **Copy answer** (la petite icône de copie à côté d'une réponse) copie le texte.

Si une question sort de la zone des paramètres, ou si l'assistant ne trouve rien à ce sujet dans les informations DocBits dont il dispose, il le dit (*Je ne trouve rien sur … dans les informations DocBits disponibles ici*) et renvoie vers la page la plus proche. Il ne devine pas.

## Constats : l'assistant vous avertit

Lorsque quelque chose dans votre configuration a cessé de fonctionner, une **carte rouge** apparaît en haut du panneau. Vous n'avez pas besoin de demander. L'assistant vérifie à nouveau chaque fois que vous ouvrez le panneau et chaque fois que vous revenez à l'onglet du navigateur.

<figure><img src="../../../.gitbook/assets/settings-assistant-finding-expanded-fr.png" alt="Une carte de constat développée montrant une boîte mail désactivée après trois tentatives échouées"><figcaption><p>Un constat développé : la boîte mail, son état (<strong>Switched off</strong>), le nombre de tentatives échouées et la raison.</p></figcaption></figure>

Il existe actuellement deux contrôles :

| Contrôle | Titre de la carte | Ce qu'il compte |
|---|---|---|
| Importation par e-mail | « Importation par e-mail : 1 boîte mail concernée » | Boîtes mail avec des connexions échouées |
| Importation FTP | « Importation FTP : 2 connexions concernées » | Connexions avec des tentatives de connexion ou d'authentification échouées |

Chaque carte a trois boutons :

* **Show errors** (puis **Hide**) liste jusqu'à dix boîtes mail ou connexions concernées avec l'état (**Switched off** ou **Retrying**), le nombre de tentatives échouées et la raison.
* **Open import settings** ouvre **Settings → Import**.
* **Help me fix this** démarre une conversation dans laquelle l'assistant vous guide à travers la raison.

La ligne de synthèse indique la gravité : *Désactivée : rien n'est importé d'ici.* signifie que rien n'arrive ; *De nouvelles tentatives ont lieu, mais les importations échouent probablement.* signifie que DocBits continue d'essayer mais que la connexion ne fonctionne pas ; un mélange des deux s'affiche par exemple sous la forme *1 désactivée, 2 avec nouvelle tentative en cours.*

### Raisons que vous pouvez voir

| Raison affichée | Que faire |
|---|---|
| Connexion bloquée par une stratégie (p. ex. authentification de base désactivée, ou mot de passe d'application/MFA requis) | Demandez à votre administrateur de messagerie un mot de passe d'application ou faites passer la boîte mail à l'authentification moderne |
| Connexion refusée (vérifiez le nom d'utilisateur et le mot de passe) | Le mot de passe a changé. Saisissez le nouveau dans les paramètres d'importation |
| Boîte mail ou chemin introuvable | La boîte mail a été renommée ou supprimée. Vérifiez l'adresse ou le dossier |
| Serveur injoignable | Vérifiez le nom du serveur et votre pare-feu |
| Délai dépassé lors de la connexion | Le serveur est lent ou bloqué. Réessayez plus tard |
| Échec de la connexion par certificat ou TLS | Vérifiez le paramètre de chiffrement et le certificat du serveur |
| Raison indéterminée | Ouvrez les paramètres d'importation et testez la connexion |

### Désactiver ou supprimer une connexion défaillante

Sur une ligne développée, vous pouvez utiliser **Switch off** (affiché uniquement tant que la connexion est active) ou **Delete**. Les deux demandent d'abord une confirmation. Après **Switch off**, une ligne de résultat avec un bouton **Undo** apparaît. **Delete est définitif** : *Elle est supprimée définitivement et ne peut pas être récupérée*, et la ligne de résultat n'a pas de **Undo**. Si quelqu'un d'autre a modifié la boîte mail entre-temps, vous voyez *Cette boîte mail a été modifiée entre-temps. Veuillez la vérifier et réessayer.* et rien n'est modifié.

<a id="changing-settings-safely"></a>

## Modifier les paramètres en toute sécurité

L'assistant ne modifie jamais rien de lui-même. Chaque modification suit les mêmes étapes :

1. **Preview** : vous voyez le paramètre, sa portée (**Organization**) et la valeur **current → proposed**. Rien n'est encore enregistré.
2. **Votre confirmation** : vous cliquez sur **Confirm** (ou **Yes**). Seul un administrateur de l'organisation peut le faire.
3. **Ligne de résultat** : le chat affiche **Changed: (setting) → (value)**.
4. **Undo** : lorsqu'une modification peut être annulée, un bouton avec un compte à rebours (par exemple « 14 min restantes ») vous permet de la reprendre dans les 15 minutes. La modification est aussi consignée dans le journal.

Si la valeur a changé depuis l'ouverture de la boîte de dialogue, vous voyez *Ce paramètre a changé depuis l'ouverture de cette boîte de dialogue. Prévisualisez-le à nouveau.* et rien n'est appliqué.

**Exemple (illustratif).** Une carte de recommandation pour **Auto export if PO matched 100%** affiche un bouton **Apply** à côté de **Open setting**. Vous cliquez sur **Apply** ; la boîte de dialogue **Apply this change?** affiche *Current: Off → Proposed: On* ; vous cliquez sur **Confirm** ; **Setting updated.** apparaît avec un bouton **Undo**. Les cartes sans bouton **Apply** servent uniquement à la navigation : utilisez **Open setting** et modifiez vous-même la valeur.

### Ce que l'assistant peut modifier

| Modification | Exemple de demande (illustratif) |
|---|---|
| Un paramètre unique de l'organisation (**Apply** sur une recommandation) | « Activer le rapprochement automatique avec le BC et l'exportation » |
| Activer ou désactiver des types de documents | « Désactiver le type de document Bon de livraison » |
| Renommer un groupe d'accès | « Renommer le groupe Acheteurs en Achats » |
| Mode de recherche d'un champ de consultation (Auto ou Manuel) | « Rechercher les fournisseurs manuellement au lieu d'automatiquement » |
| Supprimer un champ | « Supprimer le champ Centre de coûts » |
| Créer une règle de validation inactive à partir d'un catalogue | Ouvrez **Custom Validation Rules** et décrivez le contrôle |
| Créer une règle de transformation inactive | « Créer une règle qui supprime les tirets du numéro de TVA du fournisseur » |
| Désactiver ou supprimer une connexion d'importation | Utilisez les boutons de la carte de constat |

Désactiver un type de document, supprimer un champ et supprimer une connexion d'importation affectent le traitement en production. Vérifiez deux fois l'aperçu. La suppression d'une connexion d'importation ne peut pas être annulée, et pour les autres modifications, ne supposez pas qu'un **Undo** est proposé.

### Brouillons de règles

Si vous demandez une **règle de transformation**, l'assistant affiche d'abord un **Rule preview** : le nom de la règle et une phrase simple (« Supprimer les tirets du numéro de TVA du fournisseur »), la cible (champ d'en-tête, colonne d'un tableau, lignes d'un tableau, attribut de document) et un test sur des documents d'exemple, par exemple **Applies to 4 of 5 samples** (les chiffres sont un exemple), chaque document étant marqué **Applies**, **Does not apply** ou **Applies, no change**.

Avec **Create rule**, vous l'enregistrez. La règle est créée **inactive** : vous l'activez vous-même après l'avoir vérifiée. Vous pouvez annuler la création pendant 15 minutes ; passé ce délai, supprimez la règle dans la liste des règles.

## Guides étape par étape

Pour les tâches plus importantes, l’assistant vous guide étape par étape :

* [Récupérer les exports échoués](rescue-failed-exports.md) : `/export`
* [Go-live étape par étape](go-live-step-by-step.md) : `/golive`
* [Améliorer un fournisseur](improve-a-supplier.md) : `/suppliers`
* [Transférer les paramètres vers une autre organisation](bring-settings-to-another-organisation.md) : `/transport`
* [Pourquoi ne puis-je pas voir ou modifier un document ?](ask-for-document-access.md) : pour tous les utilisateurs, dans le tableau de bord et dans le document

## Explications en vidéo

Sur certaines pages (actuellement **Layouts**, **Users** et **Sub-Organizations**), l'assistant propose **Watch video explanation**. La vidéo se lit dans le panneau, dispose de sous-titres et d'une transcription (**Show transcript**), et utilise votre langue lorsqu'une version existe.

## Limites et messages

Une question peut comporter jusqu'à 4000 caractères, une conversation conserve les 50 derniers échanges dans votre navigateur, et au maximum 10 règles par heure peuvent être créées via l'assistant.

| Message | Signification |
|---|---|
| Trop de requêtes. Veuillez patienter un instant. | Vous avez envoyé beaucoup de questions rapidement. **Retry** devient actif après une courte attente. |
| Réservé aux administrateurs. | Votre compte n'est pas administrateur de l'organisation. |
| L'assistant est temporairement indisponible. | Réessayez dans quelques minutes. |
| L'assistant met trop de temps à répondre. | La réponse n'a pas démarré à temps. Cliquez sur **Retry**. |
| Une erreur s'est produite. Veuillez réessayer. | Une erreur générale. L'**Error ID** peut être copié pour le support. |
| L'assistant est en cours de configuration | La fonction n'est pas encore disponible dans votre environnement. |
| Vous avez changé d'organisation — cette réponse ne s'applique plus ici. | Vous avez changé d'organisation alors qu'une réponse ou une modification était ouverte. |

## Conseils

* Demandez **une seule chose à la fois**. « Où est l'importation par e-mail et est-elle activée ? » fonctionne mieux en deux questions.
* Dites **ce que vous voulez obtenir**, pas le nom d'un paramètre. « Je veux que les factures soient exportées sans que personne ne les regarde » trouve les bons paramètres.
* Vous n'êtes pas sûr ? Utilisez **Open setting** et regardez la page.

## Pages associées

* [Settings Assistant](README.md)
* [Tableau de bord analytique](../../analytics-dashboard/README.md)
* [DocBits MCP](../../../advanced-functions-and-tools/docbits-mcp/README.md)

**Comment vérifier une proposition de modification ?** · [Exploitation et transmission](../../../practice/50-cases.md#set-9) · [Administrateur de l’organisation · modifier l’extraction des codes QR](../../../practice/50-cases.md#chat-5)

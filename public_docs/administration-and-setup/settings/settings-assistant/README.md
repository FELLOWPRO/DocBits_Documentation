# Assistant de paramètres

Le **Settings Assistant** est un panneau de chat intégré à la zone Paramètres. Vous posez une question en langage courant ; il lit la configuration de votre organisation, répond et vous amène directement au bon paramètre. Il peut aussi vous avertir lorsque quelque chose dans votre configuration a cessé de fonctionner et, avec votre confirmation, modifier un paramètre à votre place. Il trouve également la page d'aide correspondante sur docs.docbits.com.

Il est particulièrement utile lorsque vous savez **ce que** vous voulez (« arrêter la scission des documents sur les codes-barres ») mais pas **où** se trouve le paramètre, ou lorsque vous vous demandez **pourquoi** quelque chose ne se produit pas (« Pourquoi le rapprochement avec le BC n'est-il pas actif ? »).

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-fr.png" alt="Le panneau Settings Assistant à droite de la zone Paramètres, avec un message d'accueil pour la page actuelle, trois exemples de questions et le champ de question"><figcaption><p>Le Settings Assistant sur la page Informations sur l'entreprise : un message d'accueil pour la page actuelle, trois exemples de questions et le champ de question.</p></figcaption></figure>

Ce que vous pouvez demander et ce qu'il peut modifier est décrit sur [Assistant de paramètres : ce que peut faire le chat](settings-assistant-chat.md).

## Qui peut l'utiliser

* L'**administrateur de l'organisation** active ou désactive l'assistant pour toute l'organisation. Il est **désactivé par défaut**.
* Une fois activé, chaque administrateur qui peut ouvrir **Settings** peut afficher ou masquer le panneau pour lui-même.
* Les modifications (appliquer une recommandation, désactiver ou supprimer une connexion d'importation, créer une règle) sont réservées aux **administrateurs de l'organisation**. Les autres utilisateurs reçoivent le message _Réservé aux administrateurs._

## L'activer

1. Allez dans **Settings → Organization & Access → Company Information**.
2. Ouvrez la section **Assistants**.
3. Activez **Enable the settings assistant**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-fr.png" alt="La section Assistants dans Informations sur l'entreprise avec les commutateurs de l'assistant de paramètres, de l'assistant de validation et de la voix off explicative"><figcaption><p>La section Assistants. L'assistant de paramètres a son propre commutateur ; l'assistant de validation et la voix off explicative sont des fonctions distinctes.</p></figcaption></figure>

Un court message confirme **Settings assistant enabled**. Tant que le commutateur est désactivé, le panneau et son bouton n'apparaissent nulle part.

{% hint style="warning" %}
L'**Validation assistant** de la même section est une fonction différente. Il explique les champs bloquants à l'intérieur d'un document et ne peut modifier aucun paramètre. Activer l'un des deux n'affecte pas l'autre.
{% endhint %}

## Ouvrir et fermer le panneau

Sur chaque page de la zone Paramètres, un petit **bouton en forme de lampe de génie** à côté du champ de recherche des paramètres affiche ou masque l'assistant.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-fr.png" alt="La page Informations sur l'entreprise dans Paramètres avec la navigation des paramètres à gauche, la page au milieu et le panneau Settings Assistant à droite"><figcaption><p>L'assistant se trouve sur le côté droit de chaque page Paramètres. Le bouton pour l'afficher ou le masquer est l'icône de lampe à côté de <strong>Search Settings</strong> en haut de la navigation.</p></figcaption></figure>

* Le panneau mémorise votre choix par utilisateur.
* Sur un grand écran (1280 pixels et plus), il se place à côté de la page, et vous pouvez faire glisser son bord pour modifier la largeur. Sur un écran étroit, il s'ouvre en superposition ; **Esc** ou un clic à l'extérieur le ferme.
* **New chat** (l'icône de bulle dans l'en-tête) efface la conversation. La conversation survit à un rechargement de la page, mais pas à la fermeture de l'onglet du navigateur.

## Poser votre première question

1. Ouvrez **Settings** et allez dans la zone pour laquelle vous avez besoin d'aide. Si le panneau est masqué, sélectionnez le bouton en forme de lampe.
2. Cliquez sur l'une des trois questions suggérées pour la page actuelle, ou rédigez votre propre question et appuyez sur **Enter**. Par exemple : « Où puis-je modifier les règles de validation des factures ? »
3. Lisez la réponse. Utilisez **Open setting** pour aller au paramètre, ou le lien de documentation pour la procédure complète.

Mentionnez le paramètre ou la tâche que vous voulez accomplir. Si une réponse n'a pas de source utile, rendez la question plus précise ou recherchez directement dans la [documentation de DocBits](https://docs.docbits.com/french).

## Ce que l'assistant connaît

* **Votre configuration.** Il lit les paramètres de votre organisation pour répondre à des questions comme « L'importation par e-mail est-elle active pour nous ? ». Il ne lit pas le contenu de vos factures téléversées ni d'autres documents métier. Pour les rechercher, utilisez [Fulltext Search](../document-processing/module/fulltext-search.md).
* **Les pages d'aide publiques.** Les liens de documentation pointent vers docs.docbits.com. La recherche dans la documentation utilise les pages d'aide en **anglais** et en **allemand** ; lorsque votre interface DocBits utilise une autre langue, l'assistant se rabat sur des résultats en anglais, et la page liée s'affiche dans sa propre langue. Une page nouvellement publiée peut mettre un peu de temps à apparaître dans l'assistant.

## Dépannage

| Problème | Cause et solution |
|---|---|
| Il n'y a pas de bouton en forme de lampe dans la zone Paramètres | Le commutateur de l'organisation est désactivé. Un administrateur de l'organisation l'active sous **Company Information → Assistants**. |
| La section **Assistants** est absente de Company Information | Seuls les administrateurs de l'organisation la voient. |
| Le panneau indique **The assistant is being set up** | La fonction n'est pas encore disponible dans votre environnement. |
| Le panneau est là, mais les réponses disent _Réservé aux administrateurs._ | Votre compte n'est pas administrateur de l'organisation. |

## Pages associées

* [Assistant de paramètres : ce que peut faire le chat](settings-assistant-chat.md)
* [Informations sur l'entreprise](../global-settings/company-information/README.md)

**Pourquoi l’ampoule est-elle absente ?** · [Connexions et accès](../../../practice/50-cases.md#set-4)

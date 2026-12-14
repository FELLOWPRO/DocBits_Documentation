# Activer et contrôler la recherche web

> Dans Paramètres, Organisation, Fonctions, vous voyez l'état. Activé signifie que l'organisation autorise la fonction. Pour Désactivé, vérifiez les préconditions. Pas encore disponible signifie que vous ne pouvez pas activer cette fonction ici pour le moment. Dans notre environnement de test, les modèles propres et les services MCP étaient activés. La recherche web, les sources de données externes, l'environnement de code et les canaux n'étaient pas encore disponibles. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable. [Administration](administration.md)

Avec la recherche web, Company Brain peut chercher des **informations publiques sur Internet**. En tant qu'administrateur, vous l'activez **par organisation**. Elle est **désactivée par défaut**. Vos utilisateurs trouvent comment poser leurs questions et lire les résultats sous [Utiliser la recherche web dans l'assistant](web-search-use.md).

{% hint style="warning" %}
La recherche web est une fonction **au mieux** (best effort). Les résultats sont des liens accompagnés d'un court extrait de texte provenant de sites web publics. Ils ne sont pas vérifiés et ne remplacent pas une consultation dans un registre officiel.
{% endhint %}

{% hint style="info" %}
Nous avons mesuré le comportement décrit ici sur notre installation de test DocBits Local le 28 novembre 2026. La fiabilité de la recherche web dans votre environnement n'est pas couverte par cette page.
{% endhint %}

## Activer la recherche web

1. Ouvrez **Company Brain** → **Settings** et choisissez l'onglet **Organisation**. Seuls les administrateurs voient cet onglet.
2. Faites défiler jusqu'à **Functions**.
3. Activez **Web search**.

Le paramètre s'applique à toute l'organisation. Si la recherche web est désactivée, l'assistant indique à l'utilisateur qu'un administrateur peut l'activer sous **Functions**.

L'avertissement affiché à l'écran indique : « The assistant may search the internet. Search queries leave DocBits. » N'activez la recherche web que si votre entreprise l'autorise.

## Recherche sans confirmation

Sous **Functions**, un second commutateur, **Web search without confirmation**, existe. Il nécessite que la recherche web soit activée et est désactivé par défaut.

* **Désactivé (par défaut) :** avant chaque recherche, l'assistant montre à l'utilisateur le texte de recherche et demande confirmation (**Send** ou **Don't send**). Rien ne quitte DocBits tant que l'utilisateur n'a pas confirmé.
* **Activé :** un texte de recherche issu de la question de l'utilisateur est envoyé sans demande. Selon l'avertissement affiché à l'écran, les textes de recherche formulés par l'assistant lui-même sont toujours confirmés.

## Protection des données

* **Pas de longs nombres dans le texte de recherche.** L'assistant ne doit pas écrire de longues séquences de chiffres, telles que des numéros de facture, de compte ou des IBAN, dans un texte de recherche. Le texte de recherche est contrôlé avant l'envoi. S'il contient des caractères ou des nombres qui ne sont pas envoyés pour des raisons de protection des données, la recherche n'est pas envoyée et l'utilisateur voit un message.
* **Les textes de recherche ne sont pas journalisés.**
* **Les résultats web sont du contenu web non vérifié** avec une source. L'assistant indique la source ; l'utilisateur décide s'il lui fait confiance.

## Fournisseur et fonctionnement au mieux

Par défaut, la recherche web passe **par DocBits**. Vous n'avez besoin ni de clé ni de compte auprès d'un fournisseur de recherche.

* La recherche passe par DocBits **sans clé**. Elle est marquée **Best effort** : avec des requêtes automatisées, elle peut être bloquée ou imprécise, et une recherche ne renvoie alors aucun résultat ou un mauvais résultat.
* Un résultat se compose d'un **lien et d'un court extrait de texte**, pas du texte de la page.
* Le fournisseur ne peut pas être modifié à l'écran. L'utilisation de votre propre fournisseur de recherche avec votre propre clé est **prévue**, mais **pas encore disponible** dans l'interface.

## Limites

* **Au maximum 3 recherches par question.** Les recherches refusées (**Don't send**) ne comptent pas dans les 3, jusqu'à 10 refus.
* La recherche web fonctionne dans le mode Smart Reasoning et est désactivée dans Quick Answer. Voir [Choisir le bon agent](choose-the-right-agent.md).
* La recherche web **n'est pas une consultation de registre** et ne donne **aucun conseil juridique**.

## Messages que vos utilisateurs peuvent voir

Les messages sont reproduits tels qu'ils apparaissent à l'écran.

| Message | Signification | Ce que vous pouvez faire |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | Le commutateur est désactivé. | Activez **Web search** sous **Functions**, si votre entreprise l'autorise. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Le texte de recherche contenait une longue séquence de chiffres ou d'autres caractères. | L'utilisateur doit poser sa question sans le nombre. |
| The web search was not sent because it was not confirmed. | L'utilisateur a choisi **Don't send** ou n'a pas confirmé. | Rien ; l'utilisateur pose de nouveau sa question. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Le service de recherche n'a pas répondu ou n'a rien renvoyé. Cela peut arriver avec une recherche au mieux. | L'utilisateur réessaie plus tard. |
| Too many web searches in a short time. | Le nombre de recherches est limité. | L'utilisateur patiente un instant. |
| Web search is not allowed for this account. | Le compte n'a pas le droit de l'utiliser. | Vérifiez les autorisations du compte. |

Voir aussi : [Utiliser la recherche web dans l'assistant](web-search-use.md), [Tâches et où les trouver](tasks-and-where-to-find-them.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).

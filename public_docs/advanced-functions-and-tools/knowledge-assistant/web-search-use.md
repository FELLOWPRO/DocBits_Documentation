# Utiliser la recherche web dans l'assistant

> Dans Paramètres, Organisation, Fonctions, vous voyez l'état. Activé signifie que l'organisation autorise la fonction. Pour Désactivé, vérifiez les préconditions. Pas encore disponible signifie que vous ne pouvez pas activer cette fonction ici pour le moment. Dans notre environnement de test, les modèles propres et les services MCP étaient activés. La recherche web, les sources de données externes, l'environnement de code et les canaux n'étaient pas encore disponibles. L'affichage d'un interrupteur ne prouve pas à lui seul une connexion utilisable. [Administration](administration.md)

Avec la recherche web, Company Brain peut chercher des **informations publiques sur Internet** en complément de vos propres documents, par exemple l'adresse actuelle d'une entreprise ou le taux d'intérêt de base actuel. Un administrateur l'active par organisation. Elle est **désactivée par défaut**. Cette page s'adresse aux **utilisateurs** ; les administrateurs trouvent les paramètres sous [Activer et contrôler la recherche web](web-search-admin.md).

{% hint style="warning" %}
La recherche web est une fonction **au mieux** (best effort). Les résultats sont des liens accompagnés d'un court extrait de texte provenant de sites web publics. Ils ne sont pas vérifiés et ne remplacent pas une consultation dans un registre officiel. Vérifiez chaque valeur sur la page vers laquelle pointe le résultat.
{% endhint %}

{% hint style="info" %}
Les exemples de cette page sont génériques. Nous avons mesuré le comportement décrit ici sur notre installation de test DocBits Local le 28 novembre 2026. La fiabilité de la recherche web avec vos questions et dans votre environnement n'est pas couverte par cette page.
{% endhint %}

## À quoi ressemble une recherche

1. Vous posez dans **Chat** une question qui nécessite des informations publiques, par exemple : « Quelle est l'adresse enregistrée de ce fournisseur ? »
2. L'assistant propose un texte de recherche. Si votre administrateur n'a pas activé **Web search without confirmation**, vous voyez le texte avec la question « This search text will be sent to the web search: » et vous choisissez **Send** ou **Don't send**. Rien ne quitte DocBits tant que vous n'avez pas confirmé.
3. L'assistant reçoit les résultats et répond en indiquant les sources utilisées. Les résultats web sont des liens vers des pages publiques.

L'écran indique que la recherche web fonctionne dans le mode Smart Reasoning et est désactivée dans Quick Answer. Voir [Choisir le bon agent](choose-the-right-agent.md).

Si votre administrateur a activé **Web search without confirmation**, un texte de recherche issu de votre question est envoyé sans demande. Selon l'avertissement affiché à l'écran, les textes de recherche formulés par l'assistant lui-même sont toujours confirmés.

## Ce que vous pouvez demander

* **Vérifier un fournisseur :** nom et adresse d'une entreprise fournisseur que vous souhaitez comparer avec les données d'une facture.
* **Taux de référence actuels :** par exemple le taux d'intérêt de base actuel lorsque vous contrôlez une clause d'intérêts de retard de votre contrat.

Dans les deux cas, le résultat web est une **indication**. Comparez-le avec la source d'origine avant de l'utiliser.

## Sources

Un résultat se compose d'un **lien et d'un court extrait de texte**, pas du texte de la page. L'assistant indique la source utilisée. Des valeurs telles qu'un taux d'intérêt ou un taux de change ne figurent donc pas toujours dans l'extrait. Si une valeur manque, l'assistant le dit ; ouvrez la page liée et lisez la valeur à cet endroit.

Les résultats web sont du **contenu web non vérifié**. C'est à vous de décider si vous faites confiance à une source.

## Limites du fonctionnement au mieux

* La recherche passe par DocBits **sans clé** et est marquée **Best effort** : avec des requêtes automatisées, elle peut être bloquée ou imprécise, et une recherche ne renvoie alors aucun résultat ou un mauvais résultat.
* Une recherche peut ne renvoyer aucun résultat, un résultat ancien ou un résultat erroné. Des pages peuvent bloquer les requêtes automatisées.
* **Au maximum 3 recherches par question.** Les recherches refusées (**Don't send**) ne comptent pas dans les 3, jusqu'à 10 refus.

## Ce qui ne fonctionne pas

* La recherche web **n'est pas une consultation de registre**. Pour les vérifications du registre du commerce, du numéro fiscal ou du numéro de TVA, utilisez le registre officiel.
* La recherche web ne donne **aucun conseil juridique** et ne prend aucune décision d'approbation ou de paiement.
* L'assistant ne lit pas des sites web entiers ; il travaille avec des liens et de courts extraits.
* **Pas de longs nombres dans le texte de recherche.** L'assistant ne doit pas écrire de longues séquences de chiffres, telles que des numéros de facture, de compte ou des IBAN, dans un texte de recherche. Posez votre question sans le nombre, par exemple uniquement avec le nom de l'entreprise.

## Messages que vous pouvez voir

Les messages sont reproduits tels qu'ils apparaissent à l'écran.

| Message | Signification | Que faire |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | Le commutateur est désactivé. | Demandez à votre administrateur. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Le texte de recherche contenait une longue séquence de chiffres ou d'autres caractères. | Posez votre question sans le nombre, par exemple uniquement avec le nom de l'entreprise. |
| The web search was not sent because it was not confirmed. | Vous avez choisi **Don't send** ou n'avez pas confirmé. | Posez de nouveau la question et confirmez le texte de recherche. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Le service de recherche n'a pas répondu ou n'a rien renvoyé. Cela peut arriver avec une recherche au mieux. | Réessayez plus tard ou consultez directement la valeur sur le site web. |
| Too many web searches in a short time. | Le nombre de recherches est limité. | Patientez un instant. |
| Web search is not allowed for this account. | Votre compte n'a pas le droit de l'utiliser. | Demandez à votre administrateur. |

Voir aussi : [Activer et contrôler la recherche web](web-search-admin.md), [Tâches et où les trouver](tasks-and-where-to-find-them.md), [Choisir le bon agent](choose-the-right-agent.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).

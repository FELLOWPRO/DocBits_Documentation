# Faire expliquer les délais de traitement des factures dans le chat

Si une facture a été payée en retard, Company Brain peut vous dire **où le temps est passé**. Vous posez une question sur une seule facture, et l'assistant explique le délai de traitement étape par étape, avec le nombre de jours pour chaque étape. Il construit la réponse à partir de l'historique du document, des données de la facture et de l'heure d'import.

{% hint style="info" %}
Cette fonction est facultative et **désactivée par défaut**. Un administrateur l'active par organisation (voir [Configurer les délais de traitement des factures](invoice-processing-times-setup.md)). Si l'assistant ne vous fournit pas de chronologie, demandez à votre administrateur si **Invoice processing times** est activé.
{% endhint %}

{% hint style="info" %}
Les exemples de cette page utilisent des **factures de démonstration inventées**. Nous avons mesuré le comportement décrit ici sur notre installation de test DocBits Local le 28 novembre 2026. Le comportement de la fonction avec vos factures et dans votre environnement n'est pas couvert par cette page.
{% endhint %}

## Ce que vous obtenez

Pour une facture, l'assistant explique le délai de traitement selon ces étapes, chacune avec son nombre de jours :

1. **Réception** : la source et l'horodatage d'arrivée de la facture.
2. **Création dans le système**
3. **Extraction**
4. **Validation**
5. **Approbation**
6. **Export**
7. **Paiement**

Si un contrat contient un délai de paiement (par exemple dans un contrat-cadre), l'assistant le compare à l'échéance issue de votre ERP et signale une contradiction le cas échéant. Voir [Conditions contractuelles](#conditions-contractuelles).

## Comment poser la question

1. Ouvrez **Company Brain** → **Chat**.
2. Choisissez l'agent **Smart Reasoning** sous le champ de saisie. Voir [Choisir le bon agent](choose-the-right-agent.md).
3. Posez une question sur une facture et indiquez le **numéro de facture** ou l'**ID du document**.

Exemples de questions :

* « Pourquoi la facture DEMO-UC1-R09 a-t-elle été payée en retard ? »
* « Où le temps est-il passé pour la facture DEMO-UC1-R09 ? »
* « Combien de jours l'approbation de la facture DEMO-UC1-R09 a-t-elle pris ? »
* « Le délai d'escompte a-t-il été manqué pour la facture DEMO-UC1-R09 ? »

L'assistant a besoin d'**une seule facture**. Cette fonction ne répond pas à une question portant sur de nombreuses factures à la fois (« Quelles factures ont été payées en retard ce mois-ci ? »). Voir [Limites](#limites).

## Exemple de réponse

Les valeurs proviennent de la facture de démonstration inventée DEMO-UC1-R09. La formulation d'une réponse varie d'un cas à l'autre ; ce sur quoi vous pouvez compter, c'est que chaque étape indique ses jours.

> **La facture DEMO-UC1-R09 a été payée avec 6 jours de retard.**
>
> * De la réception au paiement : **20 jours** au total, pour un délai de paiement de 14 jours nets.
> * Réception : 10 jours.
> * Approbation : 9 jours.
> * Paiement : 1 jour.

Comment lire ce résultat : les parties les plus longues ont été les 10 premiers jours et les 9 jours d'approbation. Ces deux étapes expliquent l'essentiel du retard. Ouvrez la facture dans DocBits pour voir l'historique derrière chaque étape.

## Conditions contractuelles

Les conditions issues d'un contrat, par exemple le délai de paiement d'un contrat-cadre, sont **lues par l'assistant dans les contrats d'une base de connaissances**. Elles ne sont pas enregistrées sous forme de champs structurés.

* Si le contrat et l'échéance de l'ERP **se contredisent**, l'assistant indique les deux valeurs.
* Pour une facture **sans contrat**, vous voyez « no structured contract ». L'assistant travaille alors uniquement avec les données de la facture.

## Ce que signifie « not recorded »

Certaines étapes ne sont pas enregistrées dans le système pour chaque facture, par exemple l'approbation, l'export ou le paiement. L'assistant ne devine aucune valeur pour une telle étape. Il écrit **« not recorded »**. Cela signifie : DocBits n'a pas d'horodatage pour cette étape, et non que l'étape n'a pris aucun temps.

## Pourquoi « no invoice found » apparaît

Vous ne voyez que les factures de **votre propre vue**. Si votre utilisateur travaille dans une sous-organisation, les factures des autres sous-organisations ne sont **pas trouvées**. L'assistant répond alors « no invoice found » et n'indique pas si la facture existe ailleurs. Si vous pensez que la facture existe, vérifiez le numéro de facture et demandez à votre administrateur dans quelle organisation vous travaillez.

## Limites

* **Pas de montants.** L'assistant explique des délais, pas des sommes. Par exemple, le montant d'un escompte est absent. Un délai d'escompte manqué ne peut être reconnu qu'à travers les jours.
* **Une facture par question.** Une analyse portant sur de nombreuses factures (par exemple le délai de traitement moyen par fournisseur) n'existe pas encore. Elle est prévue, mais pas disponible.
* **L'approbateur en tant que personne n'est pas évalué.** Vous voyez combien de temps l'approbation a pris, pas qui a approuvé.
* **Jours calendaires.** Tous les jours sont des jours calendaires, week-ends et jours fériés compris.
* **Valeurs arrondies.** L'assistant arrondit. Par exemple, une approbation de 8,83 jours est indiquée comme 9 jours.

## Messages que vous pouvez voir

| Message | Signification | Que faire |
| --- | --- | --- |
| no invoice found | Aucune facture portant ce numéro ou cet ID n'existe dans votre vue, ou elle appartient à une autre sous-organisation. | Vérifiez le numéro ou l'ID. Demandez à votre administrateur dans quelle organisation vous travaillez. |
| not recorded (pour une étape) | DocBits n'a pas d'horodatage pour cette étape. | Ouvrez la facture et consultez son historique. |
| no structured contract | Aucune condition contractuelle n'est disponible pour cette facture. | Rien à faire ; l'assistant travaille uniquement avec les données de la facture. |

Voir aussi : [Tâches et où les trouver](tasks-and-where-to-find-them.md), [Choisir le bon agent](choose-the-right-agent.md) et [Ce qu'il peut et ne peut pas faire](what-it-can-and-cannot-do.md).

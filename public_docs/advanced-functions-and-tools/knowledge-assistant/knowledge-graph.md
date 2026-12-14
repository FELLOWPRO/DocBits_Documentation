# Graphe de connaissances : ce qu'il fait et quand l'activer

[Activer le graphe de connaissances](choose-the-right-agent/knowledge-graph-expert.md)

Un **graphe de connaissances** est une carte des éléments présents dans vos documents et de la manière dont ils sont reliés. Pendant qu'il lit un document, Company Brain peut en extraire des **entités** (entreprises, personnes, contrats, commandes, produits) et les **liens** qui les unissent, par exemple « le fournisseur émet une facture » ou « l'entreprise se porte caution du contrat ». Lorsque vous posez une question, l'assistant peut suivre ces liens pour trouver, dans d'autres documents, des passages associés qu'une simple recherche de texte n'atteindrait pas.

Le commutateur s'appelle **Enable Entity-Relationship Extraction** dans les paramètres d'une base de connaissances. Cette page explique ce qu'il fait, ce qu'il coûte et comment exploiter le résultat.

{% hint style="info" %}
Tous les exemples de cette page utilisent des **données de démonstration inventées** : entreprises, numéros de contrat et personnes fictifs. Il ne s'agit pas de données clients.
{% endhint %}

## Quand il est utile

Le graphe vaut la peine d'être activé lorsque vos questions portent sur des **relations entre documents** :

* Quels contrats une partie détient-elle, et qui s'en porte caution ?
* Quelles filiales sont concernées par un accord ?
* Quels rapports renvoient à cette lettre de voiture ?

Il apporte peu pour les questions qui demandent une valeur dans un document (« Quel est le délai de préavis du contrat LV-2607-9239 ? »). La recherche normale y répond sans graphe, plus vite et avec moins d'effort. Ce n'est pas non plus un rapport : les totaux et les filtres portant sur de nombreux documents (« toutes les factures ouvertes supérieures à 10 000 EUR ») proviennent toujours du tableau de bord DocBits.

{% hint style="warning" %}
**Le graphe coûte du temps et de la capacité de modèle.** Lorsqu'il est activé, Company Brain effectue un appel de modèle supplémentaire pour chaque passage de texte lu. L'import des documents dure plus longtemps et consomme davantage de votre quota de modèle. Activez-le pour les bases de connaissances où les liens comptent, pas pour toutes.
{% endhint %}

## Deux commutateurs, deux personnes

Deux paramètres doivent être activés pour qu'une base de connaissances construise un graphe :

| Paramètre | Qui | Où |
| --- | --- | --- |
| **Knowledge graph** (fonction pour toute l'organisation) | Administrateur | **Company Brain** → **Paramètres** → **Organisation** → **Functions**. Désactivé par défaut. Voir [Tâches et où les trouver](tasks-and-where-to-find-them.md#activer-company-brain-administrateur). |
| **Enable Entity-Relationship Extraction** (par base de connaissances) | Toute personne autorisée à modifier la base de connaissances | Base de connaissances > **settings** (symbole d'engrenage) > **Knowledge Graph** |

Si la section **Knowledge Graph** est absente des paramètres d'une base de connaissances, la fonction est désactivée pour votre organisation, ou aucun stockage de graphe n'est disponible. Demandez à votre administrateur.

## L'activer pour une base de connaissances

1. Ouvrez la base de connaissances et choisissez ses **settings** (symbole d'engrenage à côté des onglets **Documents** et **Graph**).
2. Ouvrez **Knowledge Graph**.
3. Activez **Enable Entity-Relationship Extraction**.
4. Enregistrez.

D'autres paramètres apparaissent une fois l'extraction activée :

| Paramètre | Ce qu'il fait |
| --- | --- |
| **Find new connection types automatically** | L'assistant propose aussi des types de lien que personne n'avait listés au préalable. Les propositions restent masquées tant que vous ne les approuvez pas. Voir [Vérifier les types de connexion](review-connection-types.md). |
| **Additional Extraction Instructions** | Dites à l'assistant ce qu'il doit rechercher, avec vos propres mots, jusqu'à 4000 caractères. Par exemple : « Concentre-toi sur les parties au contrat, les montants, les dates d'exécution et les responsabilités. » L'assistant renvoie toujours son résultat dans le format fixé : votre texte ne peut donc pas perturber l'extraction. |
| **Relationship Types** | Les types de lien à rechercher, par exemple `works_at` ou `issues`. Saisissez-les vous-même ou laissez l'assistant en suggérer. |
| **Sample Text** | Un court texte de votre choix pour essayer les paramètres. **Start Extraction** affiche les entités et les liens que l'assistant y trouve. Utilisez-le pour vérifier vos instructions avant de lire de nombreux documents. |

Désactiver l'extraction **efface** l'exemple de texte et la liste des types de relation. Vos instructions supplémentaires sont conservées pour la prochaine fois.

## Ce qui arrive aux documents déjà présents

Le paramètre s'applique aux documents lus **à partir de maintenant**. Lorsque vous le modifiez dans une base de connaissances qui contient déjà des documents, DocBits demande s'il faut **reconstruire l'index** : il relit tous les documents existants avec le nouveau paramètre. Choisissez **Confirm** pour démarrer, ou **Cancel** pour laisser les documents tels quels. Si vous annulez, vous pouvez lancer la reconstruction plus tard depuis **Data Sources**.

Une reconstruction relit chaque document. Avec de nombreux documents, elle prend un certain temps et utilise de la capacité de modèle comme le premier import.

{% hint style="info" %}
La **Stratégie d'indexation** avec ses options **Recherche RAG** et **Base de connaissances Wiki** ne peut plus être modifiée dès qu'une base de connaissances contient des documents, car tous les documents devraient être réindexés. Le graphe de connaissances est un paramètre distinct et propose la reconstruction décrite ci-dessus.
{% endhint %}

## Exploiter le résultat

* **Onglet Graph.** Ouvrez l'onglet **Graph** de la base de connaissances pour voir les entités et leurs liens sous forme d'image.
* **Chat.** La recherche suit automatiquement les liens. Pour les questions sur des relations, choisissez l'agent **Expert du graphe de connaissances**. Il recherche l'entité dans le graphe, puis vérifie chaque nom, numéro et date dans les passages d'origine. Voir [Choisir le bon agent](choose-the-right-agent.md).
* **Vérification.** Contrôlez les types de lien proposés et les sources des liens comme décrit dans [Vérifier les types de connexion](review-connection-types.md) et [Choisir d'où provient une connexion](set-connection-source.md).

## À ne pas confondre avec le graphe du Wiki

Le **Wiki** d'une base de connaissances a sa propre image, qui montre quelles pages du Wiki se renvoient les unes aux autres. C'est une carte de liens entre pages. Le graphe de connaissances de cette page montre les entités et les liens que l'assistant a **trouvés dans vos documents**. Les deux ne dépendent pas l'un de l'autre.

## Limites

* Le graphe vaut ce que vaut l'extraction. L'assistant peut manquer un lien ou nommer une entité différemment dans deux documents. Vérifiez toujours le passage source avant de vous fier à un lien.
* Sans graphe, **Expert du graphe de connaissances** se rabat sur une recherche textuelle et l'indique.
* Le graphe ne donne aucun conseil juridique et ne prend aucune décision d'approbation, de paiement ou de conformité.

## Questions typiques

| Question | Réponse |
| --- | --- |
| Je ne vois pas **Knowledge Graph** dans les paramètres. | La fonction **Knowledge graph** est désactivée pour votre organisation, ou aucun stockage de graphe n'est disponible. Demandez à votre administrateur. |
| Je l'ai activé, mais l'onglet Graph est vide. | Le paramètre s'applique aux documents lus à partir de maintenant. Téléversez de nouveaux documents, ou acceptez la reconstruction pour les documents existants. Attendez que l'état des documents soit **Completed**. |
| Pourquoi l'import est-il plus lent maintenant ? | L'assistant effectue un appel de modèle supplémentaire pour chaque passage de texte. Désactivez l'extraction pour les bases de connaissances où vous n'avez pas besoin des liens. |
| Puis-je modifier plus tard **Recherche RAG** ou **Base de connaissances Wiki** ? | Pas dès que la base de connaissances contient des documents. Créez une nouvelle base de connaissances, ou videz d'abord l'existante. |
| Le graphe remplace-t-il le tableau de bord ? | Non. Les totaux et les filtres portant sur de nombreux documents proviennent du tableau de bord DocBits. |

Voir aussi [Tâches et où les trouver](tasks-and-where-to-find-them.md) et [Modèles, limites et glossaire](models-limits-glossary.md).

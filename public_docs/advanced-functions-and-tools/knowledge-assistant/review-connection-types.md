# Vérifier les types de connexion

Lorsque le Knowledge Assistant lit vos documents, il peut construire un **graphe de connaissances** : les éléments qu'il trouve (entreprises, factures, commandes, contrats) et les **connexions** entre eux, par exemple « le fournisseur émet la facture ». La nature d'une connexion, ici « émet », s'appelle un **type de connexion**.

Lorsque **Find new connection types automatically** est activé, l'assistant propose aussi des types de connexion que personne n'avait indiqués au préalable. Une proposition ne change rien tant que vous n'avez pas décidé : ses connexions restent **masquées** et ne sont pas utilisées dans la recherche ni dans le chat. Vous approuvez, modifiez ou rejetez chaque type, et vous pouvez revenir sur vos décisions.

{% hint style="info" %}
Tous les exemples de cette page utilisent des **données de démonstration inventées** : entreprises, numéros de documents et commandes fictifs. Il ne s'agit pas de données clients.
{% endhint %}

## L'activer

1. Ouvrez la base de connaissances et choisissez ses **paramètres** (symbole d'engrenage à côté des onglets **Documents** et **Graph**).
2. Ouvrez **Knowledge Graph** et activez **Find new connection types automatically**.

Le paramètre s'applique aux documents lus **à partir de maintenant**. Lorsqu'il est désactivé, les connexions sont reprises sans vérification, comme auparavant. Les connexions qui existent déjà ne sont pas modifiées par l'activation.

## Ouvrir la vérification

Vous avez besoin du droit de **modifier** la base de connaissances. Ouvrez l'onglet **Graph**. À côté de la ligne « Showing all … entities », un bouton affiche **N suggestions to review**. Si rien n'est en attente, il affiche **Manage connection types**, de sorte que vous pouvez toujours consulter les types approuvés et rejetés.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Onglet Graph d'une base de connaissances avec le panneau Review connection types à droite : onglets To review, Approved et Rejected, et une liste de types de connexion proposés avec le nombre de connexions et un exemple chacun"><figcaption><p>Le panneau Review connection types à côté du graphe. Chaque type indique son nombre de connexions et un exemple. La capture d'écran montre l'interface en anglais.</p></figcaption></figure>

## Trois listes

| Liste | Ce qu'elle contient | Ce que cela signifie pour la recherche et le chat |
| --- | --- | --- |
| **To review** | Les types trouvés par l'assistant sur lesquels personne n'a encore décidé | Leurs connexions restent masquées jusqu'à votre décision |
| **Approved** | Les types que vous avez approuvés et les types déjà indiqués dans les paramètres de la base de connaissances | Visibles partout |
| **Rejected** | Les types que vous avez refusés | Masqués. Ils ne sont plus proposés tant que vous ne les rétablissez pas |

Chaque onglet affiche son nombre. Lorsqu'il y a beaucoup de types, un champ de recherche apparaît. Chaque liste affiche au maximum les 100 types les plus fréquents.

## Décider d'un type proposé

Cliquez sur un type dans **To review**. Vous voyez des connexions données en exemple, chacune avec le passage du document où elle a été trouvée et le nom du document. Choisissez l'un des trois boutons :

* **Approve.** Le type rejoint les types approuvés. Ses connexions deviennent visibles dans la recherche et le chat.
* **Change …** Ouvre un petit formulaire avec deux possibilités :
  * **Give it another name.** Approuve le type sous un nom de votre choix. Les futures découvertes portant l'ancien nom sont automatiquement classées sous le nouveau.
  * **It is the same as …** Indique que le type signifie la même chose qu'un type approuvé déjà existant (l'assistant présélectionne un type proche lorsqu'il en trouve un). Les connexions passent dans ce type, et les futures découvertes y sont classées.
* **Reject.** Les connexions restent masquées et le type n'est plus proposé.

Après une décision, la vérification passe au type suivant, de sorte que vous pouvez parcourir la liste d'un clic par type.

Si de nombreux types sont en attente, **Approve all found more than once** approuve en une seule fois tous les types qui comptent au moins deux connexions. Le bouton indique combien de types il couvre avant que vous ne cliquiez.

## Annuler

Après une décision, une ligne verte indique ce qui s'est passé et propose **Undo**. Vous pouvez aussi changer d'avis plus tard depuis une autre liste :

* Dans **Approved**, choisissez **Change …** pour renommer un type ou le fusionner avec un autre type approuvé, ou choisissez **Take approval back**. Le type retourne dans **To review** et ses connexions sont de nouveau masquées.
* Dans **Rejected**, choisissez **Restore**. Le type retourne dans **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Panneau Review connection types avec le message indiquant qu'un type a été approuvé et qu'il est désormais visible dans la recherche et le chat, avec le lien Undo"><figcaption><p>Après une décision, le panneau indique ce qui a changé et propose Undo. La capture d'écran montre l'interface en anglais.</p></figcaption></figure>

{% hint style="warning" %}
**Une fusion ne s'annule pas en un clic.** Après **It is the same as …**, les connexions sont déplacées dans l'autre type. En cas de doute, utilisez **Give it another name** ou **Reject** ; les deux peuvent être annulés.
{% endhint %}

## Supprimer définitivement

Un type rejeté conserve ses connexions masquées afin que vous puissiez le rétablir. **Delete for good** dans la liste **Rejected** supprime définitivement ces connexions, après une confirmation qui indique combien de connexions sont supprimées. Le type reste rejeté jusqu'à ce que vous le rétablissiez. C'est la seule étape qui ne peut pas être annulée.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="L'onglet Rejected avec un type rejeté, sa connexion d'exemple et les boutons Restore et Delete for good"><figcaption><p>Un type rejeté avec Restore et Delete for good. La capture d'écran montre l'interface en anglais.</p></figcaption></figure>

## Ce que signifie « masquée »

Les connexions masquées ne sont pas utilisées lorsque l'assistant interroge le graphe de connaissances, et elles ne font pas partie des réponses à vos questions. Dans l'image du graphe, les connexions du type que vous consultez sont dessinées en **traits pointillés**, afin que vous voyiez où elles passent. Les connexions masquées sont conservées ; elles sont seulement écartées tant que vous ne les avez pas approuvées.

## Questions fréquentes

| Question | Réponse |
| --- | --- |
| Je l'ai activé, mais je ne vois aucune suggestion. | Le paramètre s'applique aux documents lus à partir de maintenant. Déposez de nouveaux documents ou retraitez les documents existants. Les suggestions apparaissent lorsque l'assistant trouve un type de connexion qui ne figure pas encore dans votre liste. |
| Deux types signifient la même chose (« émet » et « a émis »). | Ouvrez-en un, choisissez **Change …**, puis **It is the same as …**. |
| J'ai approuvé un type par erreur. | Choisissez **Undo** dans la ligne verte, ou **Take approval back** dans la liste **Approved**. |
| Une personne sans droit de modification peut-elle voir la vérification ? | Non. La vérification est réservée aux personnes autorisées à modifier la base de connaissances. |
| Que devient un type rejeté lorsque de nouveaux documents arrivent ? | Les nouvelles connexions de ce type ne sont pas enregistrées, et le type n'est plus proposé tant que vous ne le rétablissez pas. |

Voir aussi [Choisir d'où provient une connexion](set-connection-source.md) pour autoriser un type de connexion uniquement depuis certaines sources, et [Modèles, limites et glossaire](models-limits-glossary.md).

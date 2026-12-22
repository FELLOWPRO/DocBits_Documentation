# Identifiant de l'article sur le bon de commande

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_item_id_column_po_v2-fr-fr.png" alt="Identifiant de l&#x27;article sur le bon de commande, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## **Objectif :**

Cette carte de workflow est conçue pour comparer les identifiants d'article (item ID) entre un bon de commande et un document associé afin de garantir que les bons articles sont inclus. La carte évalue si l'item ID du bon de commande correspond à l'item ID du document. Cette comparaison peut déclencher des actions en cas d'écarts, garantissant que les articles du document sont alignés sur le bon de commande.

## **Composants de la carte :**

1. **Tous / Tous :**
   * **Descriptif** : définit si la condition s'applique à une ou à toutes les occurrences de comparaison d'item ID.
   * **Possibilités** :
     * **Any** : la condition est satisfaite si un quelconque item ID du bon de commande correspond à l'item ID du document.
     * **All** : la condition n'est satisfaite que si tous les item ID du bon de commande correspondent aux item ID du document.
2. **Opérateur :**
   * **Descriptif** : définit la condition de comparaison de l'item ID du bon de commande à l'item ID du document.
   * **Possibilités** :
     * **Égal à (=)** : vérifie si l'item ID du bon de commande correspond exactement à l'item ID du document.
     * **Pas égal à (≠)** : s'assure que l'item ID du bon de commande ne correspond pas à l'item ID du document.

## **Fonctionnalité :**

* **Évaluation de la condition :** le système compare l'item ID du bon de commande à l'item ID du document en fonction de l'opérateur sélectionné. Si la condition de comparaison est vraie (par ex. les item ID correspondent ou ne correspondent pas), le workflow se poursuit en conséquence.
* **Exécution de l'action :**
  * **Condition vraie** : si la condition est évaluée comme vraie (par ex. l'item ID du bon de commande est égal à l'item ID du document), le workflow se poursuit avec l'action vraie (par ex. approbation ou traitement complémentaire).
  * **Condition fausse** : si la condition est évaluée comme fausse (par ex. l'item ID du bon de commande ne correspond pas à l'item ID du document), le workflow ne se poursuit pas.

## **Mise en place et configuration :**

* Les utilisateurs configurent la carte en sélectionnant l'item ID à la fois dans le bon de commande et dans le document. Ils choisissent ensuite l'opérateur approprié (Equals ou Not Equals) pour définir comment les item ID seront comparés. Enfin, les utilisateurs indiquent si la condition s'applique à une ou à toutes les occurrences des item ID de la comparaison.

## **Scénario d'exemple :**

* Une facture liste un article portant l'ID « ABC123 » et le bon de commande associé inclut également un article portant l'ID « ABC123 ». À l'aide de l'opérateur « Equals », la carte compare l'item ID du document à l'item ID du bon de commande. Puisque les item ID correspondent, le workflow se poursuit sans problème.

## **Conclusion :**

La carte de workflow « Item ID Comparison » garantit que les item ID des documents sont alignés sur ceux des bons de commande. Cela aide à prévenir les écarts dans les listes d'articles et garantit que les bons articles sont traités conformément au bon de commande. La possibilité de comparer en fonction d'une ou de toutes les occurrences offre de la flexibilité dans différents cas d'usage, améliorant l'exactitude et l'efficacité des workflows d'approvisionnement.

**Guides associés** · [préciser la référence des tolérances et comparaisons PO](../../../workflow-learning-path/tolerances-and-po.md) · [Cartes de correspondance de bon de commande - Guide complet](../../po-matching-complete-guide.md)

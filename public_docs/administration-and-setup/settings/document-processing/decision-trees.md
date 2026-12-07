# Arbres de décision

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Comment créer un arbre de décision dans DocBits (conditions, politiques, test et export)
{% endembed %}

## Vue d'ensemble

Un arbre de décision est un tableau de règles : vous décrivez des conditions sur les champs d'un document (par exemple *Total Amount <= 1000*) et ce qui doit être renvoyé lorsque les conditions sont remplies (par exemple un utilisateur ou un groupe). DocBits évalue les règles pour un document et renvoie le résultat, ce qui permet d'automatiser des décisions de routage et d'attribution sans écrire de script. Un usage courant consiste à choisir le groupe d'approbation d'une facture en fonction de son montant.

Les arbres de décision sont utilisés à partir des workflows : une carte de workflow peut demander à un arbre de décision un utilisateur ou un groupe, par exemple pour attribuer une tâche. Voir [Workflow](../../workflow/README.md).

Ouvrez la page depuis **Settings → Document Processing → Decision Trees**. Seuls les administrateurs peuvent la voir.

#### Composants clés

* **Liste des arbres de décision** : il s'agit de l'interface principale dans laquelle tous les arbres de décision existants sont répertoriés. Chaque arbre de décision peut être associé à un type de document spécifique tel qu'une `INVOICE` ou un `QUOTE`.
* **Concepteur d'arbre de décision** : cette interface permet de créer et de modifier des arbres de décision, où vous pouvez définir des règles, des opérateurs et des actions à exécuter lorsque certaines conditions sont remplies.

## Interface des arbres de décision

#### Liste des arbres de décision

La liste des arbres de décision affiche tous les arbres de décision configurés.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-fr.png" alt="Liste des arbres de décision avec les noms et données de l’organisation masqués ; les lignes masquées ne représentent pas une liste vide."><figcaption><p>Liste des arbres de décision avec les noms et données de l’organisation masqués ; les lignes masquées ne représentent pas une liste vide.</p></figcaption></figure>

Chaque entrée affiche :

| Colonne | Description |
|--------|-------------|
| **Name** | Le nom de l'arbre de décision. Cliquez dessus pour ouvrir le concepteur. |
| **Document Type** | Le type de document auquel s'applique l'arbre (par ex. `INVOICE`, `QUOTE`). |
| **Last Modified By** | L'utilisateur ayant modifié l'arbre en dernier. |
| **Last Modified At** | Horodatage de la dernière modification. |
| **Actions** | Menu à trois points pour modifier, copier, exporter ou supprimer l'arbre. |

#### Créer un arbre de décision

1. Cliquez sur **+ Add Decision Tree** dans le coin supérieur droit.
2. Saisissez un **Name** et sélectionnez le **Document Type**.
3. Utilisez le concepteur d'arbre de décision (ci-dessous) pour définir des conditions, des politiques et des résultats.

#### Importer un arbre de décision

Cliquez sur **Import Decision Tree** pour téléverser un fichier d'arbre de décision précédemment exporté (au format JSON). Cela est utile pour copier un arbre d'une organisation ou d'un environnement à un autre.

## Concepteur d'arbre de décision

Le concepteur d'arbre de décision vous permet de configurer les règles qui régissent la manière dont les décisions sont prises.

### **Composants du concepteur d'arbre de décision**

* **Select Decision Tree Policy** : choisit comment plusieurs règles correspondantes sont combinées en un seul résultat. Ce choix est obligatoire ; un arbre ne peut pas être enregistré sans politique. Voir [Politique de l'arbre de décision](#politique-de-larbre-de-decision).
* **Rules** : chaque règle est une ligne. Elle se compose de conditions et d'un résultat.
* **Select Source** : ce menu déroulant vous permet de spécifier le champ source à évaluer.
* **Select Operator** : définit l'opérateur logique (par ex. `<=`, `>=`, `=`, `!=`) à appliquer au champ source.
* **Result** : définit le résultat renvoyé lorsque toutes les conditions de la ligne sont remplies. Pour chaque colonne de résultat, vous choisissez un **Return Type** :

| Return Type | Ce que la règle renvoie |
| --- | --- |
| **Return Value** | Une valeur fixe que vous saisissez. |
| **Return User** | Un utilisateur. Si plusieurs utilisateurs sont renvoyés, seul le premier est attribué. |
| **Return Group** | Un groupe. |
| **Priority** | Un numéro de priorité, utilisé par la politique Priority. |
| **Return Document Field** | La valeur d'un champ de document sélectionné. |
| **Set Document Field** | Écrit une valeur dans un champ de document sélectionné. |

* **Add New Row** : vous permet d'ajouter des règles supplémentaires à l'arbre de décision.

### Exemple de configuration d'un arbre de décision

Cet arbre de décision évalue le champ **Total Amount** et l'attribue à différents groupes selon des conditions prédéfinies. Chaque règle compare le montant total à une valeur spécifique et, selon la condition qui est vraie, le **Group** correspondant est renvoyé.

| Règle | Condition | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Cet arbre de décision évalue deux conditions clés pour déterminer quel groupe doit être attribué : **Total Amount** et **Warehouse Status**. L'arbre utilise des seuils basés sur le montant total pour définir quel groupe est renvoyé, avec la distinction supplémentaire de savoir si l'entrepôt est désigné comme « Warehouse Main », « Warehouse Sub » ou « Not Warehouse Main ».

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Exemple d'arbre de décision Warehouse Status"><figcaption></figcaption></figure>

La manière dont plusieurs règles correspondantes sont combinées dépend de la politique choisie (voir ci-dessous). Notez qu'avec l'exemple ci-dessus, un montant de 800 correspond aux trois règles ; c'est donc la politique qui décide quel groupe est renvoyé.

## Politique de l'arbre de décision

La politique de l'arbre de décision définit la manière dont les multiples règles d'un arbre de décision sont traitées. Choisissez la politique dans **Select Decision Tree Policy**, en haut du concepteur.

| Si vous voulez... | Utilisez |
| --- | --- |
| Garantir qu'une seule règle peut correspondre et traiter tout autre cas comme une erreur | [Unique](decision-trees/unique-policy.md) |
| Prendre la première règle correspondante en partant du haut | [Première](decision-trees/first-policy.md) |
| Donner une priorité à chaque règle et prendre la meilleure | [Priorité](decision-trees/priority-policy.md) |
| Additionner les valeurs de toutes les règles correspondantes | [Collecte (Somme)](decision-trees/collect-sum-policy.md) |
| Obtenir la plus petite ou la plus grande valeur, ou le nombre de règles correspondantes | [Collecte (Min/Max/compter)](decision-trees/collect-min-max-count-policy.md) |
| Obtenir les résultats de toutes les règles correspondantes sous forme de liste, dans l'ordre des règles | [Ordonnance sur les règles](decision-trees/rule-order-policy.md) |
| Accepter plusieurs règles correspondantes uniquement si elles renvoient toutes le même résultat | [N'importe quel](decision-trees/any-policy.md) |
| Trouver une chaîne de deux approbateurs via le demandeur | [Première et adjacente](decision-trees/first-and-adjacent-policy.md) |

Vous pouvez choisir parmi ces politiques :

* [Unique](decision-trees/unique-policy.md)
* [Première](decision-trees/first-policy.md)
* [Priorité](decision-trees/priority-policy.md)
* [Collecte (Somme)](decision-trees/collect-sum-policy.md)
* [Collecte (Min/Max/compter)](decision-trees/collect-min-max-count-policy.md)
* [Ordonnance sur les règles](decision-trees/rule-order-policy.md)
* [N'importe quel](decision-trees/any-policy.md)
* [Première et adjacente](decision-trees/first-and-adjacent-policy.md)
* **First & Next** : renvoie le résultat de la première règle correspondante et le résultat de la règle située juste en dessous.

## **Tester l'arbre de décision**

**Vue d'ensemble :**
Le concepteur d'arbre de décision inclut une fonctionnalité de test pour valider la logique des règles configurées. Cette fonctionnalité permet aux utilisateurs de tester l'arbre de décision en fournissant des valeurs d'entrée spécifiques pour les champs sélectionnés.

**Étapes pour utiliser la fonctionnalité de test :**

1.  **Localiser le bouton de test :**

    * Dans le concepteur d'arbre de décision, repérez le bouton **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Bouton Test de l'arbre de décision" width="563"><figcaption></figcaption></figure>
2.  **Ouvrir la fenêtre contextuelle de test :**

    * Cliquez sur le bouton **Test**.
    * Une fenêtre contextuelle apparaît, fournissant des champs de saisie correspondant aux critères utilisés dans l'arbre de décision.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Fenêtre contextuelle de test de l'arbre de décision" width="421"><figcaption></figcaption></figure>
3. **Fournir des valeurs d'entrée :**
   *   Saisissez des valeurs dans les champs de saisie pour simuler un scénario réel.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Saisie de test de l'arbre de décision" width="428"><figcaption></figcaption></figure>
4.  **Évaluer les résultats :**

    * Après avoir saisi les entrées, l'arbre les traite selon la politique choisie.
    * Le système met en surbrillance la ou les règles qui correspondent aux entrées fournies.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Résultat de test de l'arbre de décision" width="563"><figcaption></figcaption></figure>
5. **Examiner le retour en l'absence de correspondance :**
   * Si aucune règle n'est mise en surbrillance, le système affichera un retour expliquant pourquoi aucune règle ne correspond.
   * Utilisez ce retour pour ajuster les entrées ou examiner la configuration de l'arbre afin d'identifier d'éventuels problèmes.

## Export et enregistrement

* **Save** : enregistre la configuration actuelle de l'arbre de décision.
* **Export** : vous permet d'exporter la configuration de l'arbre de décision, qui peut ensuite être importée dans un autre environnement ou utilisée à des fins de sauvegarde.

## Cas d'usage

* **Workflows d'approbation** — routez les factures vers différents approbateurs en fonction de seuils de montant (par exemple, les montants supérieurs à 10 000 nécessitent l'approbation d'un responsable).
* **Règles de validation** — validez automatiquement les valeurs des champs et signalez les documents qui ne répondent pas aux critères configurés.
* **Attribution séquentielle** — attribuez des documents aux utilisateurs dans un ordre spécifique en fonction de conditions.

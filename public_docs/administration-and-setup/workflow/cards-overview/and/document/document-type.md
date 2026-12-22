# Type de document

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_type_is_isnot_v1-fr-fr.png" alt="Type de document, Version 1" width="634"><figcaption><p>Version 1</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_type_is_isnot_v2-fr-fr.png" alt="Type de document, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

## Objectif :

Cette carte de workflow est conçue pour évaluer si un document correspond à un type spécifique. En vérifiant si le document correspond au type donné, les workflows peuvent se poursuivre ou effectuer des actions alternatives en fonction de cette condition. Cela aide à automatiser les processus où le type de document dicte les étapes suivantes du workflow.

## Composants de la carte :

1. **Opérateur**
   * **Descriptif** : définit si le document doit ou non être du type spécifié.
   * **Possibilités** :
     * **Is** : le document doit correspondre au type spécifié pour que la condition soit vraie.
     * **N'est-ce pas** : le document ne doit pas correspondre au type spécifié pour que la condition soit vraie.
2. **Tapez**
   * **Descriptif** : spécifie le type de document à comparer.
   * **Détail** : il inclut divers types de documents tels que « Invoice », « Purchase Order », etc., en fonction desquels la condition (is/is not) sera évaluée.

## Fonctionnalité :

* **Évaluation de la condition** : le système évalue si le type de document du champ spécifié satisfait la condition définie par l'opérateur. Il compare la valeur du champ au type de document fourni.
* **Exécution de l'action** :
  * **Condition vraie** : si le type de document correspond au type spécifié (ou non, selon l'opérateur), le workflow se poursuit avec la condition vraie. Cela peut déclencher des actions telles que le traitement complémentaire du document, son envoi pour approbation ou l'application de règles spécifiques en fonction du type de document.
  * **Condition fausse** : si le type de document ne correspond pas au type spécifié, le workflow se poursuit avec la condition fausse. Cela peut déclencher des actions alternatives, comme l'acheminement du document vers un processus différent ou l'arrêt des actions ultérieures.

## Mise en place et configuration :

* Les utilisateurs configurent la carte en sélectionnant le champ de document qui contient le type de document dans une liste de champs disponibles. Ensuite, l'opérateur est sélectionné pour définir si le document doit ou non être du type spécifié. Enfin, les utilisateurs définissent la condition de poursuite (vraie ou fausse), qui détermine l'action suivante en fonction du type de document.

## Conclusion :

La carte de workflow **Type de document** permet à un workflow de ne se poursuivre que pour les types de document que vous indiquez. En comparant le type de document, elle aide les organisations à automatiser les tâches d'acheminement et de traitement des documents, garantissant que les documents sont traités de manière appropriée selon leur type.

<!-- workflow-card-practical-example-20261021 -->

## Exemple pratique

**Quand utiliser :** Exécutez une vérification spécifique à la facture.

**Configuration :** Sélectionnez le type de document `Invoice` et l'opérateur égal.

**Résultat attendu et contre-exemple :** Une facture est acceptée. Un avoir ne remplit pas cette condition.

Il s’agit d’une configuration illustrative et du résultat attendu. Utilisez les champs, utilisateurs et groupes configurés dans votre organisation de test ; cela ne veut pas dire que cet exemple a été exécuté.

**Guides associés** · [Comprendre et configurer les cartes de workflow](../../../workflow-learning-path/card-reference-standard.md) · [Journaux de workflow](../../../workflow-logs.md)

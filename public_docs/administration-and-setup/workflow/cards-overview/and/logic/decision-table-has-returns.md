# La table de décision renvoie des résultats

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_decision_tree_data_v2-fr-fr.png" alt="La table de décision renvoie des résultats, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_decision_tree_data_v3-fr-fr.png" alt="La table de décision renvoie des résultats, Version 3" width="634"><figcaption><p>Version 3</p></figcaption></figure>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-decision-table/v1/fr.mp4" %}

**Vidéo:** Carte: Table de décision renvoie des résultats · 0:48 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-decision-table/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Table de décision renvoie des résultats** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-decision-table/v1/fr.mp4#t=0.25)

La carte Table de décision renvoie des résultats exécute une table de décision pour le document. Choisissez la table, par exemple Example approvers, et si ses données renvoyées sont stockées pour les cartes suivantes.

**Une ligne correspondante signifie vrai** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-decision-table/v1/fr.mp4#t=17.983)

Si une ligne de la table correspond au document, la carte est vraie. Si aucune ligne ne correspond, elle est fausse. Les données stockées servent aux cartes suivantes, comme les cartes d'attribution. Un Workflow ne garde que le dernier résultat stocké.

**Exemple : approbateurs depuis une table** · [0:33](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-decision-table/v1/fr.mp4#t=33.883)

Par exemple, la table trouve les approbateurs pour le montant de la facture et les stocke, puis la carte suivante leur attribue la facture. Si la table ne trouve personne, la carte est fausse et l'attribution ne s'exécute pas.

</details>

## **Objectif :**

Cette carte DocBits vérifie si une table de décision spécifiée renvoie des valeurs pour un document donné et détermine si les données renvoyées doivent être utilisées dans les étapes ultérieures du workflow. Elle garantit que les workflows peuvent s'adapter dynamiquement en fonction des résultats de la table de décision.

## **Fonctionnalité :**

* **Validation de la table de décision :** cette carte vérifie si la table de décision sélectionnée fournit des valeurs de retour pour le document en cours de traitement.
* **Sélection de la table de décision :** les utilisateurs spécifient le nom de la table de décision à vérifier.
* **Utiliser les données de retour :** les utilisateurs peuvent indiquer s'il faut utiliser les données de retour dans les cartes ultérieures à l'aide d'un paramètre **Booléen** :
  * **True :** les données de retour sont disponibles et seront utilisées dans les étapes ultérieures du workflow.
  * **False :** les données de retour ne seront pas utilisées et le workflow se poursuit sans elles.

## **Utilisation :**

Cette carte est idéale pour les workflows impliquant une logique conditionnelle ou une prise de décision fondée sur des règles prédéfinies dans une table de décision. Elle garantit une intégration fluide des sorties de la table de décision dans les processus de workflow.

## **Scénario d'exemple :**

* Un utilisateur configure la carte pour vérifier les valeurs de retour de la table de décision **« Règles de traitement des factures »**. Le **Booléen** est défini sur **True**, indiquant que les données de retour (par ex. les exigences d'approbation) seront utilisées dans les cartes ultérieures pour guider les décisions du workflow.

En utilisant la carte « Decision Table Check », les organisations peuvent renforcer la flexibilité du workflow, rationaliser le traitement fondé sur des règles et garantir la cohérence de la prise de décision au sein des workflows automatisés.

**Guides associés** · [Quand mon workflow s’exécute-t-il ?](../../../workflow-learning-path/workflow-execution-model.md) · [choisir Field is, Docfield is ou Compare two Fields](../../../workflow-learning-path/field-conditions.md)

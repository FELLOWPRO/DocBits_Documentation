# Liste des conditions d'état du document

<figure><img src="../../../../../.gitbook/assets/workflow_card_condition_doc_status_is_isnot_in_list_v2-fr-fr.png" alt="Liste des conditions d&#x27;état du document, Version 2" width="634"><figcaption><p>Version 2</p></figcaption></figure>

**Objectif**

Cette carte est conçue pour contrôler les actions du workflow en fonction du statut actuel d'un document, en utilisant une logique conditionnelle pour déclencher ou restreindre certains processus. Elle garantit que les documents ne progressent dans les workflows que lorsqu'ils satisfont des critères de statut prédéfinis.

**Composants de la carte**

1. **Opérateur**
   * **Descriptif** : détermine comment le statut du document sera évalué par rapport à une condition spécifiée.
   * **Possibilités** :
     * **Est** : déclenche les actions associées si le statut actuel du document correspond à l'un des statuts spécifiés.
     * **N'est pas** : déclenche les actions si le statut du document ne correspond à aucun des statuts spécifiés.
2. **Statut (Liste)**
   * **Descriptif** : liste les statuts spécifiques auxquels le statut actuel du document sera comparé.
   * **Statuts disponibles** : Erreur, Erreur d'exportation, Terminé, Rejeté, Prêt pour la révision, Prêt pour la validation, Validé en attente d'approbation, Approuvé en attente de deuxième approbation, Exporté et TVA VERTEX REJETÉE. Vous pouvez en sélectionner plusieurs.

**Fonctionnalité**

* **Identification du statut** : identifie automatiquement le statut actuel d'un document à mesure qu'il progresse dans le workflow du système ERP.
* **Évaluation de la condition** : applique l'opérateur choisi (**Est** ou **N'est pas**) au statut du document par rapport aux statuts listés :
  * Si **Est**, elle vérifie si le statut du document correspond à un statut de la liste.
  * Si **N'est pas**, elle vérifie si le statut du document n'apparaît pas dans la liste.
* **Exécution de l'action** : selon le résultat de l'évaluation de la condition :
  * **True** : exécute des actions ou des workflows prédéfinis si la condition est satisfaite.
  * **False** : ignore ou déclenche des workflows alternatifs si la condition n'est pas satisfaite.
* **Intégration au workflow** : s'intègre en toute fluidité avec les autres composants du workflow, garantissant que le traitement des documents est coordonné dans l'ensemble du système.

**Interactions utilisateur**

* **Mise en place et configuration** : les utilisateurs configurent la carte en sélectionnant l'opérateur et en spécifiant les statuts concernés. Cette configuration peut faire appel à de simples menus déroulants ou cases à cocher pour sélectionner les statuts et les opérateurs.
* **Surveillance et gestion** : les utilisateurs peuvent suivre l'activité de la carte via un tableau de bord, qui donne un aperçu des conditions de statut surveillées et des actions effectuées en fonction de ces conditions.
* **Gestion des erreurs et alertes** : permet de configurer des alertes en cas d'échecs de processus ou d'incohérences dans les statuts de document attendus, permettant des réponses rapides aux problèmes opérationnels.

#### Conclusion

La carte de workflow « Document Status Condition » est essentielle pour garantir que les documents sont traités correctement selon leur statut actuel, renforçant le contrôle et l'efficacité au sein du système ERP. Documenter clairement cette carte dans le manuel du système aidera les utilisateurs à la mettre en œuvre et à la gérer efficacement, en exploitant sa fonctionnalité pour maintenir des workflows documentaires fluides et conformes. Cette carte est particulièrement utile pour gérer les cycles de vie des documents et garantir que seuls les documents satisfaisant des critères spécifiques passent aux étapes suivantes des processus métier.

<!-- workflow-card-complete-example-20261021 condition_doc_status_is_isnot_in_list -->

### Exemple de liste d'état

**Configuration :** Choisissez l'opérateur qui nécessite que l'état actuel soit dans la liste. Sélectionnez **Validé en attente d'approbation** et **Approuvé en attente de deuxième approbation** dans la liste des statuts.

**Résultat attendu et contre-exemple :** La condition est vraie pour un document avec l'un ou l'autre statut sélectionné. C'est faux pour un document de statut **Prêt pour la validation**. Avec l'opérateur qui exige que le statut soit en dehors de la liste, ces résultats de condition s'inversent. Inspectez la liste réelle plutôt que de comparer une valeur de texte libre séparée par des virgules.

Il s'agit d'une configuration de test illustrative et du résultat attendu ; il n'a pas été exécuté. Utilisez les données et les destinataires configurés dans votre organisation de test.
{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/fr.mp4" %}

**Vidéo:** Carte: Statut du document : l'un d'une liste · 0:35 · [Sous-titres (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/fr.vtt)

<details>

<summary>Transcription</summary>

**Statut du document : l'un d'une liste** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/fr.mp4#t=0.25)

La carte Statut du document dans une liste compare le statut du document à plusieurs statuts à la fois. Choisissez Est ou N'est pas, puis les statuts. Est réussit quand le document a l'un d'eux.

**Exemple : deux statuts, un rappel** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/card-doc-status-list/v1/fr.mp4#t=18.25)

Par exemple, le rappel part tant qu'une facture est Prêt pour la validation ou Validé en attente d'approbation : la carte Quand pour les factures, puis Statut du document dans cette liste, puis le rappel. Dans tout autre statut, le document n'atteint pas le rappel.

</details>

**Guides associés** · [Changer le statut sans relancer votre Workflow](../../../workflow-learning-path/status-and-reentry.md) · [Quand mon workflow s’exécute-t-il ?](../../../workflow-learning-path/workflow-execution-model.md)

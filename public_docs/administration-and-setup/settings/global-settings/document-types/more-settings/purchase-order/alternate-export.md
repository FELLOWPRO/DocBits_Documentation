# Exportation alternative

Une **exportation alternative** ajoute une seconde option d'exportation à la liste déroulante d'exportation de l'écran de rapprochement des commandes d'achat. L'option n'apparaît que tant que le document a un statut que vous choisissez, et elle exporte avec une configuration d'exportation que vous choisissez. Utilisez-la lorsque les documents d'un certain statut nécessitent une exportation différente de l'exportation standard, par exemple une autre cible ou un autre mappage de champs pour les documents approuvés et en attente d'exportation. Le statut détermine la disponibilité de l'option ; il ne désigne pas le statut écrit après l'exportation.

Le réglage se trouve dans la section **Paramètres d'exportation** du type de document, et non dans la section Bon de commande. Cette page explique comment le configurer.

## Trouver la configuration

1. Ouvrez **Paramètres → Traitement des documents → Types de documents**.
2.  Repérez la carte du type de document et ouvrez ses paramètres avec l'engrenage (**Plus de paramètres**).

<figure><img src="../../../../../../.gitbook/assets/site-extra-document-types-fr.png" alt="Exemple de la liste des types de documents et de leurs engrenages de configuration."><figcaption><p>Exemple de la liste des types de documents et de leurs engrenages de configuration.</p></figcaption></figure>

3.  Dépliez **Paramètres d'exportation** et activez **Exportation alternative**.

    <figure><img src="../../../../../../.gitbook/assets/po-settings-alternate-export-20261103-fr.png" alt="Paramètres d'exportation du type de document Facture avec Exportation alternative activé, le choix du statut et la configuration d'exportation"><figcaption><p>L'interrupteur <strong>Exportation alternative</strong> dans <strong>Paramètres d'exportation</strong>. Une fois activé, <strong>Statut</strong> et <strong>Configuration d'exportation</strong> apparaissent à côté.</p></figcaption></figure>

## Définir la disponibilité

Une fois le réglage activé, vous pouvez choisir un statut de document et attribuer une configuration d'exportation prédéfinie.

* **Statut** — le statut du document pour lequel l'option d'exportation supplémentaire est proposée.
* **Configuration d'exportation** — la configuration d'exportation utilisée par cette option.

Pour créer ou modifier des configurations d'exportation, consultez [Export](../../../../document-processing/export/README.md).

Choisissez l'un des statuts suivants. Des statuts comme **Validé, en attente d'exportation** ou **Approuvé, en attente d'exportation** sont des choix typiques, car le document est alors prêt à quitter DocBits :

* Classifié
* En attente de confirmation
* En attente d'approbation
* En attente de seconde approbation
* Validé, en attente d'exportation
* Approuvé, en attente d'exportation
* Rejeté
* Terminé
* Exporté
* En attente
* Workflow
* Erreur
* En révision

Après la configuration, l'option d'exportation supplémentaire apparaît dans les options d'exportation de l'écran de rapprochement des commandes d'achat. Elle utilise la configuration d'exportation indiquée et n'est proposée que tant que le document a le statut défini.

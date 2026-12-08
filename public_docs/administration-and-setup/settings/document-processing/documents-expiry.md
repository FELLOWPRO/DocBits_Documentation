# Expiration des documents

**Documents Expiry** (Expiration des documents) détermine combien de temps DocBits conserve vos documents. Après la période que vous choisissez, DocBits supprime automatiquement les documents. Les paramètres s'appliquent à toute l'organisation et seuls les administrateurs peuvent les modifier. Utilisez-les pour respecter vos propres règles de conservation et vos exigences de protection des données, et pour maîtriser le volume de données stockées.

{% hint style="warning" %}
La suppression est automatique et concerne tous les documents plus anciens que la période choisie. Elle s'applique aussi **rétroactivement** : lorsque vous enregistrez une période, les documents déjà plus anciens que cette période sont supprimés lors de la prochaine exécution du nettoyage, qui suit dans les minutes qui viennent et ne donne aucun avertissement préalable. Avec **Supprimer le document après**, cela inclut des documents encore en cours de traitement, par exemple en vérification, en approbation ou en attente d'exportation.

Les documents supprimés sont marqués comme supprimés (suppression logique). L'application ne propose aucun moyen de les restaurer. Convenez des périodes avec les services qui ont besoin des documents et assurez-vous que la copie exportée dans votre ERP ou votre archive est complète avant l'expiration des documents.
{% endhint %}

## Où le trouver

**Paramètres → Traitement des documents → Expiration des documents**. La page s'intitule **Paramètres généraux des documents** et contient une carte repliable, **Expiration des documents**, ouverte par défaut. Elle est réservée aux administrateurs.

Il n'y a pas de bouton **Save**. La modification d'une liste déroulante enregistre immédiatement la valeur et affiche le message *Saved Successfully!*.

<figure><img src="../../../.gitbook/assets/documents-expiry-full-20261207-fr.png" alt="Page Paramètres généraux des documents avec la carte Expiration des documents et ses deux paramètres, Supprimer le document après (48 Heures) et Supprimer le document terminé après (4 Semaines)"><figcaption><p>Les deux paramètres de conservation de Documents Expiry.</p></figcaption></figure>

## Les deux paramètres

| Paramètre | S'applique à |
| --- | --- |
| **Supprimer le document après** | Les documents en général, quel que soit leur statut. |
| **Supprimer le document terminé après** | Les documents terminés : ceux dont le statut est classified, error, export error, e-invoice validation failed ou finished. Les documents au statut **exported** ne sont **pas** couverts par ce paramètre. |

Les deux périodes sont comptées à partir du **téléversement** du document, et non de sa dernière modification ni de son achèvement. Les deux paramètres sont indépendants : si les deux sont définis, un document terminé est supprimé dès qu'il est plus ancien que la plus courte des deux périodes.

Utilisez le second paramètre si les documents terminés doivent être supprimés plus tôt que les documents encore en cours de traitement. Pour chaque paramètre, choisissez une période dans la liste déroulante :

<figure><img src="../../../.gitbook/assets/documents-expiry-dropdown-20261207-fr.png" alt="La liste déroulante ouverte de Supprimer le document terminé après avec les entrées (vide), Par défaut, 48 Heures, 1 Semaine, 2 Semaines et 4 Semaines ; 4 Semaines est sélectionné"><figcaption><p>Les périodes de conservation disponibles.</p></figcaption></figure>

| Option | Signification |
| --- | --- |
| *(vide)* | Aucune suppression automatique par ce paramètre. |
| **Par défaut** | Aucune suppression automatique par ce paramètre. |
| **48 Heures** | Les documents sont supprimés après 48 heures. |
| **1 Semaine** | Les documents sont supprimés après une semaine. |
| **2 Semaines** | Les documents sont supprimés après deux semaines. |
| **4 Semaines** | Les documents sont supprimés après quatre semaines. |

## Points à prendre en compte

* **L'exportation n'est pas la conservation.** Une exportation réussie ne signifie pas que le document a déjà été supprimé dans DocBits. La suppression d'un document dans DocBits ne supprime pas la copie dans votre ERP ou votre archive.
* **Les sauvegardes suivent leur propre calendrier.** La suppression d'un document dans DocBits ne supprime pas les copies de sauvegarde au même moment. Elles expirent à la fin de la période de conservation de la sauvegarde concernée.
* **D'autres données suivent d'autres règles.** Les fichiers OCR temporaires, les journaux et les sauvegardes ne sont pas contrôlés par ce paramètre. La page [Stockage, conservation et suppression des données](../../../security/data-storage-and-retention.md) explique les différences.
* **La période la plus courte est de 48 heures.** La liste déroulante n'offre pas de période plus courte.
* **Vérifiez les valeurs effectives.** **Par défaut** et l'option vide ne suppriment rien d'elles-mêmes. Choisissez l'une des périodes si les documents doivent être supprimés.
* **Testez d'abord.** Choisissez d'abord une période longue et ne la raccourcissez que lorsque vous êtes certain que plus personne n'a besoin des documents.

# Carte des Numéros d'Article Fournisseur

## Aperçu

La **Carte des Numéros d'Article Fournisseur** (**Supplier Item Number Map**) est un tableau des correspondances entre vos numéros d'article internes et les numéros d'article qu'un fournisseur utilise pour le même produit. DocBits utilise ces correspondances lors du rapprochement des commandes d'achat, afin qu'une ligne de facture portant le numéro d'article du fournisseur puisse être appariée à la ligne de commande qui porte votre numéro d'article. En tant qu'administrateur, vous pouvez examiner le tableau et supprimer les correspondances incorrectes.

## Où le trouver

Allez dans **Paramètres → Traitement des documents → Types de documents**, sélectionnez l'icône d'engrenage (**Plus de Paramètres**) sur la carte du type de document et faites défiler jusqu'à la carte **Carte des Numéros d'Article Fournisseur** à la fin de la page, sous les paramètres du bon de commande.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-fr.png" alt="Le tableau de la Carte des Numéros d'Article Fournisseur"><figcaption><p>La Carte des Numéros d'Article Fournisseur dans les paramètres du type de document.</p></figcaption></figure>

## Le tableau

| Colonne | Signification |
| --- | --- |
| **ID Fournisseur** | Identifiant du fournisseur. |
| **Numéro d'Article** | Votre numéro d'article interne. |
| **Numéro d'Article Fournisseur** | Le numéro d'article que le fournisseur utilise pour le même produit. |
| **Action** | Supprimer la correspondance (icône de corbeille). |

Utilisez le champ de recherche au-dessus du tableau (**Rechercher par colonne**) pour trouver une entrée par ID fournisseur, numéro d'article ou numéro d'article fournisseur.

## Supprimer une correspondance incorrecte

1. Trouvez l'entrée avec le champ de recherche.
2. Cliquez sur l'icône de corbeille dans la colonne **Action**.
3. Confirmez l'invite.

Le tableau ne peut pas être modifié directement. Supprimez une correspondance lorsqu'elle est erronée, car une correspondance incorrecte peut conduire à apparier des lignes au mauvais article. Examinez le tableau après qu'un fournisseur a modifié sa numérotation d'articles.

{% hint style="warning" %}
La suppression d'une entrée ne peut pas être annulée depuis ce tableau. Vérifiez l'ID fournisseur et les deux numéros d'article avant de confirmer.
{% endhint %}

**Guides associés** · [Règles de Correspondance des Bons de Commande](purchase-order-matching-rules.md) · [préciser la référence des tolérances et comparaisons PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

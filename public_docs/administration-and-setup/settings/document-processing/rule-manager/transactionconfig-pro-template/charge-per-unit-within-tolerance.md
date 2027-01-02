# Cas 12, 13 : Ligne de frais - Frais par unité dans la tolérance

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Les frais par unité indiqués sur la facture se situent dans la plage de tolérance acceptable par rapport au bon de commande.

## Action :

Le mappage d’exemple accepte les frais par unité tels que facturés et traite la transaction sans ajustement.

## Exemple :

* **Bon de commande (BC) :**
  * Frais par unité : 5,00 USD
  * Quantité : 500 unités
  * Montant total des frais : 2 500,00 USD
* **Facture reçue :**
  * Frais par unité : 5,10 USD — soit 2 % au-dessus de la valeur du BC, dans la tolérance configurée de ±3 %.
  * Quantité : 500 unités
  * Montant total des frais : 2 550,00 USD
* **Niveaux de tolérance :**
  * Tolérance des frais par unité : ±3 %

Étant donné que les frais par unité (5,10 USD) se situent dans la plage de tolérance acceptable de 3 % par rapport au bon de commande, le mappage d’exemple procède comme suit :

1. **Accepter les frais par unité :** le mappage d’exemple accepte les frais facturés par unité de 5,10 USD, car ils se situent dans la limite de tolérance définie.
2. **Traiter la transaction :** le mappage d’exemple traite la facture avec le montant total des frais calculé à partir des frais facturés par unité et de la quantité :
   * **Montant total des frais = Quantité × Frais par unité**
   * **Montant total des frais = 500 unités × 5,10 USD = 2 550,00 USD**
3. **Finaliser la facture :** le mappage d’exemple traite la transaction sans aucun ajustement et accepte la facture telle quelle.

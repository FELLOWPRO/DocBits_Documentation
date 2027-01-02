# Cas 12, 13 : Frais d’en-tête - Frais par unité dans la tolérance

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Les frais d’en-tête par unité se situent dans la plage de tolérance acceptable par rapport au bon de commande.

## Action :

Le mappage d’exemple traite les frais d’en-tête tels que facturés, sans ajustement.

## Exemple :

* **Bon de commande (BC) :**
  * Frais d’en-tête par unité : 3,50 USD
  * Quantité : 1 200 unités
  * Montant total des frais d’en-tête : 4 200,00 USD
* **Facture reçue :**
  * Frais d’en-tête par unité : 3,55 USD — soit 1,43 % au-dessus de la valeur du BC, dans la tolérance configurée de ±2 %.
  * Quantité : 1 200 unités
  * Montant total des frais d’en-tête : 4 260,00 USD
* **Niveaux de tolérance :**
  * Tolérance des frais d’en-tête par unité : ±2 %

Étant donné que les frais d’en-tête par unité (3,55 USD) se situent dans la plage de tolérance acceptable de 2 % par rapport au bon de commande, le mappage d’exemple procède comme suit :

1. **Accepter les frais d’en-tête par unité :** le mappage d’exemple accepte les frais d’en-tête facturés par unité de 3,55 USD, car ils se situent dans la limite de tolérance définie.
2. **Traiter les frais d’en-tête :** le mappage d’exemple traite la facture avec le montant total des frais d’en-tête calculé à partir des frais facturés par unité et de la quantité :
   * **Montant total des frais d’en-tête = Quantité × Frais d’en-tête par unité**
   * **Montant total des frais d’en-tête = 1 200 unités × 3,55 USD = 4 260,00 USD**
3. **Finaliser la facture :** le mappage d’exemple traite la transaction sans aucun ajustement et accepte la facture telle quelle.

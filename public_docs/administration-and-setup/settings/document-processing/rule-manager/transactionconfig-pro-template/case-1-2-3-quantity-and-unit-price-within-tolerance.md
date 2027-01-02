# Cas 1, 2, 3: Quantité et prix unitaire dans les tolérances

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité et le prix unitaire sur la facture se situent dans une plage de tolérance acceptable par rapport au bon de commande.

## Action :

Le mappage d'exemple accepte les valeurs de la facture et calcule le montant total en fonction de la quantité et du prix unitaire fournis.

## Exemple :

**Bon de commande :**

Quantité : 100 unités

Prix unitaire : 10,00 USD par unité

Montant total : 1 000,00 USD

**Facture reçue :**

Quantité : 101 unités — 1 % au-dessus de la valeur du bon de commande, dans la limite de tolérance fixée à ±2 %.

Prix unitaire : 10,05 USD par unité — 0,5 % au-dessus de la valeur du bon de commande, dans la limite de tolérance fixée à ±1 %.

Montant total : 1 015,05 USD

**Seuils de tolérance :**

Tolérance sur la quantité : ±2 %

Tolérance sur le prix unitaire : ±1 %


Étant donné que la quantité (101 unités) et le prix unitaire (10,05 USD) se situent tous deux dans les niveaux de tolérance acceptables par rapport au bon de commande, le mappage d'exemple procède ainsi :


1. **Accepter les valeurs de la facture :** La quantité et le prix unitaire sur la facture sont acceptés comme valides car ils se situent dans les limites de tolérance définies.

2. **Calculer le Montant Total :** Le montant total est calculé à partir des valeurs acceptées :

* Montant total = Quantité × Prix unitaire

* Montant total = 101 unités × 10,05 USD par unité = 1 015,05 USD

3. **Traiter la facture :** La facture est traitée pour un montant total de 1 015,05 USD et les écritures comptables sont mises à jour en conséquence.

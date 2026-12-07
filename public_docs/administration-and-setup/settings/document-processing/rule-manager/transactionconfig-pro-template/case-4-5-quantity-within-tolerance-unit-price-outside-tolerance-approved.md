# Cas 4, 5 : Quantité dans la tolérance, prix unitaire hors tolérance (approuvé)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

La quantité de la facture est dans la tolérance, mais le prix unitaire est en dehors de la plage de tolérance acceptable. Cet écart de prix unitaire a toutefois été examiné et approuvé par les responsables compétents.

## Action :

Le mappage d’exemple ajuste le prix unitaire pour qu’il corresponde au bon de commande et applique les frais de ligne nécessaires pour tenir compte de la différence.

## Exemple :

**Bon de commande (BC) :**

Quantité : 100 unités

Prix unitaire : $10.00 par unité

Montant total : $1,000.00

**Facture reçue :**

Quantité : 100 unités (dans la tolérance)

Prix unitaire : $11.00 par unité (hors de la tolérance de ±5 %)

Montant total : $1,100.00

**Niveaux de tolérance :**

Tolérance de quantité : ±2 %

Tolérance de prix unitaire : ±5 % (plage attendue : $9.50 à $10.50)

**Approbation :**

* Le prix unitaire de $11.00 est hors de la plage de tolérance, mais a été approuvé manuellement par le service compétent.

Puisque la quantité est dans la tolérance et que le prix unitaire est hors tolérance (mais approuvé), le mappage d’exemple procède comme suit :

1. **Ajuster le prix unitaire** : le mappage d’exemple ramène le prix unitaire à celui du BC, car l’écart a été approuvé :

* **Prix unitaire ajusté = $10.00 par unité**

* **Montant total ajusté = 100 unités × $10.00 par unité = $1,000.00**

2. **Appliquer des frais de ligne pour la différence** : le prix unitaire approuvé de $11.00 étant supérieur au prix unitaire du BC de $10.00, le mappage d’exemple applique des frais de ligne pour tenir compte de cette différence :

* **Montant des frais de ligne = (Prix unitaire facturé approuvé - Prix unitaire du BC) × Quantité**

* **Montant des frais de ligne = ($11.00 - $10.00) × 100 unités = $100.00**

3. **Traiter la facture** : le mappage d’exemple traite la facture avec :

* **Montant de base :** $1,000.00

* **Frais de ligne :** $100.00

* **Montant total traité :** $1,100.00

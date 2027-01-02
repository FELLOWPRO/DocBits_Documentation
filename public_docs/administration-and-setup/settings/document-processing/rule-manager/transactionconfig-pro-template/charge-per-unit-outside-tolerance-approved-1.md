# Cas 14 : Ligne de frais - Frais par unité hors tolérance (approuvé)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Les frais par unité sont hors tolérance, mais ont été approuvés.

## Action :

Le mappage d’exemple accepte les frais par unité et applique les frais approuvés, puis traite la transaction en conséquence.

## Exemple :

* **Bon de commande (BC) :**
  * Frais par unité : 4,50 USD
  * Quantité : 1 000 unités
  * Montant total des frais : 4 500,00 USD
* **Facture reçue :**
  * Frais par unité : 5,00 USD — soit 11,11 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±5 % ; approuvés.
  * Quantité : 1 000 unités
  * Montant total des frais : 5 000,00 USD
* **Niveaux de tolérance :**
  * Tolérance des frais par unité : ±5 %

Étant donné que les frais par unité (5,00 USD) sont hors de la plage de tolérance acceptable de 5 % mais ont été approuvés, le mappage d’exemple procède comme suit :

1. **Accepter les frais par unité approuvés :** le mappage d’exemple accepte les frais facturés par unité de 5,00 USD, car ils ont été approuvés bien qu’ils dépassent la limite de tolérance.
2. **Traiter la transaction :** le mappage d’exemple traite la facture à partir des frais par unité approuvés et de la quantité :
   * **Montant total des frais = Quantité × Frais par unité approuvés**
   * **Montant total des frais = 1 000 unités × 5,00 USD = 5 000,00 USD**
3. **Finaliser la facture :** le mappage d’exemple traite la transaction avec les frais approuvés, pour un montant total de 5 000,00 USD.

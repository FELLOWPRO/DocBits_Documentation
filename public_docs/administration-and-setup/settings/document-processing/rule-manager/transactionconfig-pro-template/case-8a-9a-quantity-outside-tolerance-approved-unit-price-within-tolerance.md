# Cas 8a, 9a : Quantité hors tolérance (approuvée), prix unitaire dans la tolérance

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

La quantité de la facture est en dehors de la tolérance acceptable, mais a été approuvée, tandis que le prix unitaire reste dans la tolérance.

## Action :

Le mappage d’exemple accepte la quantité approuvée et le prix unitaire de la facture, puis traite la transaction en conséquence.

## Exemple :

* **Bon de commande (BC) :**
  * Quantité : 150 unités
  * Prix unitaire : 12,00 USD par unité
  * Montant total : 1 800,00 USD
* **Facture reçue :**
  * Quantité : 160 unités — soit 6,67 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±5 % ; approuvée.
  * Prix unitaire : 12,00 USD par unité (dans la tolérance)
  * Montant total : 1 920,00 USD
* **Niveaux de tolérance :**
  * Tolérance de quantité : ±5 %
  * Tolérance de prix unitaire : ±2 %

Étant donné que la quantité (160 unités) dépasse la limite de tolérance acceptable mais a été approuvée, et que le prix unitaire (12,00 USD) est dans la plage acceptable, le mappage d’exemple procède comme suit :

1. **Accepter la quantité approuvée :** le mappage d’exemple reconnaît que la quantité a été approuvée bien qu’elle soit hors de la plage de tolérance habituelle.
2. **Accepter le prix unitaire :** le prix unitaire de 12,00 USD par unité est dans la tolérance acceptable ; il est donc accepté tel que facturé.
3. **Traiter la transaction :** le mappage d’exemple calcule le montant total à partir de la quantité approuvée et du prix unitaire :
   * **Montant total = Quantité × Prix unitaire**
   * **Montant total = 160 unités × 12,00 USD par unité = 1 920,00 USD**
4. **Finaliser la facture :** le mappage d’exemple traite la facture avec le montant total de 1 920,00 USD, qui reflète la quantité approuvée et le prix unitaire accepté.

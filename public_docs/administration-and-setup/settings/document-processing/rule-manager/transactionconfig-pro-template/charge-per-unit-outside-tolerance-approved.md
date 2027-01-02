# Cas 14 : Frais d’en-tête - Frais par unité hors tolérance (approuvé)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Les frais d’en-tête par unité sont hors tolérance, mais ont été approuvés.

## Action :

Le mappage d’exemple traite les frais par unité approuvés et les applique à la transaction.

## Exemple :

* **Bon de commande (BC) :**
  * Frais d’en-tête par unité : 2,50 USD
  * Quantité : 2 000 unités
  * Montant total des frais d’en-tête : 5 000,00 USD
* **Facture reçue :**
  * Frais d’en-tête par unité : 3,00 USD — soit 20 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±5 % ; approuvés.
  * Quantité : 2 000 unités
  * Montant total des frais d’en-tête : 6 000,00 USD
* **Niveaux de tolérance :**
  * Tolérance des frais d’en-tête par unité : ±5 %

Étant donné que les frais d’en-tête par unité (3,00 USD) dépassent la plage de tolérance acceptable de 5 % mais ont été approuvés, le mappage d’exemple procède comme suit :

1. **Accepter les frais d’en-tête par unité approuvés :** le mappage d’exemple accepte les frais d’en-tête facturés par unité de 3,00 USD, car ils ont été approuvés bien qu’ils dépassent la limite de tolérance.
2. **Traiter les frais d’en-tête :** le mappage d’exemple traite la facture à partir des frais par unité approuvés et de la quantité :
   * **Montant total des frais d’en-tête = Quantité × Frais d’en-tête par unité approuvés**
   * **Montant total des frais d’en-tête = 2 000 unités × 3,00 USD = 6 000,00 USD**
3. **Finaliser la facture :** le mappage d’exemple traite la transaction avec les frais approuvés, pour un montant total de 6 000,00 USD.

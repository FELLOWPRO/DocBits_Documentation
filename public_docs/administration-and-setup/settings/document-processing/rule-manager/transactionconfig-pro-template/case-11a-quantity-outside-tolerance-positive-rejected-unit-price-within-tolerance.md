# Cas 11a: Quantité hors tolérances (Dépassement positif rejeté), Prix unitaire dans les tolérances

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité sur la facture dépasse la fourchette acceptable (positive) et est rejetée, mais le prix unitaire est dans la tolérance.

## Action :

Le mappage d'exemple ajuste la quantité au niveau approuvé, en conservant le prix unitaire, et traite la transaction. Toute quantité excédentaire est rejetée et non facturée.

## Exemple :

* **Bon de commande :**
  * Quantité : 100 unités
  * Prix unitaire : 8,00 USD par unité
  * Montant total : 800,00 USD
* **Facture reçue :**
  * Quantité : 110 unités — 10 % au-dessus de la valeur du bon de commande, hors de la limite de tolérance fixée à ±5 %. L’écart est refusé.
  * Prix unitaire : 8,00 USD par unité (dans la tolérance)
  * Montant total : 880,00 USD
* **Seuils de tolérance :**
  * Tolérance sur la quantité : ±5 %
  * Tolérance sur le prix unitaire : ±2 %

Étant donné que la quantité (110 unités) dépasse la limite de tolérance acceptable (écart positif de 10 %) et n'est pas approuvée, mais que le prix unitaire (8,00 USD) est dans la tolérance, le mappage d'exemple procède ainsi :

1. **Rejeter la quantité excédentaire :** Le mappage d'exemple rejette la quantité qui dépasse le niveau de tolérance approuvé.
2. **Ajuster la quantité :** Le mappage d'exemple ajuste la quantité pour qu'elle corresponde au niveau approuvé spécifié dans le bon de commande.
   * Quantité approuvée = 100 unités (selon le bon de commande)
3. **Maintenir le prix unitaire :** Le prix unitaire de 8,00 USD par unité est dans les limites de tolérance et reste inchangé.
4. **Recalculer le montant total :** Le mappage d'exemple calcule le montant total en utilisant la quantité approuvée et le prix unitaire accepté :
   * **Montant total = Quantité approuvée × Prix unitaire**
   * **Montant total = 100 unités × 8,00 USD par unité = 800,00 USD**
5. **Traitement de la facture :** Le mappage d'exemple traite la facture avec le montant total ajusté de 800,00 USD, reflétant uniquement la quantité et le prix unitaire approuvés. La quantité excédentaire de 10 unités est rejetée et non facturée.

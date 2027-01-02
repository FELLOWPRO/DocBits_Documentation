# Cas 10a: Quantité hors tolérances (Dépassement négatif rejeté), Prix unitaire dans les tolérances

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité est inférieure à la fourchette acceptable (tolérance négative) et n'est pas approuvée, bien que le prix unitaire soit dans la tolérance.

## Action :

Le mappage d'exemple ajuste la quantité pour qu'elle corresponde au niveau approuvé, gardant ainsi le prix unitaire cohérent. La transaction est traitée en conséquence.

## Exemple :

* **Bon de commande :**
  * Quantité : 150 unités
  * Prix unitaire : 20,00 USD par unité
  * Montant total : 3 000,00 USD
* **Facture reçue :**
  * Quantité : 140 unités — 6,67 % en dessous de la valeur du bon de commande, hors de la limite de tolérance fixée à ±5 %. L’écart est refusé.
  * Prix unitaire : 20,00 USD par unité (dans la tolérance)
  * Montant total : 2 800,00 USD
* **Seuils de tolérance :**
  * Tolérance sur la quantité : ±5 %
  * Tolérance sur le prix unitaire : ±2 %

Étant donné que la quantité (140 unités) est inférieure à la limite de tolérance acceptable (écart négatif de -6.67 %) et n'est pas approuvée, mais que le prix unitaire (20,00 USD) est dans la tolérance, le mappage d'exemple procède ainsi :

1. **Rejeter la quantité inférieure :** Le mappage d'exemple n'accepte pas la quantité inférieure car elle se situe en dehors de la plage de tolérance approuvée.
2. **Ajuster la quantité :** Le mappage d'exemple ajuste la quantité pour qu'elle corresponde au niveau approuvé spécifié dans le bon de commande.
   * Quantité approuvée = 150 unités (selon le bon de commande)
3. **Maintenir le prix unitaire :** Le prix unitaire de 20,00 USD par unité est dans les limites de tolérance et reste inchangé.
4. **Recalculer le montant total :** Le mappage d'exemple calcule le montant total en utilisant la quantité approuvée et le prix unitaire accepté :
   * **Montant total = Quantité approuvée × Prix unitaire**
   * **Montant total = 150 unités × 20,00 USD par unité = 3 000,00 USD**
5. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total ajusté de 3 000,00 USD, correspondant à la quantité et au prix unitaire approuvés. Le fournisseur est censé facturer la totalité de la quantité approuvée.

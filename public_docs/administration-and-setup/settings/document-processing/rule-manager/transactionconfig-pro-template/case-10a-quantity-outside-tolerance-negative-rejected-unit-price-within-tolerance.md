# Cas 10a: Quantité hors tolérances (Dépassement négatif rejeté), Prix unitaire dans les tolérances

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité est inférieure à la fourchette acceptable (tolérance négative) et n'est pas approuvée, bien que le prix unitaire soit dans la tolérance.

## Action :

Le mappage d'exemple ajuste la quantité pour qu'elle corresponde au niveau approuvé, gardant ainsi le prix unitaire cohérent. La transaction est traitée en conséquence.

## Exemple :

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $20.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $20.00 per unit (within tolerance)
  * Total Amount: $2,800.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Étant donné que la quantité (140 unités) est inférieure à la limite de tolérance acceptable (écart négatif de -6.67 %) et n'est pas approuvée, mais que le prix unitaire ($20.00) est dans la tolérance, le mappage d'exemple procède ainsi :

1. **Rejeter la quantité inférieure :** Le mappage d'exemple n'accepte pas la quantité inférieure car elle se situe en dehors de la plage de tolérance approuvée.
2. **Ajuster la quantité :** Le mappage d'exemple ajuste la quantité pour qu'elle corresponde au niveau approuvé spécifié dans le bon de commande.
   * Approved Quantity = 150 units (from PO)
3. **Maintenir le prix unitaire :** Le prix unitaire de $20.00 par unité est dans les limites de tolérance et reste inchangé.
4. **Recalculer le montant total :** Le mappage d'exemple calcule le montant total en utilisant la quantité approuvée et le prix unitaire accepté :
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 150 units × $20.00 per unit = $3,000.00**
5. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total ajusté de $3,000.00, correspondant à la quantité et au prix unitaire approuvés. Le fournisseur est censé facturer la totalité de la quantité approuvée.

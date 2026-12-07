# Cas 11b: Quantité excédentaire rejetée et prix unitaire hors tolérance rejeté

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité dépasse la plage acceptable (positive) et est rejetée, et le prix unitaire est également hors tolérance et rejeté.

## Action :

Le mappage d'exemple ajuste la quantité et le prix unitaire pour qu'ils correspondent aux niveaux approuvés du bon de commande, rejetant tout excédent, et traite la transaction.

## Exemple :

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $50.00 per unit
  * Total Amount: $10,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $55.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $12,100.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Étant donné que la quantité (220 unités) et le prix unitaire ($55.00) dépassent les limites de tolérance acceptables et qu'aucun des deux n'a été approuvé, le mappage d'exemple procède ainsi :

1. **Rejeter la quantité excédentaire :** Le mappage d'exemple n'accepte pas la quantité facturée de 220 unités et l'ajuste pour qu'elle corresponde au bon de commande d'origine.
   * Adjusted Quantity = 200 units (from PO)
2. **Rejeter le prix unitaire facturé :** Le mappage d'exemple n'accepte pas le prix unitaire facturé de $55.00 et l'ajuste pour qu'il corresponde au bon de commande d'origine.
   * Adjusted Unit Price = $50.00 per unit (from PO)
3. **Recalculer le montant total :** Le mappage d'exemple calcule le montant total en utilisant la quantité ajustée et le prix unitaire :
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 200 units × $50.00 per unit = $10,000.00**
4. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total corrigé de $10,000.00, en rejetant la quantité excédentaire et le prix unitaire supérieur.

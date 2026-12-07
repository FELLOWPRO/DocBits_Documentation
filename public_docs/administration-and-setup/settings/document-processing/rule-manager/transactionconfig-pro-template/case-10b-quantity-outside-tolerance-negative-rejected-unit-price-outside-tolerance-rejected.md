# Cas 10b: Quantité insuffisante rejetée et prix unitaire hors tolérance rejeté

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité et le prix unitaire sont hors tolérance et aucun n’a été approuvé.

## Action :

Le mappage d'exemple rejette les données de la facture, ajuste les valeurs pour qu'elles correspondent au bon de commande et génère les notes de débit ou de crédit nécessaires.

## Exemple :

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Étant donné que la quantité (140 unités) et le prix unitaire ($33.00) se situent en dehors des limites de tolérance acceptables et qu'aucun des deux n'a été approuvé, le mappage d'exemple procède ainsi :

1. **Rejeter les données de la facture :** Le mappage d'exemple n'accepte pas la quantité facturée ou le prix unitaire en raison de leur écart par rapport aux limites de tolérance.
2. **Ajuster la quantité :** Le mappage d'exemple ajuste la quantité pour qu'elle corresponde à la quantité du bon de commande d'origine.
   * Adjusted Quantity = 150 units (from PO)
3. **Ajuster le prix unitaire :** Le mappage d'exemple ajuste le prix unitaire pour qu'il corresponde au prix unitaire du bon de commande d'origine.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Recalculer le montant total :** Le mappage d'exemple recalcule le montant total en utilisant la quantité ajustée et le prix unitaire :
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Mapper l'écart :** Le total de la facture originale étant supérieur au total corrigé, le montant surfacturé peut être mappé vers une note de débit ou de crédit si le mappage d'export le prévoit.
   * **Overcharged Amount = Original Invoice Total - Corrected Total Amount**
   * **Overcharged Amount = $4,620.00 - $4,500.00 = $120.00**
6. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total corrigé de $4,500.00 et, lorsque c'est mappé, traite la surfacturation de $120.00 comme une note de débit ou de crédit.

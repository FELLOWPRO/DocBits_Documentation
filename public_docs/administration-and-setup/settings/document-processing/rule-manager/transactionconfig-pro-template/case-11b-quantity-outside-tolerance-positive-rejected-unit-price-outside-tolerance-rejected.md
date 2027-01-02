# Cas 11b: Quantité excédentaire rejetée et prix unitaire hors tolérance rejeté

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité dépasse la plage acceptable (positive) et est rejetée, et le prix unitaire est également hors tolérance et rejeté.

## Action :

Le mappage d'exemple ajuste la quantité et le prix unitaire pour qu'ils correspondent aux niveaux approuvés du bon de commande, rejetant tout excédent, et traite la transaction.

## Exemple :

* **Bon de commande :**
  * Quantité : 200 unités
  * Prix unitaire : 50,00 USD par unité
  * Montant total : 10 000,00 USD
* **Facture reçue :**
  * Quantité : 220 unités — 10 % au-dessus de la valeur du bon de commande, hors de la limite de tolérance fixée à ±5 %. L’écart est refusé.
  * Prix unitaire : 55,00 USD par unité — 10 % au-dessus de la valeur du bon de commande, hors de la limite de tolérance fixée à ±2 %. L’écart est refusé.
  * Montant total : 12 100,00 USD
* **Seuils de tolérance :**
  * Tolérance sur la quantité : ±5 %
  * Tolérance sur le prix unitaire : ±2 %

Étant donné que la quantité (220 unités) et le prix unitaire (55,00 USD) dépassent les limites de tolérance acceptables et qu'aucun des deux n'a été approuvé, le mappage d'exemple procède ainsi :

1. **Rejeter la quantité excédentaire :** Le mappage d'exemple n'accepte pas la quantité facturée de 220 unités et l'ajuste pour qu'elle corresponde au bon de commande d'origine.
   * Quantité ajustée = 200 unités (selon le bon de commande)
2. **Rejeter le prix unitaire facturé :** Le mappage d'exemple n'accepte pas le prix unitaire facturé de 55,00 USD et l'ajuste pour qu'il corresponde au bon de commande d'origine.
   * Prix unitaire ajusté = 50,00 USD par unité (selon le bon de commande)
3. **Recalculer le montant total :** Le mappage d'exemple calcule le montant total en utilisant la quantité ajustée et le prix unitaire :
   * **Montant total corrigé = Quantité ajustée × Prix unitaire ajusté**
   * **Montant total corrigé = 200 unités × 50,00 USD par unité = 10 000,00 USD**
4. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total corrigé de 10 000,00 USD, en rejetant la quantité excédentaire et le prix unitaire supérieur.

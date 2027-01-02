# Cas 7 : Quantité dans la tolérance, prix unitaire hors tolérance (dépassement positif rejeté)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

La quantité est dans la tolérance, mais le prix unitaire dépasse la plage acceptable (tolérance positive) et n’est pas approuvé.

## Action :

Le mappage d’exemple rejette le prix unitaire facturé, l’ajuste pour qu’il corresponde au bon de commande et, si le mappage d’export le prévoit, affecte le montant surfacturé à une note de débit ou de crédit.

## Exemple :

* **Bon de commande (BC) :**
  * Quantité : 200 unités
  * Prix unitaire : 15,00 USD par unité
  * Montant total : 3 000,00 USD
* **Facture reçue :**
  * Quantité : 198 unités — soit 1 % en dessous de la valeur du BC, dans la tolérance configurée de ±2 %.
  * Prix unitaire : 17,00 USD par unité — soit 13,33 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±1 % ; rejeté.
  * Montant total : 3 366,00 USD
* **Niveaux de tolérance :**
  * Tolérance de quantité : ±2 %
  * Tolérance de prix unitaire : ±1 %

Étant donné que la quantité (198 unités) est dans la plage de tolérance acceptable, mais que le prix unitaire (17,00 USD) dépasse la tolérance acceptable et n’est pas approuvé, le mappage d’exemple procède comme suit :

1. **Rejeter le prix unitaire facturé :** le mappage d’exemple n’accepte pas le prix unitaire facturé de 17,00 USD.
2. **Ajuster le prix unitaire :** le mappage d’exemple ajuste le prix unitaire pour qu’il corresponde au prix unitaire du bon de commande d’origine.
   * Prix unitaire ajusté = 15,00 USD (du BC)
3. **Calculer le montant total corrigé :** à partir du prix unitaire ajusté, le mappage d’exemple recalcule le montant total.
   * **Montant total corrigé = Quantité × Prix unitaire ajusté**
   * **Montant total corrigé = 198 unités × 15,00 USD par unité = 2 970,00 USD**
4. **Affecter l’écart :** si le mappage d’export le prévoit, le montant surfacturé peut être affecté à une note de débit ou de crédit.
   * **Montant surfacturé = Total de la facture d’origine - Montant total corrigé**
   * **Montant surfacturé = 3 366,00 USD - 2 970,00 USD = 396,00 USD**
5. **Traiter la facture :** le mappage d’exemple traite la facture avec le montant total corrigé de 2 970,00 USD et, si l’affectation est configurée, traite le surplus de 396,00 USD comme une note de débit ou de crédit.

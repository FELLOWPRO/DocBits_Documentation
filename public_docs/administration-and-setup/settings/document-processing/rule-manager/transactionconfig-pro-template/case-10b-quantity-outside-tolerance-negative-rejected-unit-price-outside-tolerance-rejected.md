# Cas 10b: Quantité insuffisante rejetée et prix unitaire hors tolérance rejeté

{% hint style="info" %}
Ceci est un exemple illustratif d'un mappage configuré, et non un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d'export et des décisions d'approbation. Voir la [vue d'ensemble](README.md).
{% endhint %}

## Scénario :

La quantité et le prix unitaire sont hors tolérance et aucun n’a été approuvé.

## Action :

Le mappage d'exemple rejette les données de la facture, ajuste les valeurs pour qu'elles correspondent au bon de commande et génère les notes de débit ou de crédit nécessaires.

## Exemple :

* **Bon de commande :**
  * Quantité : 150 unités
  * Prix unitaire : 30,00 USD par unité
  * Montant total : 4 500,00 USD
* **Facture reçue :**
  * Quantité : 140 unités — 6,67 % en dessous de la valeur du bon de commande, hors de la limite de tolérance fixée à ±5 %. L’écart est refusé.
  * Prix unitaire : 33,00 USD par unité — 10 % au-dessus de la valeur du bon de commande, hors de la limite de tolérance fixée à ±2 %. L’écart est refusé.
  * Montant total : 4 620,00 USD
* **Seuils de tolérance :**
  * Tolérance sur la quantité : ±5 %
  * Tolérance sur le prix unitaire : ±2 %

Étant donné que la quantité (140 unités) et le prix unitaire (33,00 USD) se situent en dehors des limites de tolérance acceptables et qu'aucun des deux n'a été approuvé, le mappage d'exemple procède ainsi :

1. **Rejeter les données de la facture :** Le mappage d'exemple n'accepte pas la quantité facturée ou le prix unitaire en raison de leur écart par rapport aux limites de tolérance.
2. **Ajuster la quantité :** Le mappage d'exemple ajuste la quantité pour qu'elle corresponde à la quantité du bon de commande d'origine.
   * Quantité ajustée = 150 unités (selon le bon de commande)
3. **Ajuster le prix unitaire :** Le mappage d'exemple ajuste le prix unitaire pour qu'il corresponde au prix unitaire du bon de commande d'origine.
   * Prix unitaire ajusté = 30,00 USD par unité (selon le bon de commande)
4. **Recalculer le montant total :** Le mappage d'exemple recalcule le montant total en utilisant la quantité ajustée et le prix unitaire :
   * **Montant total corrigé = Quantité ajustée × Prix unitaire ajusté**
   * **Montant total corrigé = 150 unités × 30,00 USD par unité = 4 500,00 USD**
5. **Mapper l'écart :** Le total de la facture originale étant supérieur au total corrigé, le montant surfacturé peut être mappé vers une note de débit ou de crédit si le mappage d'export le prévoit.
   * **Montant facturé en trop = Total de la facture initiale - Montant total corrigé**
   * **Montant facturé en trop = 4 620,00 USD - 4 500,00 USD = 120,00 USD**
6. **Traiter la facture :** Le mappage d'exemple traite la facture pour un montant total corrigé de 4 500,00 USD et, lorsque c'est mappé, traite la surfacturation de 120,00 USD comme une note de débit ou de crédit.

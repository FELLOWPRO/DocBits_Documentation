# Cas 8b, 9b : Quantité hors tolérance (approuvée), prix unitaire hors tolérance (approuvé)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

La quantité et le prix unitaire sont tous deux hors de la plage de tolérance, mais ont été approuvés.

## Action :

Le mappage d’exemple traite la transaction avec les valeurs de la facture pour la quantité et le prix unitaire, en appliquant les ajustements ou frais de ligne nécessaires.

## Exemple :

* **Bon de commande (BC) :**
  * Quantité : 200 unités
  * Prix unitaire : 25,00 USD par unité
  * Montant total : 5 000,00 USD
* **Facture reçue :**
  * Quantité : 220 unités — soit 10 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±5 % ; approuvée.
  * Prix unitaire : 27,00 USD par unité — soit 8 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±2 % ; approuvé.
  * Montant total : 5 940,00 USD
* **Niveaux de tolérance :**
  * Tolérance de quantité : ±5 %
  * Tolérance de prix unitaire : ±2 %

Étant donné que la quantité (220 unités) et le prix unitaire (27,00 USD) dépassent les limites de tolérance acceptables mais ont été approuvés, le mappage d’exemple procède comme suit :

1. **Accepter la quantité approuvée :** le mappage d’exemple accepte la quantité facturée de 220 unités, car elle a été approuvée bien qu’elle soit hors de la plage de tolérance.
2. **Accepter le prix unitaire approuvé :** le mappage d’exemple accepte le prix unitaire facturé de 27,00 USD par unité, car il a été approuvé bien qu’il soit hors de la plage de tolérance.
3. **Calculer le montant total :** le mappage d’exemple calcule le montant total à partir des valeurs approuvées de la facture :
   * **Montant total = Quantité × Prix unitaire**
   * **Montant total = 220 unités × 27,00 USD par unité = 5 940,00 USD**
4. **Appliquer les ajustements ou frais de ligne nécessaires :** le cas échéant, le mappage d’exemple peut appliquer des frais de ligne ou ajustements supplémentaires conformément aux politiques de l’organisation pour le traitement des écarts approuvés.
5. **Traiter la facture :** le mappage d’exemple traite la facture avec les valeurs approuvées de la quantité et du prix unitaire et finalise la transaction au montant total de 5 940,00 USD.

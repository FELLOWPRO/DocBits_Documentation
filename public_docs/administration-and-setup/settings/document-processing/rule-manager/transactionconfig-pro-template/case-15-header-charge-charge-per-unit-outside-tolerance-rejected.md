# Cas 15 : Frais d’en-tête - Frais par unité hors tolérance (rejeté)

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Les frais d’en-tête par unité sont hors tolérance et n’ont pas été approuvés.

## Action :

Le mappage d’exemple ajuste les frais d’en-tête pour qu’ils correspondent au bon de commande, traite la transaction en conséquence et, si le mappage d’export le prévoit, affecte l’écart à une note de débit ou de crédit.

## Exemple :

* **Bon de commande (BC) :**
  * Frais d’en-tête par unité : $4.00
  * Quantité : 1,500 unités
  * Montant total des frais d’en-tête : $6,000.00
* **Facture reçue :**
  * Frais d’en-tête par unité : $5.00 — soit 25 % au-dessus de la valeur du BC, hors de la tolérance configurée de ±5 % ; rejeté.
  * Quantité : 1,500 unités
  * Montant total des frais d’en-tête : $7,500.00
* **Niveaux de tolérance :**
  * Tolérance des frais d’en-tête par unité : ±5 %

Étant donné que les frais d’en-tête par unité ($5.00) dépassent la plage de tolérance acceptable de 5 % et n’ont pas été approuvés, le mappage d’exemple procède comme suit :

1. **Rejeter les frais d’en-tête facturés par unité :** le mappage d’exemple n’accepte pas les frais d’en-tête facturés par unité de $5.00, car l’écart dépasse la limite de tolérance.
2. **Ajuster les frais d’en-tête par unité :** le mappage d’exemple ajuste les frais par unité pour qu’ils correspondent au bon de commande d’origine ou aux frais par unité approuvés :
   * Frais d’en-tête par unité ajustés = $4.00 (du BC)
3. **Recalculer le montant total des frais d’en-tête :** le mappage d’exemple recalcule le montant total à partir des frais par unité ajustés :
   * **Montant total corrigé des frais d’en-tête = Quantité × Frais d’en-tête par unité ajustés**
   * **Montant total corrigé des frais d’en-tête = 1,500 unités × $4.00 = $6,000.00**
4. **Affecter l’écart :** le total de la facture d’origine étant supérieur au total corrigé, le montant surfacturé peut être affecté à une note de débit ou de crédit si le mappage d’export le prévoit :
   * **Montant surfacturé = Total de la facture d’origine - Montant total corrigé des frais d’en-tête**
   * **Montant surfacturé = $7,500.00 - $6,000.00 = $1,500.00**
5. **Traiter la facture :** le mappage d’exemple traite la facture avec le montant total corrigé de $6,000.00 et, si l’affectation est configurée, traite le surplus de $1,500.00 comme une note de débit ou de crédit.

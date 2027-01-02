# Lignes de taxe

{% hint style="info" %}
Il s’agit d’un exemple illustratif d’un mappage configuré, et non d’un comportement par défaut. Les résultats réels dépendent de vos règles actives, du mappage d’export et des décisions d’approbation. Voir la [vue d’ensemble](README.md).
{% endhint %}

## Scénario :

Gère les écarts de montants de taxe entre la facture et le bon de commande.

## Action :

Le mappage d’exemple ajuste les lignes de taxe en fonction des taux et montants de taxe approuvés. Vérifiez le résultat au regard de vos exigences fiscales applicables.

## Exemple :

* **Bon de commande (BC) :**
  * Montant du sous-total : 10 000,00 USD
  * Taux de taxe : 8 %
  * Montant de taxe attendu : 800,00 USD
  * Montant total avec taxe : 10 800,00 USD
* **Facture reçue :**
  * Montant du sous-total : 10 000,00 USD
  * Taux de taxe : 10 % (écart)
  * Montant de taxe facturé : 1 000,00 USD
  * Montant total avec taxe : 11 000,00 USD

Étant donné que le taux de taxe de la facture (10 %) diffère du taux de taxe attendu (8 %) et n’est pas approuvé, le mappage d’exemple procède comme suit :

1. **Rejeter le taux de taxe facturé :** le mappage d’exemple n’accepte pas le taux de taxe de 10 %, car il ne correspond pas au taux approuvé dans le bon de commande.
2. **Ajuster le taux de taxe :** le mappage d’exemple ajuste le taux de taxe pour qu’il corresponde au taux approuvé du bon de commande.
   * Taux de taxe ajusté = 8 % (du BC)
3. **Recalculer le montant de la taxe :** le mappage d’exemple recalcule le montant de la taxe à partir du taux de taxe ajusté :
   * **Montant de taxe corrigé = Montant du sous-total × Taux de taxe ajusté**
   * **Montant de taxe corrigé = 10 000,00 USD × 8 % = 800,00 USD**
4. **Recalculer le montant total :** le mappage d’exemple recalcule le montant total taxe comprise :
   * **Montant total corrigé avec taxe = Montant du sous-total + Montant de taxe corrigé**
   * **Montant total corrigé avec taxe = 10 000,00 USD + 800,00 USD = 10 800,00 USD**
5. **Affecter l’écart :** si le mappage d’export le prévoit, la taxe surfacturée peut être affectée à une note de crédit ou de débit :
   * **Taxe surfacturée = Montant de taxe de la facture d’origine - Montant de taxe corrigé**
   * **Taxe surfacturée = 1 000,00 USD - 800,00 USD = 200,00 USD**
6. **Traiter la facture :** le mappage d’exemple traite la facture avec le montant de taxe corrigé de 800,00 USD et le montant total de 10 800,00 USD et, si l’affectation est configurée, traite l’écart de taxe de 200,00 USD comme une note de crédit ou de débit.

# Calculer le prix unitaire de la commande

## **Présentation**

Normalement, DocBits compare le prix de la facture avec le prix unitaire fourni avec le bon de commande. Avec ce paramètre, DocBits calcule à la place le prix unitaire de chaque ligne de bon de commande à partir du montant net et de la quantité de la ligne. Cela est utile lorsque le prix unitaire dans le bon de commande (dans Infor ERP / SAP) diffère du prix figurant sur la facture, par exemple parce qu'une remise est appliquée au prix unitaire dans le bon de commande alors que la facture n'applique la remise qu'au montant net.

## **Étapes d’activation**

1.  Accédez à **Settings → Document Processing → Document Types**.

2.  Sélectionnez le type de document souhaité et cliquez sur **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-fr.png" alt="Accès aux réglages supplémentaires du type de document Facture."><figcaption><p>Accès aux réglages supplémentaires du type de document Facture.</p></figcaption></figure>
3.  Dans la section **Purchase Order**, activez l’option **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-fr.png" alt="Section Purchase Order des More Settings avec l'option Calculate PO Unit Price"><figcaption><p>L'option <strong>Calculate PO Unit Price</strong> dans la section Purchase Order.</p></figcaption></figure>

## Comment le prix est calculé

Une fois le paramètre activé, le prix unitaire d’une ligne de bon de commande est calculé comme suit :

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

où le **montant de la ligne** est choisi ainsi :

| La ligne de bon de commande contient                                                          | Montant de la ligne utilisé             |
| -------------------------------------------------------------------------------------------- | -------------------------------------- |
| un **montant net** supérieur à 0 et ne dépassant pas le total de la ligne | le montant net                         |
| aucun montant net, ou un montant net supérieur au total de la ligne                           | le **total** de la ligne                |
| aucun montant positif, ou aucune quantité positive                                            | rien n’est calculé, le prix du BC reste |

Pourquoi le montant net est prioritaire : l'ERP envoie le montant net de la ligne et inclut **les taxes et charges en supplément** dans le total de la ligne. Diviser un total taxé par la quantité donne un prix unitaire brut, et toute facture dont le prix est net apparaîtrait alors comme un _prix unitaire sous-évalué_ bien que correct. L'exemple chiffré ci-dessous montre la différence.

Un montant net **supérieur** au total de la ligne ne peut pas être un montant net : dans ce cas, le total est utilisé.

**Unit Price Per** est la quantité à laquelle le prix se rapporte, par exemple 100 lorsqu'un prix est indiqué pour 100 pièces. Une valeur de 0 ou une valeur vide compte comme 1.

{% hint style="info" %}
Le prix calculé est enregistré avec les données du bon de commande sur le document, et il est **recalculé à chaque fois que le document est apparié** (Auto PO Match, appariement manuel, appariement à l’enregistrement). Un document apparié avant la modification du paramètre adopte donc le nouveau prix lors de son prochain appariement — aucun rechargement du bon de commande n’est nécessaire.
{% endhint %}

## Exemple concret

Une ligne de bon de commande avec une quantité de 9, un montant net de 879,84 et un total de ligne de 954,63 (taxe de 8,5 % incluse), avec Unit Price Per = 1 :

| Base du montant | Calcul | Prix unitaire |
| --- | --- | --- |
| Montant net de la ligne | 879,84 ÷ 9 × 1 | 97,76 |
| Total incluant 8,5 % de taxe | 954,63 ÷ 9 × 1 | 106,07 |

La comparaison avec une facture à prix net exige dans cet exemple le prix unitaire net de 97,76.

## Paramètres associés

* [Règles d’appariement des bons de commande](purchase-order-matching-rules.md) — les règles comparent le prix unitaire **effectif**, qui est ce prix calculé lorsque le paramètre est activé.
* [Paramètres de tolérance des bons de commande](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — la marge dont le prix de la facture peut s’écarter du prix calculé.

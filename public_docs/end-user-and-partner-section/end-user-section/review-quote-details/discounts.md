# Remises

## **Aperçu**

Si votre tableau extrait contient la colonne **Discount** ou **Discount Percentage**, **DocBits** appliquera automatiquement la remise correspondante au Unit Price lors du traitement dans l’écran [**Purchase Order Matching screen**](../purchase-order-matching/README.md).

## Exceptions

Les remises ne seront pas appliquées automatiquement lorsque la fonctionnalité de correspondances multiples est utilisée. Plus d’informations sur la fonctionnalité de correspondances multiples peuvent être trouvées dans [Purchase Order Matching](../purchase-order-matching/README.md#plusieurs-lignes-pour-un-meme-rapprochement).

## Calcul de la remise

Le **Discount** est un montant pour toute la ligne. DocBits le divise par la quantité et soustrait le résultat du Unit Price :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Exemple : quantité 10, prix unitaire 100, remise 100. Le Unit Price remisé est 100 - 100 / 10 = 90.

## Calcul du pourcentage de remise

Lorsqu’un **Discount Percentage** est présent, le Unit Price remisé est calculé en utilisant la formule suivante :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Calcul de la remise par unité

Lorsqu’une **Discount per Unit** est présente, DocBits la soustrait directement du Unit Price :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Les exemples de cette page supposent une unité de prix de 1. La remise par unité se rapporte à la même unité de prix que le Unit Price.

## Arrondi

Tous les résultats de prix unitaire remisé sont arrondis à quatre décimales pour garantir la cohérence dans le traitement en aval.

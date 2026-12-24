# Remises

## **Aperçu**

Si votre tableau extrait contient la colonne **Remise** ou **Pourcentage de remise**, **DocBits** appliquera automatiquement la remise correspondante au Prix unitaire lors du traitement dans l'écran de [**correspondance de bon de commande**](.).

## Exceptions

Les remises ne seront pas appliquées automatiquement lorsque la fonctionnalité de correspondances multiples est utilisée. Plus d'informations sur la fonctionnalité de correspondances multiples peuvent être trouvées [ici](.#correspondances-multiples).

## Calcul de la remise

La **Remise** est un montant pour toute la ligne. DocBits la divise par la quantité et soustrait le résultat du prix unitaire :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Exemple : quantité 10, prix unitaire 100, remise 100. Le prix unitaire remisé est 100 - 100 / 10 = 90.

## Calcul du pourcentage de remise

Lorsqu'un **Pourcentage de remise** est présent, le prix unitaire remisé est calculé en utilisant la formule suivante :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Calcul de la remise par unité

Lorsqu'une **Remise par unité** est présente, DocBits la soustrait directement du prix unitaire :

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Les exemples de cette page supposent une unité de prix de 1. La remise par unité se rapporte à la même unité de prix que le prix unitaire.

## Arrondi

Tous les résultats de prix unitaire remisé sont arrondis à quatre décimales pour garantir la cohérence dans le traitement en aval.

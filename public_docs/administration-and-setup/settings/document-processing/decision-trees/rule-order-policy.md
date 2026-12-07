# Ordonnance sur les règles

Cette politique vérifie chaque règle et renvoie les résultats de **toutes** les règles correspondantes, sous forme de liste dans l'ordre où les règles apparaissent dans l'arbre de décision. Contrairement à la [politique Première](first-policy.md), elle ne s'arrête pas à la première correspondance.

Utilisez-la lorsqu'un document peut légitimement donner lieu à plusieurs résultats à la fois, par exemple lorsque vous voulez collecter tous les groupes applicables et laisser une étape suivante décider comment utiliser la liste.

**Exemple :**

| Règle | Condition            | Groupe renvoyé |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Étant donné que la valeur d'entrée est **Total Amount = 2500**, l'évaluation des règles serait :

* **Règle 1** : Total Amount <= 1000 (ne correspond pas)
* **Règle 2** : Total Amount <= 2000 (ne correspond pas)
* **Règle 3** : Total Amount <= 3000 (correspond)
* **Règle 4** : Total Amount <= 4000 (correspond)
* **Règle 5** : Total Amount <= 5000 (correspond)

Sous **Ordonnance sur les règles**, toutes les règles correspondantes sont renvoyées dans l'ordre où elles sont répertoriées :

* **Règle 3** : GROUP_3
* **Règle 4** : GROUP_4
* **Règle 5** : GROUP_5

**Résultat** : **GROUP_3**, **GROUP_4**, **GROUP_5**

Si aucune règle ne correspond, aucun résultat n'est renvoyé.

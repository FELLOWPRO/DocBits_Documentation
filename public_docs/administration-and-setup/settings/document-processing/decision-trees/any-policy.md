# N'importe quel

Plusieurs règles peuvent correspondre, mais uniquement si elles renvoient toutes le même résultat. Si les règles correspondantes renvoient des résultats différents, l'arbre de décision ne donne aucun résultat et signale que deux lignes correspondantes ou plus ont donné des sorties différentes. Utilisez cette politique lorsque des règles qui se recoupent ne posent pas de problème tant qu'elles concordent.

**Exemple :**

| Règle | Condition            | Groupe renvoyé |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Si le montant total est de **2500**, les règles évaluées seront :

* **Règle 1** : Total Amount <= 1000 (ne correspond pas)
* **Règle 2** : Total Amount <= 2000 (ne correspond pas)
* **Règle 3** : Total Amount <= 3000 (correspond)
* **Règle 4** : Total Amount <= 4000 (correspond)
* **Règle 5** : Total Amount <= 5000 (correspond)

Pour que la politique **N'importe quel** s'applique, toutes les règles correspondantes doivent renvoyer le même **Return Group**. Étant donné que les groupes ne correspondent pas entre les différentes règles, **N'importe quel** ne renvoie aucun résultat (l'arbre signale un échec).

**Exemple où la politique réussit :**

| Règle | Condition            | Groupe renvoyé |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Si le montant total est de **800**, les règles 1 et 2 correspondent. Toutes deux renvoient **GROUP_A** ; le résultat est donc **GROUP_A**. La règle 3 ne correspond pas, car seules comptent les règles dont les conditions sont vraies.

**Guides associés** · [Arbres de décision](README.md) · [P1 : suivre la table de décision jusqu’à l’affectation](../../../workflow/workflow-learning-path/decision-table-routing.md)

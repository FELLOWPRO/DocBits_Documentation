# Qualsiasi

Più regole possono corrispondere, ma solo se restituiscono tutte lo stesso risultato. Se le regole corrispondenti restituiscono risultati diversi, l'albero decisionale non dà alcun risultato e segnala che due o più righe corrispondenti hanno prodotto output diversi. Usa questo criterio quando regole sovrapposte vanno bene purché concordino.

**Esempio:**

| Regola | Condizione           | Gruppo restituito |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Se l'importo totale è **2500**, le regole valutate saranno:

* **Regola 1**: Total Amount <= 1000 (non corrisponde)
* **Regola 2**: Total Amount <= 2000 (non corrisponde)
* **Regola 3**: Total Amount <= 3000 (corrisponde)
* **Regola 4**: Total Amount <= 4000 (corrisponde)
* **Regola 5**: Total Amount <= 5000 (corrisponde)

Affinché **Qualsiasi** si applichi, tutte le regole corrispondenti devono restituire lo stesso **Return Group**. Poiché i gruppi non corrispondono tra le diverse regole, **Qualsiasi** non restituisce alcun risultato (l'albero segnala un errore).

**Esempio in cui il criterio ha successo:**

| Regola | Condizione | Gruppo restituito |
| ---- | -------------------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_A |
| 2 | Total Amount <= 2000 | GROUP_A |
| 3 | Total Amount <= 3000 | GROUP_B |

Se l'importo totale è **800**, corrispondono le regole 1 e 2. Entrambe restituiscono **GROUP_A**, quindi il risultato è **GROUP_A**. La regola 3 non corrisponde, perché contano solo le regole le cui condizioni sono vere.

**Guide correlate** · [Alberi decisionali](../decision-trees.md) · [P1: seguire la tabella decisionale fino all’assegnazione](../../../workflow/masterclass/decision-table-routing.md)

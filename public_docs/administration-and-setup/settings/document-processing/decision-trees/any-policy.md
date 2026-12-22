# Qualquer

Várias regras podem corresponder, mas só se todas devolverem o mesmo resultado. Se as regras que correspondem devolverem resultados diferentes, a árvore de decisão não dá nenhum resultado e indica que duas ou mais linhas correspondentes deram saídas diferentes. Use esta política quando as regras sobrepostas não são um problema, desde que concordem entre si.

**Exemplo:**

| Regra | Condição             | Grupo Devolvido |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Se o montante total for **2500**, as regras avaliadas serão:

* **Regra 1**: Total Amount <= 1000 (não corresponde)
* **Regra 2**: Total Amount <= 2000 (não corresponde)
* **Regra 3**: Total Amount <= 3000 (corresponde)
* **Regra 4**: Total Amount <= 4000 (corresponde)
* **Regra 5**: Total Amount <= 5000 (corresponde)

Para que a política **Qualquer** se aplique, todas as regras correspondentes têm de devolver o mesmo **Return Group**. Uma vez que os grupos não coincidem entre as diferentes regras, a política **Qualquer** não devolve nenhum resultado (a árvore indica uma falha).

**Exemplo em que a política tem sucesso:**

| Regra | Condição             | Grupo Devolvido |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_A     |
| 2    | Total Amount <= 2000 | GROUP_A     |
| 3    | Total Amount <= 3000 | GROUP_B     |

Se o montante total for **800**, as regras 1 e 2 correspondem. Ambas devolvem **GROUP_A**, por isso o resultado é **GROUP_A**. A regra 3 não corresponde, porque só contam as regras cujas condições são verdadeiras.

**Guias relacionados** · [Árvores de Decisão](README.md) · [P1: seguir a tabela de decisão até à atribuição](../../../workflow/workflow-learning-path/decision-table-routing.md)

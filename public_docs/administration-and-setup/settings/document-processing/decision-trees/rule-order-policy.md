# Ordem das Regras

Esta política verifica todas as regras e devolve os resultados de **todas** as regras que correspondem, como lista, pela ordem em que as regras aparecem na árvore de decisão. Ao contrário da [política Primeiro](first-policy.md), não pára na primeira correspondência.

Use-a quando um documento pode legitimamente qualificar-se para vários resultados em simultâneo, por exemplo quando quer reunir todos os grupos aplicáveis e deixar que um passo seguinte decida como usar a lista.

**Exemplo:**

| Regra | Condição             | Grupo Devolvido |
| ---- | -------------------- | ------------ |
| 1    | Total Amount <= 1000 | GROUP_1     |
| 2    | Total Amount <= 2000 | GROUP_2     |
| 3    | Total Amount <= 3000 | GROUP_3     |
| 4    | Total Amount <= 4000 | GROUP_4     |
| 5    | Total Amount <= 5000 | GROUP_5     |

Dado que o valor de entrada é **Total Amount = 2500**, a avaliação das regras seria:

* **Regra 1**: Total Amount <= 1000 (não corresponde)
* **Regra 2**: Total Amount <= 2000 (não corresponde)
* **Regra 3**: Total Amount <= 3000 (corresponde)
* **Regra 4**: Total Amount <= 4000 (corresponde)
* **Regra 5**: Total Amount <= 5000 (corresponde)

Sob a política **Ordem das Regras**, todas as regras que correspondem são devolvidas pela ordem em que estão listadas:

* **Regra 3**: GROUP_3
* **Regra 4**: GROUP_4
* **Regra 5**: GROUP_5

**Resultado**: **GROUP_3**, **GROUP_4**, **GROUP_5**

Se nenhuma regra corresponder, não é devolvido nenhum resultado.

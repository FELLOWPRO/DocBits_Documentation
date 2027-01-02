# Caso 10b: Quantidade abaixo da tolerância e preço unitário fora da tolerância — rejeitados

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade e o preço unitário estão fora da tolerância e nenhum dos desvios foi aprovado.

## Ação:

O mapeamento de exemplo rejeita os dados da fatura, ajusta os valores ao pedido de compra e, quando o mapeamento da exportação o prevê, mapeia a diferença para uma nota de débito ou de crédito.

## Exemplo:

* **Pedido de compra:**
  * Quantidade: 150 unidades
  * Preço unitário: 30,00 USD por unidade
  * Montante total: 4 500,00 USD
* **Fatura recebida:**
  * Quantidade: 140 unidades — 6,67 % abaixo do valor do pedido de compra, fora da tolerância definida de ±5 %. O desvio foi rejeitado.
  * Preço unitário: 33,00 USD por unidade — 10 % acima do valor do pedido de compra, fora da tolerância definida de ±2 %. O desvio foi rejeitado.
  * Montante total: 4 620,00 USD
* **Limites de tolerância:**
  * Tolerância de quantidade: ±5 %
  * Tolerância de preço unitário: ±2 %

Como a quantidade (140 unidades) e o preço unitário (33,00 USD) estão fora dos limites de tolerância e nenhum dos desvios foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar os dados da fatura:** o mapeamento de exemplo não aceita a quantidade nem o preço unitário faturados devido ao desvio dos limites de tolerância.
2. **Ajustar a quantidade:** o mapeamento de exemplo repõe a quantidade do pedido de compra original.
   * Quantidade ajustada = 150 unidades (conforme o pedido de compra)
3. **Ajustar o preço unitário:** o mapeamento de exemplo repõe o preço unitário do pedido de compra original.
   * Preço unitário ajustado = 30,00 USD por unidade (conforme o pedido de compra)
4. **Recalcular o valor total:** o mapeamento de exemplo recalcula o total com a quantidade e o preço unitário ajustados:
   * **Montante total corrigido = Quantidade ajustada × Preço unitário ajustado**
   * **Montante total corrigido = 150 unidades × 30,00 USD por unidade = 4 500,00 USD**
5. **Mapear a diferença:** como o total original da fatura é superior ao total corrigido, o valor cobrado em excesso pode ser mapeado para uma nota de débito ou de crédito, se o mapeamento da exportação o previr.
   * **Valor cobrado em excesso = Total original da fatura - Total corrigido**
   * **Valor cobrado em excesso = 4 620,00 USD - 4 500,00 USD = 120,00 USD**
6. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total corrigido de 4 500,00 USD e, quando mapeado, trata o excesso de 120,00 USD como nota de débito ou de crédito.

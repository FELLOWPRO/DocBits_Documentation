# Caso 11b: Quantidade acima da tolerância e preço unitário fora da tolerância — rejeitados

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade excede o limite superior e foi rejeitada; o preço unitário também está fora da tolerância e foi rejeitado.

## Ação:

O mapeamento de exemplo ajusta a quantidade e o preço unitário aos valores aprovados do pedido de compra, rejeita os excessos e processa a transação.

## Exemplo:

* **Pedido de compra:**
  * Quantidade: 200 unidades
  * Preço unitário: 50,00 USD por unidade
  * Montante total: 10 000,00 USD
* **Fatura recebida:**
  * Quantidade: 220 unidades — 10 % acima do valor do pedido de compra, fora da tolerância definida de ±5 %. O desvio foi rejeitado.
  * Preço unitário: 55,00 USD por unidade — 10 % acima do valor do pedido de compra, fora da tolerância definida de ±2 %. O desvio foi rejeitado.
  * Montante total: 12 100,00 USD
* **Limites de tolerância:**
  * Tolerância de quantidade: ±5 %
  * Tolerância de preço unitário: ±2 %

Como a quantidade (220 unidades) e o preço unitário (55,00 USD) excedem os limites de tolerância e nenhum dos desvios foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade excedente:** o mapeamento de exemplo não aceita as 220 unidades faturadas e ajusta a quantidade ao pedido de compra original.
   * Quantidade ajustada = 200 unidades (conforme o pedido de compra)
2. **Rejeitar o preço unitário da fatura:** o mapeamento de exemplo não aceita o preço faturado de 55,00 USD e ajusta-o ao pedido de compra original.
   * Preço unitário ajustado = 50,00 USD por unidade (conforme o pedido de compra)
3. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade e o preço unitário ajustados:
   * **Montante total corrigido = Quantidade ajustada × Preço unitário ajustado**
   * **Montante total corrigido = 200 unidades × 50,00 USD por unidade = 10 000,00 USD**
4. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total corrigido de 10 000,00 USD, rejeitando a quantidade excedente e o preço unitário superior.

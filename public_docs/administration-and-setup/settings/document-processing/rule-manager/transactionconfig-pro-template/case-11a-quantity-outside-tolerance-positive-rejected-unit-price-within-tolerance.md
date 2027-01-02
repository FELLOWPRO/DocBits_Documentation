# Caso 11a: Quantidade acima da tolerância rejeitada; preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade da fatura excede o limite superior e foi rejeitada, mas o preço unitário está dentro da tolerância.

## Ação:

O mapeamento de exemplo ajusta a quantidade ao valor aprovado, mantém o preço unitário e processa a transação. A quantidade excedente é rejeitada e não é faturada.

## Exemplo:

* **Pedido de compra:**
  * Quantidade: 100 unidades
  * Preço unitário: 8,00 USD por unidade
  * Montante total: 800,00 USD
* **Fatura recebida:**
  * Quantidade: 110 unidades — 10 % acima do valor do pedido de compra, fora da tolerância definida de ±5 %. O desvio foi rejeitado.
  * Preço unitário: 8,00 USD por unidade (dentro da tolerância)
  * Montante total: 880,00 USD
* **Limites de tolerância:**
  * Tolerância de quantidade: ±5 %
  * Tolerância de preço unitário: ±2 %

Como a quantidade (110 unidades) excede o limite superior de tolerância, com um desvio de 10 % não aprovado, mas o preço unitário (8,00 USD) está dentro da tolerância, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade excedente:** o mapeamento de exemplo rejeita a quantidade que excede a tolerância aprovada.
2. **Ajustar a quantidade:** o mapeamento de exemplo ajusta a quantidade ao valor aprovado no pedido de compra.
   * Quantidade aprovada = 100 unidades (conforme o pedido de compra)
3. **Manter o preço unitário:** o preço de 8,00 USD por unidade está dentro da tolerância e mantém-se.
4. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade aprovada e o preço unitário aceite:
   * **Montante total = Quantidade aprovada × Preço unitário**
   * **Montante total = 100 unidades × 8,00 USD por unidade = 800,00 USD**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total ajustado de 800,00 USD, refletindo apenas a quantidade e o preço aprovados. As 10 unidades excedentes são rejeitadas e não são faturadas.

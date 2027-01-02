# Caso 10a: Quantidade abaixo da tolerância rejeitada; preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade está abaixo do limite inferior e o desvio não foi aprovado, embora o preço unitário esteja dentro da tolerância.

## Ação:

O mapeamento de exemplo ajusta a quantidade ao valor aprovado, mantém o preço unitário e processa a transação.

## Exemplo:

* **Pedido de compra:**
  * Quantidade: 150 unidades
  * Preço unitário: 20,00 USD por unidade
  * Montante total: 3 000,00 USD
* **Fatura recebida:**
  * Quantidade: 140 unidades — 6,67 % abaixo do valor do pedido de compra, fora da tolerância definida de ±5 %. O desvio foi rejeitado.
  * Preço unitário: 20,00 USD por unidade (dentro da tolerância)
  * Montante total: 2 800,00 USD
* **Limites de tolerância:**
  * Tolerância de quantidade: ±5 %
  * Tolerância de preço unitário: ±2 %

Como a quantidade (140 unidades) está abaixo do limite inferior, com um desvio de -6,67 % não aprovado, mas o preço unitário (20,00 USD) está dentro da tolerância, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade inferior:** o mapeamento de exemplo não aceita a quantidade inferior por estar fora da tolerância aprovada.
2. **Ajustar a quantidade:** o mapeamento de exemplo ajusta a quantidade ao valor aprovado no pedido de compra.
   * Quantidade aprovada = 150 unidades (conforme o pedido de compra)
3. **Manter o preço unitário:** o preço de 20,00 USD por unidade está dentro da tolerância e mantém-se.
4. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade aprovada e o preço unitário aceite:
   * **Montante total = Quantidade aprovada × Preço unitário**
   * **Montante total = 150 unidades × 20,00 USD por unidade = 3 000,00 USD**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total ajustado de 3 000,00 USD, refletindo a quantidade e o preço unitário aprovados. Espera-se que o fornecedor fature a quantidade aprovada na totalidade.

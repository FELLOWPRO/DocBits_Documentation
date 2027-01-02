# Caso 6: Quantidade dentro da tolerância, Preço unitário abaixo da tolerância (Rejeitado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário

A quantidade está dentro da tolerância, mas o preço unitário da fatura está abaixo do intervalo permitido e o desvio de preço não foi aprovado.

## Ação ilustrativa

Um mapeamento configurado para utilizar o preço do pedido de compra após a rejeição manteria a quantidade e substituiria o preço unitário da fatura pelo preço unitário do pedido de compra. Se a diferença resultante origina um ajuste, uma nota de débito, uma nota de crédito ou nenhum documento separado depende do mapeamento ativo e das decisões de aprovação. Os encargos de cabeçalho adicionais só se aplicam se estiverem explicitamente configurados.

## Exemplo

* **Pedido de compra (PO):**
  * Quantidade: 100 unidades
  * Preço unitário: 10,00 USD por unidade
  * Total: 1 000,00 USD
* **Fatura recebida:**
  * Quantidade: 100 unidades — desvio real da quantidade de 0 %, dentro da tolerância configurada de ±2 %.
  * Preço unitário: 9,00 USD — desvio real do preço de -10 %, fora da tolerância configurada de ±1 %; rejeitado.
  * Total: 900,00 USD
* **Níveis de tolerância configurados:**
  * Quantidade: ±2 %
  * Preço unitário: ±1 %

Neste mapeamento ilustrativo:

1. Rejeita-se o preço unitário da fatura de 9,00 USD, porque o desvio de preço está fora da tolerância e não foi aprovado.
2. Utiliza-se o preço unitário do pedido de compra de 10,00 USD.
3. Recalcula-se o total do exemplo: **100 unidades × 10,00 USD = 1 000,00 USD**.
4. Calcula-se o desvio com sinal como total da fatura menos o total recalculado: **900,00 USD - 1 000,00 USD = -100,00 USD**.
5. Aplica-se o mapeamento de exportação configurado e o resultado da aprovação. O valor de -100,00 USD é um desvio com sinal, não uma instrução incondicional para emitir uma nota de crédito. O mapeamento determina o montante, o sinal e o tipo de documento de qualquer ajuste.

Não interprete este exemplo como uma nota de crédito que reverte automaticamente um valor cobrado a menos. Confirme o tratamento contabilístico pretendido no mapeamento de exportação ativo antes de utilizar a regra.

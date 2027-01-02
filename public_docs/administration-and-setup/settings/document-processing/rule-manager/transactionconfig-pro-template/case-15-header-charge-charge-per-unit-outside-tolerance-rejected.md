# Caso 15: Encargo de cabeçalho - Encargo por unidade fora da tolerância (Rejeitado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

O encargo de cabeçalho por unidade está fora da tolerância e não foi aprovado.

## Ação:

O mapeamento de exemplo ajusta o encargo de cabeçalho ao do pedido de compra, processa a transação em conformidade e, se o mapeamento de exportação o previr, mapeia a diferença para uma nota de débito ou de crédito.

## Exemplo:

* **Pedido de compra (PO):**
  * Encargo de cabeçalho por unidade: 4,00 USD
  * Quantidade: 1 500 unidades
  * Valor total do encargo de cabeçalho: 6 000,00 USD
* **Fatura recebida:**
  * Encargo de cabeçalho por unidade: 5,00 USD — 25 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; rejeitado.
  * Quantidade: 1 500 unidades
  * Valor total do encargo de cabeçalho: 7 500,00 USD
* **Níveis de tolerância:**
  * Tolerância do encargo de cabeçalho por unidade: ±5 %

Como o encargo de cabeçalho por unidade (5,00 USD) excede a tolerância aceite de 5 % e não foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar o encargo de cabeçalho faturado por unidade:** o mapeamento de exemplo não aceita o encargo de cabeçalho faturado de 5,00 USD por unidade, porque o desvio excede o limite de tolerância.
2. **Ajustar o encargo de cabeçalho por unidade:** o mapeamento de exemplo ajusta o encargo por unidade ao do pedido de compra original ou ao encargo por unidade aprovado:
   * Encargo de cabeçalho por unidade ajustado = 4,00 USD (do pedido de compra)
3. **Recalcular o valor total do encargo de cabeçalho:** o mapeamento de exemplo recalcula o valor total do encargo com base no encargo por unidade ajustado:
   * **Valor total corrigido do encargo de cabeçalho = Quantidade × Encargo de cabeçalho por unidade ajustado**
   * **Valor total corrigido do encargo de cabeçalho = 1 500 unidades × 4,00 USD = 6 000,00 USD**
4. **Mapear a diferença:** como o total original da fatura era superior ao total corrigido, o valor cobrado em excesso pode ser mapeado para uma nota de débito ou de crédito, se o mapeamento de exportação o previr:
   * **Valor cobrado em excesso = Total original da fatura - Valor total corrigido do encargo de cabeçalho**
   * **Valor cobrado em excesso = 7 500,00 USD - 6 000,00 USD = 1 500,00 USD**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o valor total corrigido do encargo de 6 000,00 USD e, se estiver mapeado, trata o valor cobrado em excesso de 1 500,00 USD como nota de débito ou de crédito.

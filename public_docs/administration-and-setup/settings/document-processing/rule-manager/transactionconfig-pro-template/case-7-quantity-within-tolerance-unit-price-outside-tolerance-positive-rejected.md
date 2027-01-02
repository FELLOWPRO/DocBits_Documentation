# Caso 7: Quantidade dentro da tolerância, Preço unitário fora da tolerância (Positivo rejeitado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade está dentro da tolerância, mas o preço unitário excede o intervalo aceitável (tolerância positiva) e não está aprovado.

## Ação:

O mapeamento de exemplo rejeita o preço unitário da fatura, ajusta-o ao do pedido de compra e, se o mapeamento de exportação o previr, mapeia o valor cobrado em excesso para uma nota de débito ou de crédito.

## Exemplo:

* **Pedido de compra (PO):**
  * Quantidade: 200 unidades
  * Preço unitário: 15,00 USD por unidade
  * Valor total: 3 000,00 USD
* **Fatura recebida:**
  * Quantidade: 198 unidades — 1 % abaixo do valor do pedido de compra, dentro da tolerância configurada de ±2 %.
  * Preço unitário: 17,00 USD por unidade — 13,33 % acima do valor do pedido de compra, fora da tolerância configurada de ±1 %; rejeitado.
  * Valor total: 3 366,00 USD
* **Níveis de tolerância:**
  * Tolerância da quantidade: ±2 %
  * Tolerância do preço unitário: ±1 %

Como a quantidade (198 unidades) está dentro da tolerância aceite, mas o preço unitário (17,00 USD) excede a tolerância aceite e não está aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar o preço unitário da fatura:** o mapeamento de exemplo não aceita o preço unitário faturado de 17,00 USD.
2. **Ajustar o preço unitário:** o mapeamento de exemplo ajusta o preço unitário ao preço unitário do pedido de compra original.
   * Preço unitário ajustado = 15,00 USD (do pedido de compra)
3. **Calcular o valor total corrigido:** com o preço unitário ajustado, o mapeamento de exemplo recalcula o valor total.
   * **Valor total corrigido = Quantidade × Preço unitário ajustado**
   * **Valor total corrigido = 198 unidades × 15,00 USD por unidade = 2 970,00 USD**
4. **Mapear a diferença:** se o mapeamento de exportação o previr, o valor cobrado em excesso pode ser mapeado para uma nota de débito ou de crédito.
   * **Valor cobrado em excesso = Total original da fatura - Valor total corrigido**
   * **Valor cobrado em excesso = 3 366,00 USD - 2 970,00 USD = 396,00 USD**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o valor total corrigido de 2 970,00 USD e, se estiver mapeado, trata o valor cobrado em excesso de 396,00 USD como nota de débito ou de crédito.

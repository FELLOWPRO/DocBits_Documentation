# Caso 11b: Quantidade acima da tolerância e preço unitário fora da tolerância — rejeitados

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade excede o limite superior e foi rejeitada; o preço unitário também está fora da tolerância e foi rejeitado.

## Ação:

O mapeamento de exemplo ajusta a quantidade e o preço unitário aos valores aprovados do pedido de compra, rejeita os excessos e processa a transação.

## Exemplo:

* **Purchase Order (PO):**
  * Quantity: 200 units
  * Unit Price: $50.00 per unit
  * Total Amount: $10,000.00
* **Invoice Received:**
  * Quantity: 220 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $55.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $12,100.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Como a quantidade (220 unidades) e o preço unitário ($55.00) excedem os limites de tolerância e nenhum dos desvios foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade excedente:** o mapeamento de exemplo não aceita as 220 unidades faturadas e ajusta a quantidade ao pedido de compra original.
   * Adjusted Quantity = 200 units (from PO)
2. **Rejeitar o preço unitário da fatura:** o mapeamento de exemplo não aceita o preço faturado de $55.00 e ajusta-o ao pedido de compra original.
   * Adjusted Unit Price = $50.00 per unit (from PO)
3. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade e o preço unitário ajustados:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 200 units × $50.00 per unit = $10,000.00**
4. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total corrigido de $10,000.00, rejeitando a quantidade excedente e o preço unitário superior.

# Caso 10b: Quantidade abaixo da tolerância e preço unitário fora da tolerância — rejeitados

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade e o preço unitário estão fora da tolerância e nenhum dos desvios foi aprovado.

## Ação:

O mapeamento de exemplo rejeita os dados da fatura, ajusta os valores ao pedido de compra e, quando o mapeamento da exportação o prevê, mapeia a diferença para uma nota de débito ou de crédito.

## Exemplo:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $30.00 per unit
  * Total Amount: $4,500.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $33.00 per unit — 10% above the PO value, outside the configured ±2% tolerance; rejected.
  * Total Amount: $4,620.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Como a quantidade (140 unidades) e o preço unitário ($33.00) estão fora dos limites de tolerância e nenhum dos desvios foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar os dados da fatura:** o mapeamento de exemplo não aceita a quantidade nem o preço unitário faturados devido ao desvio dos limites de tolerância.
2. **Ajustar a quantidade:** o mapeamento de exemplo repõe a quantidade do pedido de compra original.
   * Adjusted Quantity = 150 units (from PO)
3. **Ajustar o preço unitário:** o mapeamento de exemplo repõe o preço unitário do pedido de compra original.
   * Adjusted Unit Price = $30.00 per unit (from PO)
4. **Recalcular o valor total:** o mapeamento de exemplo recalcula o total com a quantidade e o preço unitário ajustados:
   * **Corrected Total Amount = Adjusted Quantity × Adjusted Unit Price**
   * **Corrected Total Amount = 150 units × $30.00 per unit = $4,500.00**
5. **Mapear a diferença:** como o total original da fatura é superior ao total corrigido, o valor cobrado em excesso pode ser mapeado para uma nota de débito ou de crédito, se o mapeamento da exportação o previr.
   * **Valor cobrado em excesso = Total original da fatura - Total corrigido**
   * **Valor cobrado em excesso = $4,620.00 - $4,500.00 = $120.00**
6. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total corrigido de $4,500.00 e, quando mapeado, trata o excesso de $120.00 como nota de débito ou de crédito.

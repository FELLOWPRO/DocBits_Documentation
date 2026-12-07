# Caso 11a: Quantidade acima da tolerância rejeitada; preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade da fatura excede o limite superior e foi rejeitada, mas o preço unitário está dentro da tolerância.

## Ação:

O mapeamento de exemplo ajusta a quantidade ao valor aprovado, mantém o preço unitário e processa a transação. A quantidade excedente é rejeitada e não é faturada.

## Exemplo:

* **Purchase Order (PO):**
  * Quantity: 100 units
  * Unit Price: $8.00 per unit
  * Total Amount: $800.00
* **Invoice Received:**
  * Quantity: 110 units — 10% above the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $8.00 per unit (within tolerance)
  * Total Amount: $880.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Como a quantidade (110 unidades) excede o limite superior de tolerância, com um desvio de 10% não aprovado, mas o preço unitário ($8.00) está dentro da tolerância, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade excedente:** o mapeamento de exemplo rejeita a quantidade que excede a tolerância aprovada.
2. **Ajustar a quantidade:** o mapeamento de exemplo ajusta a quantidade ao valor aprovado no pedido de compra.
   * Approved Quantity = 100 units (from PO)
3. **Manter o preço unitário:** o preço de $8.00 por unidade está dentro da tolerância e mantém-se.
4. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade aprovada e o preço unitário aceite:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 100 units × $8.00 per unit = $800.00**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total ajustado de $800.00, refletindo apenas a quantidade e o preço aprovados. As 10 unidades excedentes são rejeitadas e não são faturadas.

# Caso 10a: Quantidade abaixo da tolerância rejeitada; preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade está abaixo do limite inferior e o desvio não foi aprovado, embora o preço unitário esteja dentro da tolerância.

## Ação:

O mapeamento de exemplo ajusta a quantidade ao valor aprovado, mantém o preço unitário e processa a transação.

## Exemplo:

* **Purchase Order (PO):**
  * Quantity: 150 units
  * Unit Price: $20.00 per unit
  * Total Amount: $3,000.00
* **Invoice Received:**
  * Quantity: 140 units — 6.67% below the PO value, outside the configured ±5% tolerance; rejected.
  * Unit Price: $20.00 per unit (within tolerance)
  * Total Amount: $2,800.00
* **Tolerance Levels:**
  * Quantity Tolerance: ±5%
  * Unit Price Tolerance: ±2%

Como a quantidade (140 unidades) está abaixo do limite inferior, com um desvio de -6.67% não aprovado, mas o preço unitário ($20.00) está dentro da tolerância, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a quantidade inferior:** o mapeamento de exemplo não aceita a quantidade inferior por estar fora da tolerância aprovada.
2. **Ajustar a quantidade:** o mapeamento de exemplo ajusta a quantidade ao valor aprovado no pedido de compra.
   * Approved Quantity = 150 units (from PO)
3. **Manter o preço unitário:** o preço de $20.00 por unidade está dentro da tolerância e mantém-se.
4. **Recalcular o valor total:** o mapeamento de exemplo calcula o total com a quantidade aprovada e o preço unitário aceite:
   * **Total Amount = Approved Quantity × Unit Price**
   * **Total Amount = 150 units × $20.00 per unit = $3,000.00**
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o total ajustado de $3,000.00, refletindo a quantidade e o preço unitário aprovados. Espera-se que o fornecedor fature a quantidade aprovada na totalidade.

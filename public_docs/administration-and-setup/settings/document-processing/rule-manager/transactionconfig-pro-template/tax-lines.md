# Linhas de imposto

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

Trata as discrepâncias nos valores de imposto entre a fatura e o pedido de compra.

## Ação:

O mapeamento de exemplo ajusta as linhas de imposto de acordo com as taxas e os valores de imposto aprovados. Verifique o resultado face aos requisitos fiscais aplicáveis.

## Exemplo:

* **Pedido de compra (PO):**
  * Subtotal: 10 000,00 USD
  * Taxa de imposto: 8 %
  * Valor de imposto esperado: 800,00 USD
  * Valor total com imposto: 10 800,00 USD
* **Fatura recebida:**
  * Subtotal: 10 000,00 USD
  * Taxa de imposto: 10 % (discrepância)
  * Valor de imposto faturado: 1 000,00 USD
  * Valor total com imposto: 11 000,00 USD

Como a taxa de imposto da fatura (10 %) difere da taxa de imposto esperada (8 %) e não está aprovada, o mapeamento de exemplo faz o seguinte:

1. **Rejeitar a taxa de imposto faturada:** o mapeamento de exemplo não aceita a taxa de imposto de 10 %, porque não corresponde à taxa aprovada no pedido de compra.
2. **Ajustar a taxa de imposto:** o mapeamento de exemplo ajusta a taxa de imposto à taxa aprovada do pedido de compra.
   * Taxa de imposto ajustada = 8 % (do pedido de compra)
3. **Recalcular o valor do imposto:** o mapeamento de exemplo recalcula o valor do imposto com base na taxa de imposto ajustada:
   * **Valor de imposto corrigido = Subtotal × Taxa de imposto ajustada**
   * **Valor de imposto corrigido = 10 000,00 USD × 8 % = 800,00 USD**
4. **Recalcular o valor total:** o mapeamento de exemplo recalcula o valor total com imposto:
   * **Valor total corrigido com imposto = Subtotal + Valor de imposto corrigido**
   * **Valor total corrigido com imposto = 10 000,00 USD + 800,00 USD = 10 800,00 USD**
5. **Mapear a diferença:** se o mapeamento de exportação o previr, o imposto cobrado em excesso pode ser mapeado para uma nota de crédito ou de débito:
   * **Imposto cobrado em excesso = Valor de imposto da fatura original - Valor de imposto corrigido**
   * **Imposto cobrado em excesso = 1 000,00 USD - 800,00 USD = 200,00 USD**
6. **Processar a fatura:** o mapeamento de exemplo processa a fatura com o valor de imposto corrigido de 800,00 USD e o valor total de 10 800,00 USD e, se estiver mapeado, trata a discrepância de imposto de 200,00 USD como nota de crédito ou de débito.

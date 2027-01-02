# Casos 12, 13: Encargo de cabeçalho - Encargo por unidade dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

O encargo de cabeçalho por unidade está dentro da tolerância aceite em relação ao pedido de compra.

## Ação:

O mapeamento de exemplo processa o encargo de cabeçalho tal como faturado, aplicando-o sem ajustes.

## Exemplo:

* **Pedido de compra (PO):**
  * Encargo de cabeçalho por unidade: 3,50 USD
  * Quantidade: 1 200 unidades
  * Valor total do encargo de cabeçalho: 4 200,00 USD
* **Fatura recebida:**
  * Encargo de cabeçalho por unidade: 3,55 USD — 1,43 % acima do valor do pedido de compra, dentro da tolerância configurada de ±2 %.
  * Quantidade: 1 200 unidades
  * Valor total do encargo de cabeçalho: 4 260,00 USD
* **Níveis de tolerância:**
  * Tolerância do encargo de cabeçalho por unidade: ±2 %

Como o encargo de cabeçalho por unidade (3,55 USD) está dentro da tolerância aceite de 2 % em relação ao pedido de compra, o mapeamento de exemplo faz o seguinte:

1. **Aceitar o encargo de cabeçalho por unidade:** o mapeamento de exemplo aceita o encargo de cabeçalho faturado de 3,55 USD por unidade, por se situar dentro do limite de tolerância definido.
2. **Processar o encargo de cabeçalho:** o mapeamento de exemplo processa a fatura com o valor total do encargo de cabeçalho calculado a partir do encargo faturado por unidade e da quantidade:
   * **Valor total do encargo de cabeçalho = Quantidade × Encargo de cabeçalho por unidade**
   * **Valor total do encargo de cabeçalho = 1 200 unidades × 3,55 USD = 4 260,00 USD**
3. **Finalizar a fatura:** o mapeamento de exemplo processa a transação sem quaisquer ajustes e aceita a fatura tal como está.

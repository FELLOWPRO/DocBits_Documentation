# Caso 14: Encargo de cabeçalho - Encargo por unidade fora da tolerância (Aprovado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

O encargo de cabeçalho por unidade está fora da tolerância, mas foi aprovado.

## Ação:

O mapeamento de exemplo processa o encargo por unidade aprovado, aplicando-o à transação.

## Exemplo:

* **Pedido de compra (PO):**
  * Encargo de cabeçalho por unidade: 2,50 USD
  * Quantidade: 2 000 unidades
  * Valor total do encargo de cabeçalho: 5 000,00 USD
* **Fatura recebida:**
  * Encargo de cabeçalho por unidade: 3,00 USD — 20 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; aprovado.
  * Quantidade: 2 000 unidades
  * Valor total do encargo de cabeçalho: 6 000,00 USD
* **Níveis de tolerância:**
  * Tolerância do encargo de cabeçalho por unidade: ±5 %

Como o encargo de cabeçalho por unidade (3,00 USD) excede a tolerância aceite de 5 %, mas foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Aceitar o encargo de cabeçalho por unidade aprovado:** o mapeamento de exemplo aceita o encargo de cabeçalho faturado de 3,00 USD por unidade, pois foi aprovado apesar de exceder o limite de tolerância.
2. **Processar o encargo de cabeçalho:** o mapeamento de exemplo processa a fatura com o encargo por unidade aprovado e a quantidade:
   * **Valor total do encargo de cabeçalho = Quantidade × Encargo de cabeçalho por unidade aprovado**
   * **Valor total do encargo de cabeçalho = 2 000 unidades × 3,00 USD = 6 000,00 USD**
3. **Finalizar a fatura:** o mapeamento de exemplo processa a transação com os encargos aprovados, refletindo o valor total de 6 000,00 USD.

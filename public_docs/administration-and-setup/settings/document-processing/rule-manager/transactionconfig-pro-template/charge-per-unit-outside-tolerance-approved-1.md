# Caso 14: Linha de encargo - Encargo por unidade fora da tolerância (Aprovado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

O encargo por unidade está fora da tolerância, mas foi aprovado.

## Ação:

O mapeamento de exemplo aceita o encargo por unidade e aplica os encargos aprovados, processando a transação em conformidade.

## Exemplo:

* **Pedido de compra (PO):**
  * Encargo por unidade: 4,50 USD
  * Quantidade: 1 000 unidades
  * Valor total do encargo: 4 500,00 USD
* **Fatura recebida:**
  * Encargo por unidade: 5,00 USD — 11,11 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; aprovado.
  * Quantidade: 1 000 unidades
  * Valor total do encargo: 5 000,00 USD
* **Níveis de tolerância:**
  * Tolerância do encargo por unidade: ±5 %

Como o encargo por unidade (5,00 USD) está fora da tolerância aceite de 5 %, mas foi aprovado, o mapeamento de exemplo faz o seguinte:

1. **Aceitar o encargo por unidade aprovado:** o mapeamento de exemplo aceita o encargo faturado de 5,00 USD por unidade, pois foi aprovado apesar de exceder o limite de tolerância.
2. **Processar a transação:** o mapeamento de exemplo processa a fatura com o encargo por unidade aprovado e a quantidade:
   * **Valor total do encargo = Quantidade × Encargo por unidade aprovado**
   * **Valor total do encargo = 1 000 unidades × 5,00 USD = 5 000,00 USD**
3. **Finalizar a fatura:** o mapeamento de exemplo processa a transação com os encargos aprovados, refletindo o valor total de 5 000,00 USD.

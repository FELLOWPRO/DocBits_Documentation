# Casos 12, 13: Linha de encargo - Encargo por unidade dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

O encargo por unidade na fatura está dentro da tolerância aceite em relação ao pedido de compra.

## Ação:

O mapeamento de exemplo aceita o encargo por unidade tal como faturado e processa a transação sem ajustes.

## Exemplo:

* **Pedido de compra (PO):**
  * Encargo por unidade: 5,00 USD
  * Quantidade: 500 unidades
  * Valor total do encargo: 2 500,00 USD
* **Fatura recebida:**
  * Encargo por unidade: 5,10 USD — 2 % acima do valor do pedido de compra, dentro da tolerância configurada de ±3 %.
  * Quantidade: 500 unidades
  * Valor total do encargo: 2 550,00 USD
* **Níveis de tolerância:**
  * Tolerância do encargo por unidade: ±3 %

Como o encargo por unidade (5,10 USD) está dentro da tolerância aceite de 3 % em relação ao pedido de compra, o mapeamento de exemplo faz o seguinte:

1. **Aceitar o encargo por unidade:** o mapeamento de exemplo aceita o encargo faturado de 5,10 USD por unidade, por se situar dentro do limite de tolerância definido.
2. **Processar a transação:** o mapeamento de exemplo processa a fatura com o valor total do encargo calculado a partir do encargo faturado por unidade e da quantidade:
   * **Valor total do encargo = Quantidade × Encargo por unidade**
   * **Valor total do encargo = 500 unidades × 5,10 USD = 2 550,00 USD**
3. **Finalizar a fatura:** o mapeamento de exemplo processa a transação sem quaisquer ajustes e aceita a fatura tal como está.

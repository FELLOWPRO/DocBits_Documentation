# Caso 8a, 9a: Quantidade fora da tolerância (Aprovado), Preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade da fatura está fora da tolerância aceite, mas foi aprovada, enquanto o preço unitário se mantém dentro da tolerância.

## Ação:

O mapeamento de exemplo aceita a quantidade aprovada e o preço unitário conforme a fatura e processa a transação em conformidade.

## Exemplo:

* **Pedido de compra (PO):**
  * Quantidade: 150 unidades
  * Preço unitário: 12,00 USD por unidade
  * Valor total: 1 800,00 USD
* **Fatura recebida:**
  * Quantidade: 160 unidades — 6,67 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; aprovada.
  * Preço unitário: 12,00 USD por unidade (dentro da tolerância)
  * Valor total: 1 920,00 USD
* **Níveis de tolerância:**
  * Tolerância da quantidade: ±5 %
  * Tolerância do preço unitário: ±2 %

Como a quantidade (160 unidades) excede o limite de tolerância aceite, mas foi aprovada, e o preço unitário (12,00 USD) está dentro do intervalo aceite, o mapeamento de exemplo faz o seguinte:

1. **Aceitar a quantidade aprovada:** o mapeamento de exemplo reconhece que a quantidade foi aprovada, apesar de estar fora do intervalo de tolerância normal.
2. **Aceitar o preço unitário:** o preço unitário de 12,00 USD por unidade está dentro da tolerância aceite, pelo que é aceite tal como faturado.
3. **Processar a transação:** o mapeamento de exemplo calcula o valor total com a quantidade aprovada e o preço unitário:
   * **Valor total = Quantidade × Preço unitário**
   * **Valor total = 160 unidades × 12,00 USD por unidade = 1 920,00 USD**
4. **Finalizar a fatura:** o mapeamento de exemplo processa a fatura com o valor total de 1 920,00 USD, refletindo a quantidade aprovada e o preço unitário aceite.

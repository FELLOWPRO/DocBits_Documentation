# Caso 1, 2, 3: Quantidade e preço unitário dentro da tolerância

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das suas regras ativas, do mapeamento da exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade e o preço unitário da fatura estão dentro da tolerância aceite em relação ao pedido de compra.

## Ação:

O mapeamento de exemplo aceita os valores da fatura e calcula o total a partir da quantidade e do preço unitário indicados.

## Exemplo:

**Pedido de compra:**

Quantidade: 100 unidades

Preço unitário: 10,00 USD por unidade

Montante total: 1 000,00 USD

**Fatura recebida:**

Quantidade: 101 unidades — 1 % acima do valor do pedido de compra, dentro da tolerância definida de ±2 %.

Preço unitário: 10,05 USD por unidade — 0,5 % acima do valor do pedido de compra, dentro da tolerância definida de ±1 %.

Montante total: 1 015,05 USD

**Limites de tolerância:**

Tolerância de quantidade: ±2 %

Tolerância de preço unitário: ±1 %


Como a quantidade (101 unidades) e o preço unitário (10,05 USD) estão dentro da tolerância aceite em relação ao pedido de compra, o mapeamento de exemplo faz o seguinte:


1. **Aceitar os valores da fatura:** a quantidade e o preço unitário são aceites por estarem dentro dos limites de tolerância definidos.

2. **Calcular o valor total:** o total é calculado com os valores aceites:

* Montante total = Quantidade × Preço unitário

* Montante total = 101 unidades × 10,05 USD por unidade = 1 015,05 USD

3. **Processar a fatura:** a fatura é processada com o total de 1 015,05 USD e os registos financeiros são atualizados.

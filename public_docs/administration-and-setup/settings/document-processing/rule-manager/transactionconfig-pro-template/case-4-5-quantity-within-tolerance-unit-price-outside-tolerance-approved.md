# Caso 4, 5: Quantidade dentro da tolerância, Preço unitário fora da tolerância (Aprovado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade da fatura está dentro da tolerância, mas o preço unitário está fora do intervalo de tolerância aceite. No entanto, este desvio no preço unitário foi revisto e aprovado pelos responsáveis competentes.

## Ação:

O mapeamento de exemplo ajusta o preço unitário ao do pedido de compra e aplica os encargos de linha necessários para refletir a diferença.

## Exemplo:

**Pedido de compra (PO):**

Quantidade: 100 unidades

Preço unitário: 10,00 USD por unidade

Valor total: 1 000,00 USD

**Fatura recebida:**

Quantidade: 100 unidades (dentro da tolerância)

Preço unitário: 11,00 USD por unidade (fora da tolerância de ±5 %)

Valor total: 1 100,00 USD

**Níveis de tolerância:**

Tolerância da quantidade: ±2 %

Tolerância do preço unitário: ±5 % (intervalo esperado: 9,50 USD a 10,50 USD)

**Aprovação:**

* O preço unitário de 11,00 USD está fora do intervalo de tolerância, mas foi aprovado manualmente pelo departamento responsável.

Como a quantidade está dentro da tolerância, mas o preço unitário está fora da tolerância (embora aprovado), o mapeamento de exemplo faz o seguinte:

1. **Ajustar o preço unitário**: o mapeamento de exemplo repõe o preço unitário do pedido de compra, uma vez que o desvio foi aprovado:

* **Preço unitário ajustado = 10,00 USD por unidade**

* **Valor total ajustado = 100 unidades × 10,00 USD por unidade = 1 000,00 USD**

2. **Aplicar um encargo de linha pela diferença**: como o preço unitário aprovado de 11,00 USD é superior ao preço unitário de 10,00 USD do pedido de compra, o mapeamento de exemplo aplica um encargo de linha para refletir esta diferença:

* **Valor do encargo de linha = (Preço unitário aprovado da fatura - Preço unitário do pedido de compra) × Quantidade**

* **Valor do encargo de linha = (11,00 USD - 10,00 USD) × 100 unidades = 100,00 USD**

3. **Processar a fatura**: o mapeamento de exemplo processa a fatura com:

* **Valor base:** 1 000,00 USD

* **Encargo de linha:** 100,00 USD

* **Valor total processado:** 1 100,00 USD

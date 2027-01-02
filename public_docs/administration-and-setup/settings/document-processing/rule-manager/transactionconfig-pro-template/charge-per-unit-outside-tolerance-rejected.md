# Caso 15: Linha de encargo - Encargo por unidade fora da tolerância (Rejeitado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário

O encargo por unidade numa linha de encargo está fora da tolerância e o desvio não foi aprovado. Este caso diz respeito a um encargo de linha, não a um encargo de cabeçalho.

## Ação ilustrativa

Um mapeamento configurado para utilizar o encargo do pedido de compra após a rejeição substituiria o encargo por unidade da fatura pelo valor do pedido de compra. Qualquer ajuste separado ou nota de débito/crédito depende do mapeamento de exportação e das decisões de aprovação.

## Exemplo

* **Pedido de compra (PO):**
  * Encargo de linha por unidade: 4,00 USD
  * Quantidade: 1 500 unidades
  * Total do encargo de linha: 6 000,00 USD
* **Fatura recebida:**
  * Encargo de linha por unidade: 5,00 USD — 25 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; rejeitado.
  * Quantidade: 1 500 unidades
  * Total do encargo de linha: 7 500,00 USD
* **Tolerância configurada:** encargo por unidade ±5 %.

Neste mapeamento ilustrativo:

1. Rejeita-se o encargo faturado de 5,00 USD por unidade, porque o desvio de 25 % excede a tolerância de ±5 % e não foi aprovado.
2. Utiliza-se o encargo por unidade do pedido de compra, de 4,00 USD.
3. Recalcula-se o total do encargo de linha: **1 500 unidades × 4,00 USD = 6 000,00 USD**.
4. Calcula-se o excesso de encargo faturado: **7 500,00 USD - 6 000,00 USD = 1 500,00 USD**.
5. Aplica-se o tratamento configurado para essa diferença. Uma nota de crédito de 1 500,00 USD é um possível resultado mapeado, não uma ação garantida do sistema. O seu montante, sinal, tipo de documento e emissão dependem das regras ativas, do mapeamento de exportação e das aprovações.

Valide o mapeamento do encargo de linha e os documentos contabilísticos resultantes antes de utilizar este cenário em produção.

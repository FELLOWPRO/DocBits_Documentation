# Caso 8b, 9b: Quantidade fora da tolerância (Aprovado), Preço unitário fora da tolerância (Aprovado)

{% hint style="info" %}
Este é um exemplo ilustrativo de um mapeamento configurado, não um comportamento predefinido. Os resultados reais dependem das regras ativas, do mapeamento de exportação e das decisões de aprovação. Consulte a [visão geral](README.md).
{% endhint %}

## Cenário:

A quantidade e o preço unitário estão fora do intervalo de tolerância, mas ambos foram aprovados.

## Ação:

O mapeamento de exemplo processa a transação com os valores da fatura, tanto para a quantidade como para o preço unitário, aplicando os ajustes ou encargos de linha necessários.

## Exemplo:

* **Pedido de compra (PO):**
  * Quantidade: 200 unidades
  * Preço unitário: 25,00 USD por unidade
  * Valor total: 5 000,00 USD
* **Fatura recebida:**
  * Quantidade: 220 unidades — 10 % acima do valor do pedido de compra, fora da tolerância configurada de ±5 %; aprovada.
  * Preço unitário: 27,00 USD por unidade — 8 % acima do valor do pedido de compra, fora da tolerância configurada de ±2 %; aprovado.
  * Valor total: 5 940,00 USD
* **Níveis de tolerância:**
  * Tolerância da quantidade: ±5 %
  * Tolerância do preço unitário: ±2 %

Como a quantidade (220 unidades) e o preço unitário (27,00 USD) estão fora dos limites de tolerância aceites, mas foram aprovados, o mapeamento de exemplo faz o seguinte:

1. **Aceitar a quantidade aprovada:** o mapeamento de exemplo aceita a quantidade faturada de 220 unidades, pois foi aprovada apesar de estar fora do intervalo de tolerância.
2. **Aceitar o preço unitário aprovado:** o mapeamento de exemplo aceita o preço unitário faturado de 27,00 USD por unidade, pois foi aprovado apesar de estar fora do intervalo de tolerância.
3. **Calcular o valor total:** o mapeamento de exemplo calcula o valor total com base nos valores aprovados da fatura:
   * **Valor total = Quantidade × Preço unitário**
   * **Valor total = 220 unidades × 27,00 USD por unidade = 5 940,00 USD**
4. **Aplicar os ajustes ou encargos de linha necessários:** se aplicável, o mapeamento de exemplo pode aplicar encargos de linha ou ajustes adicionais, de acordo com as políticas da organização para o tratamento de desvios aprovados.
5. **Processar a fatura:** o mapeamento de exemplo processa a fatura com os valores aprovados de quantidade e de preço unitário, finalizando a transação com o valor total de 5 940,00 USD.

# Calcular preço unitário do PO

## **Visão geral**

Normalmente, o DocBits compara o preço da fatura com o preço unitário que vem com a ordem de compra. Com esta configuração, o DocBits calcula em vez disso o preço unitário de cada linha da ordem de compra a partir do valor líquido e da quantidade da linha. Isto é útil quando o preço unitário na ordem de compra (no Infor ERP / SAP) difere do preço na fatura, por exemplo porque um desconto é aplicado ao preço unitário na ordem de compra enquanto a fatura aplica o desconto ao valor líquido.

## **Passos para ativação**

1.  Navegue até **Settings → Document Processing → Document Types**.

2.  Selecione o tipo de documento desejado e clique em **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-pt.png" alt="Acesso às definições adicionais do tipo de documento Fatura."><figcaption><p>Acesso às definições adicionais do tipo de documento Fatura.</p></figcaption></figure>
3.  Na seção **Purchase Order**, ative a opção **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-pt.png" alt="Secção Purchase Order de More Settings com a opção Calculate PO Unit Price"><figcaption><p>A opção <strong>Calculate PO Unit Price</strong> na secção Purchase Order.</p></figcaption></figure>

## Como o preço é calculado

Uma vez que a configuração esteja ativada, o preço unitário de uma linha do pedido de compra é calculado como:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

onde o **valor da linha** é escolhido da seguinte forma:

| A linha do pedido de compra contém                                                             | Valor da linha usado                   |
| ----------------------------------------------------------------------------------------------- | -------------------------------------- |
| um **valor líquido** maior que 0 e não acima do total da linha              | o valor líquido                        |
| nenhum valor líquido, ou um valor líquido acima do total da linha                               | o **total** da linha                   |
| nenhum valor positivo, ou nenhuma quantidade positiva                                           | nada é calculado, o preço do PO permanece |

Por que o valor líquido vem primeiro: o ERP envia o valor líquido da linha e leva **impostos e encargos por cima** no total da linha. Dividir um total com impostos pela quantidade resulta num preço unitário bruto, e toda fatura com preço líquido apareceria então como _preço unitário subestimado_, embora esteja correta. O exemplo prático abaixo mostra a diferença.

Um valor líquido **maior** que o total da linha não pode ser um valor líquido, portanto nesse caso o total é usado.

**Unit Price Per** é a quantidade a que o preço se refere, por exemplo 100 quando um preço é indicado por 100 unidades. Um valor 0 ou vazio conta como 1.

{% hint style="info" %}
O preço calculado é guardado com os dados da ordem de compra no documento e é **recalculado a cada conciliação do documento** (Auto PO Match, conciliação manual, conciliação ao salvar). Um documento conciliado antes da alteração da configuração assume o novo preço na próxima conciliação — não é necessário recarregar o pedido de compra.
{% endhint %}

## Exemplo prático

Uma linha de ordem de compra com quantidade 9, valor líquido 879,84 e total da linha 954,63 (incluindo 8,5% de imposto), com Unit Price Per = 1:

| Base do valor | Cálculo | Preço unitário |
| --- | --- | --- |
| Valor líquido da linha | 879,84 ÷ 9 × 1 | 97,76 |
| Total com 8,5% de imposto | 954,63 ÷ 9 × 1 | 106,07 |

A comparação com uma fatura com preços líquidos exige neste exemplo o preço unitário líquido de 97,76.

## Configurações relacionadas

* [Regras de Conciliação de Pedido de Compra](purchase-order-matching-rules.md) — as regras comparam o preço unitário **efetivo**, que é este preço calculado quando a configuração está ativada.
* [Configurações de Tolerância de Pedido de Compra](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — o quanto o preço da fatura pode divergir do preço calculado.

# Descontos

## **Visão geral**

Se a sua tabela extraída contiver a coluna **Discount** ou **Discount Percentage**, o **DocBits** aplicará automaticamente o desconto correspondente ao Unit Price durante o processamento no [**ecrã de Correspondência de Ordem de Compra**](../purchase-order-matching/README.md).

## Exceções

Os descontos não são aplicados automaticamente quando é utilizada a funcionalidade de correspondência múltipla. Mais informações sobre a funcionalidade de correspondência múltipla podem ser encontradas em [Correspondência de Ordem de Compra](../purchase-order-matching/README.md#mais-de-uma-linha-por-correspondência).

## Cálculo do desconto

O **Discount** é um montante para a linha inteira. O DocBits divide-o pela quantidade e subtrai o resultado ao preço unitário:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Exemplo: quantidade 10, preço unitário 100, desconto 100. O preço unitário com desconto é 100 - 100 / 10 = 90.

## Cálculo do desconto percentual

Quando está presente um **Discount Percentage**, o preço unitário com desconto é calculado através da seguinte fórmula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Cálculo do desconto por unidade

Quando está presente um **Discount per Unit**, o DocBits subtrai-o diretamente ao preço unitário:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Os exemplos desta página pressupõem uma unidade de preço de 1. O desconto por unidade refere-se à mesma unidade de preço que o preço unitário.

## Arredondamento

Todos os resultados de preço unitário com desconto são arredondados para quatro casas decimais, para consistência no processamento subsequente.

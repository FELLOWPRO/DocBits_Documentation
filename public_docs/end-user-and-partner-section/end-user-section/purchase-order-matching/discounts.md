# Descontos

## **Visão Geral**

Se sua tabela extraída contiver a coluna **Desconto** ou **Porcentagem de desconto**, **DocBits** aplicará automaticamente o desconto correspondente ao Preço unitário durante o processamento na [**tela de correspondência de ordem de compra**](.).

## Exceções

Os descontos não serão aplicados automaticamente quando o recurso de correspondências múltiplas for utilizado. Mais informações sobre o recurso de correspondências múltiplas podem ser encontradas [aqui](.#correspondencias-multiplas).

## Cálculo de Desconto

O **Desconto** é um valor para a linha inteira. O DocBits divide-o pela quantidade e subtrai o resultado do preço unitário:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT / QUANTITY
```

Exemplo: quantidade 10, preço unitário 100, desconto 100. O preço unitário com desconto é 100 - 100 / 10 = 90.

## Cálculo de Porcentagem de Desconto

Quando uma **Porcentagem de desconto** está presente, o preço unitário com desconto é calculado usando a seguinte fórmula:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE * (1 - DISCOUNT_PERCENT / 100)
```

## Cálculo do Desconto por unidade

Quando um **Desconto por unidade** está presente, o DocBits subtrai-o diretamente do preço unitário:

```
UNIT_PRICE_DISCOUNTED = UNIT_PRICE - DISCOUNT_PER_UNIT
```

Os exemplos desta página pressupõem uma unidade de preço de 1. O desconto por unidade refere-se à mesma unidade de preço que o preço unitário.

## Arredondamento

Todos os resultados de preço unitário com desconto são arredondados para quatro casas decimais para consistência no processamento subsequente.

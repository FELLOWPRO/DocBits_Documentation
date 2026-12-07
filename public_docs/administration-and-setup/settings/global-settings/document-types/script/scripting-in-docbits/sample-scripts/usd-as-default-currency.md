---
description: Um script que define USD como moeda padrão e verifica se a moeda é um dos códigos aceites
---

# USD como Moeda Padrão

## O que faz este script?

Preenche um campo de moeda vazio com `USD`, converte duas grafias longas comuns do dólar norte-americano para o código `USD` e marca o campo como inválido se o valor final não for um dos códigos de moeda aceites. Altera apenas o campo `currency` do documento; não converte nenhum montante.

## Antes de usar

Os códigos aceites na lista (`USD`, `EUR`, `GBP`, `CAD`, `AUD`, `CHF`) são exemplos. Substitua-os pelas moedas que realmente processa.

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
currency = get_field_value(document_data, "currency", "")

# 1. Normalize
if not currency:
    currency = "USD"                       # default for an empty field
elif currency in ("USD US Dollar", "U.S. Dollars"):
    currency = "USD"

set_field_value(document_data, "currency", currency)

# 2. Check against the accepted codes
accepted = ["USD", "EUR", "GBP", "CAD", "AUD", "CHF"]
if currency not in accepted:
    set_field_as_invalid(document_data, "currency", "Currency is not valid")
else:
    set_field_as_valid(document_data, "currency", "")
```

## Explicação Passo a Passo

1. **Ler a moeda** do documento.
2. **Normalizá-la**: um valor vazio passa a `USD`, e as grafias "USD US Dollar" e "U.S. Dollars" passam a `USD`.
3. **Escrever o valor de volta** e guardá-lo na variável `currency`, para que a verificação abaixo veja o valor final.
4. **Verificar o código** face à lista de moedas aceites e mostrar uma mensagem de validação se não constar da lista.

## Funções Utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler o valor de um campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Escrever o valor de um campo
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar uma mensagem de validação
- [set\_field\_as\_valid()](../field-functions.md#set\_field\_as\_valid) — Limpar a mensagem de validação

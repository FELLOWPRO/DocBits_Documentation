# Cálculo de Encargos Totais

## O que faz este script?

Soma encargos adicionais, aqui frete e embalagem, e escreve a soma no campo `total_charges`. Use-o quando os seus documentos trazem os encargos em campos separados e a exportação precisa de um total único.

## Antes de usar

Os nomes de campo `additional_amount_2` (frete) e `additional_amount` (embalagem) e o campo de destino `total_charges` são exemplos. Substitua-os pelos campos do seu tipo de documento.

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
freight = get_field_value(document_data, "additional_amount_2", "")
packaging = get_field_value(document_data, "additional_amount", "")

total = 0.0
for value in (freight, packaging):
    if value:
        try:
            total += float(value)
        except ValueError:
            pass  # ignore values that are not plain numbers

# set_field_value creates the field if it does not exist
set_field_value(document_data, "total_charges", "{0:.2f}".format(total))
```

## Explicação Passo a Passo

1. **Ler os valores de frete e de embalagem** com `get_field_value()`.
2. **Somar os valores que são números**. Campos vazios contam como 0 e um valor que não é um número simples é ignorado em vez de parar o script.
3. **Escrever a soma** com duas casas decimais em `total_charges`. O campo é criado automaticamente se não existir.

## Funções Utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler o valor de um campo
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Escrever o valor de um campo, cria o campo se necessário

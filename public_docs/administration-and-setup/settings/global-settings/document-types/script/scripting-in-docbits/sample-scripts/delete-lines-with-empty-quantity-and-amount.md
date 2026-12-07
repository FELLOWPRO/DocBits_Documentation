# Eliminar Linhas Vazias e Verificar o Valor Líquido

## O que faz este script?

Dois passos num só script para faturas com uma tabela de itens de linha:

1. **Remover linhas vazias.** As linhas em que a quantidade e o valor da linha estão vazios ou a zero são marcadas como eliminadas. Estas linhas são muitas vezes rodapés de página ou linhas em branco lidas por engano como linhas de tabela, e de outra forma seriam exportadas.
2. **Verificar os totais.** Os valores das linhas são somados e comparados com o valor líquido do documento. Se diferirem em mais de 0,05, o valor líquido é marcado como inválido para que uma pessoa o verifique.

## Antes de usar

* A tabela `INVOICE_TABLE`, as colunas `TOTAL_AMOUNT` e `QUANTITY` e o campo `net_amount` são exemplos; use os nomes do seu tipo de documento.
* O script marca linhas com `is_deleted`; não usa `remove_rows_from_table()`. Teste-o em documentos de exemplo e verifique os itens de linha no ecrã de validação antes de confiar nele. Para remover linhas por posição, consulte [Funções de Tabela](../table-functions.md#remove\_rows\_from\_table).
* A tolerância de 0,05 é um exemplo. A [Validação da Soma da Tabela](table-sum-validation.md) usa 0,01; escolha um único valor para todos os seus scripts.

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
table = tables_dict.get("INVOICE_TABLE")

if table:
    # Step 1: mark lines with empty quantity and amount as deleted
    for row in table["rows"]:
        amount = get_column_value(row, "TOTAL_AMOUNT", "0")
        quantity = get_column_value(row, "QUANTITY", "0")
        try:
            if float(amount or 0) == 0 and float(quantity or 0) == 0:
                row["is_deleted"] = True
        except ValueError:
            pass  # leave lines with non-numeric values untouched

    # Step 2: compare the sum of the remaining lines with the net amount
    lines_total = 0.0
    for row in table["rows"]:
        if row.get("is_deleted"):
            continue
        try:
            lines_total += float(get_column_value(row, "TOTAL_AMOUNT", "0") or 0)
        except ValueError:
            pass

    try:
        net_amount = float(get_field_value(document_data, "net_amount", "0") or 0)
        if abs(net_amount - lines_total) > 0.05:
            set_field_as_invalid(document_data, "net_amount",
                                 "Invoice total mismatches lines total", "AMOUNTS_MISMATCH")
    except ValueError:
        pass
```

## Explicação Passo a Passo

1. **Ler a tabela** `INVOICE_TABLE`. Nada acontece se o documento não tiver essa tabela.
2. **Marcar as linhas vazias**: uma linha é marcada como eliminada quando a quantidade e o valor da linha estão ambos a zero ou vazios.
3. **Somar as linhas restantes** (as linhas eliminadas são ignoradas).
4. **Comparar** a soma com o valor líquido. Se a diferença for superior a 0,05, o valor líquido é marcado como inválido com o código `AMOUNTS_MISMATCH` e a mensagem "Invoice total mismatches lines total".

Isto ajuda a manter os dados consistentes para um sistema ERP que espera montantes exatos.

## Funções Utilizadas

- [get\_column\_value()](../table-functions.md#get\_column\_value) — Ler valores de colunas das linhas
- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler o valor líquido
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar uma mensagem de validação

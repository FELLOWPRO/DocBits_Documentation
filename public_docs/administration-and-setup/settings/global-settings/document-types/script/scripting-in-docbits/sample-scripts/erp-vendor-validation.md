# Validação de Fornecedor ERP

{% hint style="info" %}
**Pré-requisito:** A pesquisa fulltext tem de estar ativada para a sua organização (preferência `OPENSEARCH_ENABLED`); consulte [Funções de Pesquisa Fulltext e Vetorial](../fulltext-search-functions.md).
{% endhint %}

Os dados mestre do ERP (fornecedores, ordens de compra, clientes, materiais) têm de estar indexados para a sua organização. Pergunte ao seu contacto no DocBits se isso está configurado.

## O que faz este script?

Valida se o fornecedor na fatura existe nos dados mestre do ERP indexados no OpenSearch. Se o fornecedor não for encontrado no ERP, o campo é marcado como inválido. Isto complementa a função existente `is_supplier_valid()` pesquisando no índice do ERP em vez da tabela de lookup.

{% hint style="warning" %}
**A pesquisa por nome é aproximada:** Uma pesquisa por nome de fornecedor pode devolver também fornecedores semelhantes, pelo que um nome apenas próximo de um fornecedor real pode passar como válido. Quando o documento tem um número de fornecedor, prefira a variante "Validar com Número do Fornecedor" abaixo.
{% endhint %}

## Gatilho

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    erp_matches = fulltext_search_erp(
        vendor,
        entity_types="vendor",
        size=5
    )

    if not erp_matches:
        set_field_as_invalid(
            document_data, "supplier_name",
            "Vendor not found in ERP master data"
        )
```

## Variante: Validar com Número do Fornecedor

```python
vendor_nr = get_field_value(document_data, "supplier_id", "")

if vendor_nr:
    erp_matches = fulltext_search_erp(
        vendor_nr,
        entity_types="vendor",
        vendor_number=vendor_nr,
        size=1
    )

    if erp_matches:
        # Preencher automaticamente o nome do fornecedor a partir do ERP
        erp_vendor = erp_matches[0]
        set_field_value(document_data, "supplier_name",
                        erp_vendor.get("vendor_name", ""))
    else:
        set_field_as_invalid(
            document_data, "supplier_id",
            f"Vendor '{vendor_nr}' not found in ERP"
        )
```

## Explicação Passo a Passo

1. **Ler nome do fornecedor** do documento atual
2. **Pesquisar dados mestre do ERP** com `fulltext_search_erp()` filtrando por tipo de entidade `"vendor"`
3. **Se não encontrado**: Marcar o campo do nome do fornecedor como inválido
4. **Variante**: Pesquisar por número do fornecedor e preencher automaticamente o nome do fornecedor a partir dos dados do ERP

## Funções Utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler valor do campo
- [fulltext\_search\_erp()](../fulltext-search-functions.md#fulltext\_search\_erp) — Pesquisar dados mestre do ERP
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar erro de validação
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Escrever valor do campo

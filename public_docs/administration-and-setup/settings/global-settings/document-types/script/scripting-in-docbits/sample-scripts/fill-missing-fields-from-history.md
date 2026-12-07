# Preencher Campos Ausentes do Histórico de Documentos

{% hint style="info" %}
**Pré-requisito:** A pesquisa fulltext tem de estar ativada para a sua organização (preferência `OPENSEARCH_ENABLED`); consulte [Funções de Pesquisa Fulltext e Vetorial](../fulltext-search-functions.md).
{% endhint %}

## O que faz este script?

Quando um documento tem um número de PO mas não tem nome de fornecedor, o script pesquisa no arquivo faturas anteriores que mencionam o mesmo número de PO e preenche o nome do fornecedor aí encontrado. Poupa escrita, mas o valor vem de outro documento, pelo que tem de ser verificado.

{% hint style="warning" %}
**Preencha apenas campos pouco críticos e nunca montantes.** A pesquisa no arquivo encontra qualquer documento que contenha o número de PO, não necessariamente um do mesmo fornecedor ou para a mesma entrega. Copie apenas valores descritivos, como um nome de fornecedor ou uma condição de pagamento, e deixe uma pessoa confirmá-los. Não copie montantes (por exemplo `total_amount`) de outro documento: um montante errado passaria para a exportação.
{% endhint %}

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
po = get_field_value(document_data, "purchase_order", "")
supplier = get_field_value(document_data, "supplier_name", "")

if po and not supplier:
    # Search archive for documents with this PO number
    history = fulltext_search(
        po,
        doc_type="INVOICE",
        size=3
    )

    current_doc_id = document_json["doc_id"]
    for doc in history:
        if doc["doc_id"] != current_doc_id and doc.get("vendor_name"):
            set_field_value(document_data, "supplier_name", doc["vendor_name"])
            set_field_as_invalid(
                document_data, "supplier_name",
                f"Suggested from {doc['name']} - please confirm"
            )
            break
```

## Explicação Passo a Passo

1. **Ler o número de PO e o fornecedor** do documento atual.
2. **Verificar a condição**: prosseguir apenas se existir um número de PO mas faltar o fornecedor.
3. **Pesquisar no arquivo** outras faturas que contenham o número de PO, excluindo o documento atual.
4. **Copiar o nome do fornecedor** da primeira correspondência que tenha um e marcar o campo, para que o revisor confirme a sugestão.

## Funções Utilizadas

- [get\_field\_value()](../field-functions.md#get\_field\_value) — Ler o valor de um campo
- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Pesquisar texto OCR em todos os documentos
- [set\_field\_value()](../field-functions.md#set\_field\_value) — Escrever o valor de um campo
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar uma mensagem de validação

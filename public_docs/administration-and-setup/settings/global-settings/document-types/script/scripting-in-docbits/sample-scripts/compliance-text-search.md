# Pesquisa de Texto de Conformidade (Reverse Charge)

{% hint style="info" %}
**Pré-requisito:** A pesquisa fulltext tem de estar ativada para a sua organização (preferência `OPENSEARCH_ENABLED`); consulte [Funções de Pesquisa Fulltext e Vetorial](../fulltext-search-functions.md).
{% endhint %}

## O que faz este script?

Mostra como usar o arquivo de documentos para ver se um fornecedor já usou uma expressão de conformidade como "REVERSE CHARGE" em faturas anteriores e para remeter o revisor para elas. Como a pesquisa no arquivo abrange **todos** os documentos da organização, nunca deve decidir por si só o que a fatura atual contém.

{% hint style="warning" %}
**Não defina o código fiscal a partir do arquivo.** `fulltext_search()` pesquisa todos os documentos. Se alguma fatura do arquivo contiver a expressão, a pesquisa devolve um resultado para cada fatura nova. Para verificar se o documento **atual** contém a expressão, leia o seu próprio texto com `get_document_content()`, como mostrado em [Detecção de Código Fiscal](tax-code-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

O script procura faturas anteriores do **mesmo fornecedor** que contenham a expressão e mostra apenas um aviso.

```python
vendor = get_field_value(document_data, "supplier_name", "")

if vendor:
    earlier = fulltext_search(
        "REVERSE CHARGE",
        search_type="match_phrase",
        doc_type="INVOICE",
        vendor_name=vendor,
        size=5
    )

    current_doc_id = document_json["doc_id"]
    earlier = [d for d in earlier if d["doc_id"] != current_doc_id]

    if earlier:
        set_field_as_invalid(
            document_data, "tax_code",
            f"Earlier invoices of this supplier mention reverse charge (for example {earlier[0]['name']}) - please check the tax code"
        )
```

## Variante: Pesquisa Fuzzy (Tolerante a Erros de OCR)

Use `search_type="fuzzy"` para encontrar também textos com leituras erradas de OCR como "REVERS CHARG" (até 2 diferenças de caracteres). Encontra mais, mas produz também mais falsos positivos.

```python
earlier = fulltext_search(
    "REVERSE CHARGE",
    search_type="fuzzy",
    doc_type="INVOICE",
    vendor_name=vendor,
    size=5
)
```

## Explicação Passo a Passo

1. **Ler o nome do fornecedor** do documento atual.
2. **Pesquisar no arquivo** a expressão, limitada às faturas desse fornecedor.
3. **Excluir o documento atual** dos resultados.
4. **Mostrar um aviso** no código fiscal, para que o revisor verifique o tratamento fiscal. O script não altera o código fiscal.

## Funções Utilizadas

- [fulltext\_search()](../fulltext-search-functions.md#fulltext\_search) — Pesquisar texto OCR em todos os documentos
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar uma mensagem de validação

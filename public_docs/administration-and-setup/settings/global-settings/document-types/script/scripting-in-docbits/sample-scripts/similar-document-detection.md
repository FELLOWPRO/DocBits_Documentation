# Detecção de Documentos Semelhantes (Pesquisa Vetorial)

{% hint style="info" %}
**Pré-requisito:** A pesquisa fulltext tem de estar ativada para a sua organização (preferência `OPENSEARCH_ENABLED`); consulte [Funções de Pesquisa Fulltext e Vetorial](../fulltext-search-functions.md).
{% endhint %}

## O que faz este script?

Procura documentos cujo conteúdo é quase idêntico ao do documento atual e mostra um **aviso** no número da fatura. O aviso ajuda uma pessoa a decidir se o documento é uma cópia reenviada de uma fatura que já foi processada.

{% hint style="warning" %}
**Por que é apenas um aviso:** As faturas do mesmo fornecedor costumam usar o mesmo layout e formulações semelhantes, pelo que até faturas diferentes podem ser muito parecidas. Uma semelhança elevada, por si só, não é prova de duplicado nem de fraude. Use um limiar alto (por exemplo 98 % ou mais) e deixe uma pessoa decidir no passo de revisão. Para uma verificação exata de duplicados, use [Detecção de Faturas Duplicadas](duplicate-invoice-detection.md).
{% endhint %}

## Trigger

`AFTER_FORMATTING` no tipo de documento **INVOICE**. O gatilho é selecionado quando cria o script; consulte [Scripts de Exemplo](README.md#triggers).

## Script Completo

```python
doc_id = document_json["doc_id"]
similar = vector_search(doc_id, k=5)

for doc in similar:
    if doc["similarity_percent"] >= 98:
        set_field_as_invalid(
            document_data, "invoice_id",
            f"Very similar to: {doc['name']} ({doc['similarity_percent']}%) - please check for a duplicate"
        )
        break
```

## Explicação Passo a Passo

1. **Obter o ID do documento atual** de `document_json`.
2. **Encontrar documentos semelhantes** com `vector_search()`, que devolve os 5 documentos mais próximos.
3. **Aplicar um limiar alto**: apenas um documento com semelhança de 98 % ou mais dispara o aviso.
4. **Mostrar o aviso** no número da fatura com o nome do documento semelhante, para que o revisor o possa abrir e comparar.

## Como funciona a pesquisa vetorial

Quando um documento é indexado, o seu texto é convertido numa impressão digital numérica. `vector_search()` devolve os documentos cuja impressão digital é mais próxima, ou seja, documentos com conteúdo semelhante mesmo que as palavras exatas difiram. A semelhança é mostrada em percentagem.

## Funções Utilizadas

- [vector\_search()](../fulltext-search-functions.md#vector\_search) — Encontrar documentos semanticamente semelhantes
- [set\_field\_as\_invalid()](../field-functions.md#set\_field\_as\_invalid) — Mostrar uma mensagem de validação

# Mapa de Números de Itens do Fornecedor - Documentação do Administrador

## Visão Geral

O **Mapa de Números de Itens do Fornecedor** é uma tabela das atribuições entre os seus números de itens internos e os números de itens que um fornecedor utiliza para o mesmo produto. O DocBits usa estas atribuições durante a correspondência de ordens de compra, para que uma linha de fatura que traga o número de item do fornecedor possa ser correspondida à linha da ordem de compra que traz o seu número de item. Como administrador, pode rever a tabela e eliminar atribuições incorretas.

## Onde encontrar

Vá a **Configurações → Processamento de documentos → Tipos de documentos**, selecione o ícone de engrenagem (**Mais configurações**) no cartão do tipo de documento e desloque-se até ao cartão **Mapa de Números de Itens do Fornecedor**, no fim da página, abaixo das configurações de Ordem de compra.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-pt.png" alt="Mapa de Números de Itens do Fornecedor sem registros"><figcaption><p>Pesquise por coluna para conferir a relação entre o número interno do item e o número usado pelo fornecedor. Neste exemplo, a tabela está vazia.</p></figcaption></figure>

## A tabela

| Coluna | Significado |
| --- | --- |
| **ID do Fornecedor** | Identificador do fornecedor. |
| **Número do Item** | O seu número de item interno. |
| **Número do Item do Fornecedor** | O número de item que o fornecedor utiliza para o mesmo produto. |
| **Ação** | Eliminar a atribuição (ícone do caixote do lixo). |

Utilize o campo de pesquisa acima da tabela (**Pesquisar por coluna**) para encontrar uma entrada por ID do fornecedor, número do item ou número do item do fornecedor.

## Eliminar uma atribuição incorreta

1. Encontre a entrada com o campo de pesquisa.
2. Clique no ícone do caixote do lixo na coluna **Ação**.
3. Confirme a mensagem.

A tabela não pode ser editada diretamente. Elimine uma atribuição quando estiver errada, porque uma atribuição incorreta pode levar a que linhas sejam correspondidas ao item errado. Reveja a tabela depois de um fornecedor alterar a sua numeração de itens.

{% hint style="warning" %}
Eliminar uma entrada não pode ser desfeito a partir desta tabela. Verifique o ID do fornecedor e os dois números de item antes de confirmar.
{% endhint %}

**Guias relacionados** · [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md) · [Definir a referência de tolerâncias e comparação PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)

# Detalhes da ordem de compra

Já recebeu toda a mercadoria? Compare a quantidade encomendada com a quantidade recebida em cada linha. Se encontrar uma diferença, confira os valores na pré-visualização do documento original.

## Abrir uma ordem de compra

1. Abra o painel de ordens de compra no menu principal.
2. Pesquise pelo número da ordem de compra ou utilize os filtros para restringir a lista.
3. Na linha pretendida, selecione a ação que permite ver a ordem. Procure o ícone de olho ou a coluna de ações.

Antes de comparar as linhas, confirme o número da ordem de compra no título.

<figure><img src="../../.gitbook/assets/purchase-order-detail-pt.png" alt="Detalhes da ordem de compra em português com oito campos e colunas de quantidades e preços"><figcaption><p>Os dados da ordem aparecem acima dos cabeçalhos das colunas. Os valores estão ocultos. As linhas individuais e o documento original ficam fora da imagem.</p></figcaption></figure>

## Dados da ordem de compra

| Campo | Significado |
| --- | --- |
| **Status do pedido** | Estado atual da ordem, por exemplo OPEN para uma ordem em aberto. |
| **Número do pedido de compra** | Número que identifica a ordem de compra. |
| **Data do pedido** | Data em que a encomenda foi efetuada. |
| **Data de entrega solicitada** | Data pedida para a entrega da mercadoria. |
| **Montante total** | Valor de toda a ordem de compra. |
| **Nome do destinatário do envio** | Quem recebe a mercadoria. |
| **Armazém** | Armazém para o qual se encomendou a mercadoria. |
| **Geocodificação** | Código de localização do armazém. |

## Conferir as linhas

Cada linha corresponde a um item da ordem de compra. Uma marca de verificação verde junto à quantidade recebida indica que já recebeu a totalidade da quantidade encomendada nessa linha.

| Coluna | Significado |
| --- | --- |
| **Status** | Estado da linha, por exemplo OPEN. |
| **Número da linha** | Número da linha na ordem de compra. |
| **ID do item** | Referência interna do artigo. |
| **ID do item do fornecedor** | Referência do artigo utilizada pelo fornecedor. |
| **Descrição** | Nome do produto ou serviço. |
| **Quantidade** | Número de unidades encomendadas. |
| **Quantidade recebida** | Número de unidades já recebidas. |
| **Preço unitário** | Preço de cada unidade. |
| **Montante total** | Valor desta linha. |

### Encargos por linha

Quando uma parte dos custos de transporte ou de processamento é atribuída a uma linha, aparece um ícone de encargos na primeira coluna. Selecione-o para mostrar ou ocultar a tabela com o identificador, o montante e o tipo de encargo, bem como o número da ordem de compra associada. Se a linha não tiver encargos, o ícone não aparece.

O DocBits extrai os encargos do documento da ordem de compra. Para os comparar com a fatura, consulte [Ferramentas de correspondência de ordens de compra](purchase-order-matching/purchase-order-matching-tools.md) e [Comparar o total dos encargos](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Pré-visualização do documento

Compare os dados extraídos com o PDF da ordem de compra original. Se a pré-visualização não estiver ao lado dos dados da ordem, desloque a página para baixo até passar a última linha.

## Ordem de compra não encontrada

Se o número no endereço da página não corresponder a nenhuma ordem de compra da sua organização, o DocBits indica que não encontrou dados. Volte ao [painel de ordens de compra](purchase-order-dashboard.md) e abra a ordem a partir da lista.

## Guias relacionados

- [Painel de ordens de compra](purchase-order-dashboard.md) para pesquisar e filtrar ordens
- [Correspondência de ordens de compra](purchase-order-matching/README.md) para comparar uma fatura com uma ordem de compra

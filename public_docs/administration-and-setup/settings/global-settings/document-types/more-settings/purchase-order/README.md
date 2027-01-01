# Ordem de compra

Na seção **Ordem de compra**, defina como o DocBits associa cada tipo de documento às ordens de compra.

Para encontrar, por exemplo, as configurações de uma fatura:

1. Abra **Configurações → Tipos de documentos**.
2. No cartão **Fatura**, selecione a engrenagem **Mais configurações** no canto superior direito.
3. Expanda **Ordem de compra** para consultar as opções de correspondência e validação.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-pt.png" alt="Cartão “Fatura” com a engrenagem “Mais configurações” no canto superior direito" width="800"><figcaption><p>A engrenagem abre as configurações desse tipo de documento.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-pt.png" alt="Seção “Ordem de compra” recolhida com o subtítulo “Conciliação e Validação de Pedidos de Compra”" width="800"><figcaption><p>Selecione “Ordem de compra” para ver as opções de correspondência.</p></figcaption></figure>

Comece pelas regras de correspondência e pelas tolerâncias e depois ajuste o comportamento em torno da correspondência e da exportação:

* [Regras de Correspondência de Pedido de Compra](purchase-order-matching-rules.md) e [Configurações de tolerância de pedido de compra / Tolerância adicional de pedido de compra](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) definem como as linhas de fatura e de pedido são comparadas.
* [Opções de Auto Match & Export](auto-match-and-export-options.md), [Exportar linhas de PO não correspondidas](export-not-matched-po-lines.md) e [Exportação Alternativa](alternate-export.md) cobrem o que acontece depois de uma correspondência.
* [Quantidade exportada na unidade de medida base](export-quantity-in-base-unit-of-measure.md) converte a quantidade e o preço unitário exportados para a unidade de medida base, para a exportação para o Infor ERP / SAP.
* [Tabela de PO no Construtor de Layout](po-table-in-layout-builder.md), [Status da linha de PO consumida](consumed-po-line-status.md) e [Calcular preço unitário do PO](calculate-po-unit-price.md) alteram o que os usuários veem na vista de correspondência.
* [Verificação automática de atualizações de PO](auto-check-for-po-updates.md), [Estados de desativação de pedidos de compra](purchase-order-disable-statuses.md) e [Atualizar Status do Pedido de Compra do Documento](update-document-purchase-order-status.md) controlam como os dados e os status da ordem de compra permanecem atualizados.
* [Mapa de Números de Itens do Fornecedor - Documentação do Administrador](supplier-item-number-map-admin-documentation.md) e a página geral [Ordem de compra](purchase-order.md) trazem mais contexto.

As configurações podem afetar documentos em produção. Verifique as alterações com um documento de teste antes de salvá-las em produção.

Esta visão geral mostra onde encontrar as configurações. Ela não verifica uma correspondência de PO nem uma exportação concluídas.

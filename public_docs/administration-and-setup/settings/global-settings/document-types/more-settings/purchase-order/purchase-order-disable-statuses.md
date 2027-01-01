# Estados de desativação de pedidos de compra

## **Visão Geral**

A definição **Status de desativação de PO** especifica quais status de linhas de ordem de compra (PO) são excluídos da correspondência. Uma linha com um status desativado é apresentada riscada no ecrã de correspondência e não pode ser arrastada para uma correspondência. Utilize-a para impedir que faturas sejam correspondidas a linhas que o seu processo trata como encerradas, por exemplo linhas canceladas ou eliminadas.

A seleção é feita por tipo de documento. Por predefinição nenhum status está selecionado, pelo que todas as linhas podem ser correspondidas.

## **Passos de Ativação**

1. Abra **Configurações → Tipos de documentos**.
2. No cartão **Fatura**, selecione a engrenagem **Mais configurações** no canto superior direito.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-pt.png" alt="Cartão “Fatura” com a engrenagem “Mais configurações” no canto superior direito" width="800"><figcaption><p>A engrenagem abre as configurações desse tipo de documento.</p></figcaption></figure>

3. Abra o acordeão **Ordem de compra** e localize **Status de desativação de PO**.

<figure><img src="../../../../../../.gitbook/assets/doc-type-field-0101-pt.png" alt="Campo “Status de desativação de PO” com o botão “Aplicar”" width="800"><figcaption><p>Selecione os status que deseja excluir da correspondência.</p></figcaption></figure>

### **Como Identificar um Pedido de Compra Desativado**

No [ecrã de correspondência de ordens de compra](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), uma linha cujo status está desativado aparece riscada e não pode ser arrastada para uma correspondência. Se uma linha não puder ser correspondida, compare o seu status com a lista de status desativados do tipo de documento.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Linha de ordem de compra cancelada apresentada riscada"><figcaption><p>Uma linha de ordem de compra com o status Cancelado é apresentada riscada e não pode ser correspondida. Identificadores e números estão ocultados.</p></figcaption></figure>

### **Como configurá-lo**

1. Clique no campo **Status de desativação de PO** para abrir os status disponíveis.
2. Marque as caixas dos status que o seu processo exclui da correspondência. Desmarque uma caixa para remover esse status da seleção.

<figure><img src="../../../../../../.gitbook/assets/doc-type-options-0101-pt.png" alt="Lista “Status de desativação de PO” com onze status e nenhuma caixa marcada" width="290"><figcaption><p>Marque apenas os status a excluir e confirme com “Aplicar”.</p></figcaption></figure>

3. Clique em **Aplicar** para guardar a seleção para este tipo de documento. Abrir o menu suspenso, por si só, não guarda uma alteração.

**Status disponíveis**

Os status das linhas vêm do ERP. Em geral, exclua “Cancelado”, “Excluído” e “Fechado” se essas linhas já não puderem ser faturadas. Mantenha “Aberto” e “Parcialmente recebido” disponíveis para correspondência. A opção “Segurar” indica que a linha está em espera (Hold).

* Cancelado
* Excluído
* Faturado
* Aberto
* Parcialmente faturado
* Parcialmente recebido
* Recebido
* Rejeitado
* Não aprovado
* Segurar
* Fechado

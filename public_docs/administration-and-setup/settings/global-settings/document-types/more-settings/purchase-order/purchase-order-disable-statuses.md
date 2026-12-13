# Estados de desativação de pedidos de compra

## **Visão Geral**

A definição **Statuses de Desativação de PO** especifica quais status de linhas de ordem de compra (PO) são excluídos da correspondência. Uma linha com um status desativado é apresentada riscada no ecrã de correspondência e não pode ser arrastada para uma correspondência. Utilize-a para impedir que faturas sejam correspondidas a linhas que o seu processo trata como encerradas, por exemplo linhas canceladas ou eliminadas.

A seleção é feita por tipo de documento. Por predefinição nenhum status está selecionado, pelo que todas as linhas podem ser correspondidas.

## **Passos de Ativação**

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. Localize o tipo de documento que deseja configurar. O exemplo abaixo utiliza **Fatura**. Abra o botão de engrenagem (**Mais configurações**).

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-invoice-card-native-en-20261102.png" alt="Cartão do tipo de documento Fatura com a engrenagem Mais configurações"><figcaption><p><em>Imagem · inglês</em> — O cartão Fatura e a sua engrenagem Mais configurações.</p></figcaption></figure>

3. Abra o acordeão **Ordem de compra** e localize **Statuses de Desativação de PO**.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-field-native-en-20261102.png" alt="Campo Statuses de Desativação de PO com a seta do menu suspenso e o botão Aplicar"><figcaption><p><em>Imagem · inglês</em> — O campo Statuses de Desativação de PO e o seu botão Aplicar. Nenhum status está selecionado por predefinição.</p></figcaption></figure>

### **Como Identificar um Pedido de Compra Desativado**

No [ecrã de correspondência de ordens de compra](../../../../../../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md), uma linha cujo status está desativado aparece riscada e não pode ser arrastada para uma correspondência. Se uma linha não puder ser correspondida, compare o seu status com a lista de status desativados do tipo de documento.

<figure><img src="../../../../../../.gitbook/assets/po-disabled-row-historical-strike-strokes-masked-20261102.png" alt="Linha de ordem de compra cancelada apresentada riscada"><figcaption><p>Uma linha de ordem de compra com o status Cancelado é apresentada riscada e não pode ser correspondida. Identificadores e números estão ocultados.</p></figcaption></figure>

### **Como configurá-lo**

1. Clique no campo **Statuses de Desativação de PO** para abrir os status disponíveis.
2. Marque as caixas dos status que o seu processo exclui da correspondência. Desmarque uma caixa para remover esse status da seleção.

<figure><img src="../../../../../../.gitbook/assets/po-disable-statuses-options-native-en-20261102.png" alt="Menu suspenso Statuses de Desativação de PO com as onze caixas de status e o botão Aplicar"><figcaption><p><em>Imagem · inglês</em> — Os status disponíveis, cada um com uma caixa, e o botão Aplicar.</p></figcaption></figure>

3. Clique em **Aplicar** para guardar a seleção para este tipo de documento. Abrir o menu suspenso, por si só, não guarda uma alteração.

**Statuses Disponíveis**

Estes são os status da linha da ordem de compra, tal como entregues pelo seu ERP. Normalmente desativam-se os status que significam que a encomenda já não pode ser faturada, como Cancelado, Excluído ou Fechado. Status como Aberto ou Parcialmente Recebido costumam ficar ativados, porque as faturas são correspondidas com eles.

* Cancelado
* Excluído
* Faturado
* Aberto
* Parcialmente Faturado
* Parcialmente Recebido
* Recebido
* Rejeitado
* Não Aprovado
* Hold
* Fechado

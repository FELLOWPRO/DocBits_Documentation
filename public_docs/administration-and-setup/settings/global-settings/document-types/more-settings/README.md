# Mais Configurações

## Visão Geral

**Mais configurações** reúne as opções que pertencem a um tipo de documento, por exemplo a Fatura. Uma configuração que você ativa aqui se aplica somente a esse tipo de documento. A página é composta por cartões recolhíveis, um por tema. Abra um cartão para ver as configurações dele.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-pt.png" alt="A página Mais configurações do tipo de documento Fatura com onze cartões recolhidos, de Ordem de compra a Detecção de duplicatas"><figcaption><p>Os cartões da página Mais configurações, todos recolhidos.</p></figcaption></figure>

## Como Acessar

1. Navegue até **Configurações** → **Processamento de documentos** → **Tipos de documentos**.
2. No cartão do tipo de documento, selecione o **ícone de engrenagem** (**Mais configurações**).

O caminho de navegação no topo da página mostra o percurso até **Mais configurações**. Os cartões exibidos dependem do tipo de documento: **Verificação de impostos Vertex** e **Validação de faturas eletrônicas** aparecem apenas para a Fatura, **Validação do valor total** para Fatura, Confirmação de pedido, Nota de crédito e Pedidos de clientes, e os interruptores adicionais de **Detecção de duplicatas** apenas para a Fatura. Os links **Gerenciar regras de validação** e **Gerenciar regras de transformação** só aparecem enquanto o respectivo interruptor está ativado. O Assistente de Configurações, à direita da página, explica as configurações do cartão aberto.

| Cartão | O que você define ali |
| ------ | --------------------- |
| Ordem de compra | Correspondência de PO, tolerâncias, exportação de linhas de PO, números de item do fornecedor |
| Gerenciar layouts | Interruptor para a visão geral do Gerenciar layouts |
| Regras de Validação Personalizadas | Suas próprias regras de validação para este tipo de documento |
| Regras de Transformação | Regras que leem um valor, alteram-no em etapas e o gravam de volta |
| Aprovação e Rejeição | Fluxo de aprovação e os formulários em revisão e de rejeição |
| [Verificação de impostos Vertex](vertex-tax-verification.md) | Desenhar o formulário da verificação de impostos Vertex |
| Validação de faturas eletrônicas | Validação de faturas XRechnung, ZUGFeRD e Factur-X |
| Extração de tabela | Ignorar a validação de tabelas extraídas |
| [Validação do valor total](total-amount-validation.md) | Tolerância para a verificação do valor total |
| Configurações de exportação | Várias configurações de exportação, formato PDF, exportação alternativa |
| Detecção de duplicatas | Detectar e bloquear documentos duplicados |

## Ordem de compra

O cartão **Ordem de compra** (**Conciliação e Validação de Pedidos de Compra**) controla como os documentos deste tipo são correspondidos aos pedidos de compra.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-pt.png" alt="O cartão Ordem de compra aberto, com seus interruptores, a configuração de tolerância PO e o Mapa de Números de Itens do Fornecedor"><figcaption><p>O cartão Ordem de compra com suas opções.</p></figcaption></figure>

* [**Ordem de compra**](purchase-order/purchase-order.md): Alterna se o documento é processado na tela de Correspondência de Ordem de Compra. Você também pode especificar em qual quantidade a correspondência se baseia.
* [**PO corresponde ao lado do servidor**](purchase-order/purchase-order-matching-rules.md): Faz a correspondência com o conjunto de regras configurável. **Configurar regras de correspondência de pedidos de compra** abre a [página de regras](purchase-order/purchase-order-matching-rules.md).
* [**Tabela PO no construtor de layout**](purchase-order/po-table-in-layout-builder.md): Permite a inclusão de tabelas de ordem de compra no construtor de layout para layouts de documentos personalizados.
* [**Verificação automática de atualizações de PO**](purchase-order/auto-check-for-po-updates.md): Mostra um indicador visual na tela de Correspondência de Ordem de Compra quando um pedido de compra foi atualizado, solicitando que os usuários atualizem.
* **Atualização automática de dados do pedido de compra**: Atualiza os dados do PO automaticamente quando novos dados estão disponíveis. Este interruptor pertence a **Verificação automática de atualizações de PO**.
* [**Status da linha de PO consumida**](purchase-order/consumed-po-line-status.md): Aplica codificação de cores às linhas do pedido de compra na tela de correspondência.
* [**Calcular preço unitário do pedido de compra**](purchase-order/calculate-po-unit-price.md): Calcula o preço unitário do PO usando o valor líquido e a quantidade, em vez de extraí-lo.
* [**Apenas linhas de PO correspondíveis**](purchase-order/purchase-order.md): Carrega apenas as linhas do pedido de compra que ainda podem ser correspondidas. Os usuários podem mostrar todas as linhas na tela de correspondência de PO. O interruptor aparece quando **Ordem de compra** e **PO corresponde ao lado do servidor** estão ativados e não tem efeito enquanto **Exportar linhas de ordem de compra não correspondentes** ou **Permitir pré-pagamento antes do recebimento de mercadorias** estiver ativado, porque ambos precisam de todas as linhas do pedido de compra.
* [**Permitir pré-pagamento antes do recebimento de mercadorias**](purchase-order/purchase-order.md#pagamento-antecipado-antes-da-receção-de-mercadorias): Corresponde uma fatura à quantidade pedida em vez da quantidade recebida. Aparece apenas para a Fatura, com **Ordem de compra** ativado e a quantidade correspondida **Quantidade recebida**.
* [**Exportar quantidade na unidade de medida base**](purchase-order/export-quantity-in-base-unit-of-measure.md): Converte a quantidade exportada e o preço unitário das linhas correspondidas para a unidade de medida base da linha do pedido de compra.
* [**Exportar linhas de ordem de compra não correspondentes**](purchase-order/export-not-matched-po-lines.md): Quando desativado, somente as linhas correspondidas são exportadas. Quando ativado, todas as linhas do pedido de compra são exportadas, mesmo que não estejam correspondidas.
* **Ignorar linhas já correspondidas**: Pula as linhas que já foram correspondidas durante um novo processo de correspondência.
* [**Atualizar status do pedido de compra do documento**](purchase-order/update-document-purchase-order-status.md): Atualiza a coluna Status do PO no painel sempre que o status do pedido de compra muda.
* [**Permitir exportação automática para linhas de PO não correspondentes**, **A correspondência automática e a exportação ficam visíveis para** e **Use o valor líquido das linhas para o total correspondente visível para**](purchase-order/auto-match-and-export-options.md): Definem quem vê os atalhos de Auto Match & Export e quais documentos podem ser exportados automaticamente.

### Veja as regras de correspondência como um diagrama

O DocBits pode desenhar o conjunto de regras de correspondência de PO ativo como um fluxograma, para que você veja em que ordem as regras são tentadas e onde a correspondência termina. Ative **PO corresponde ao lado do servidor**, clique em **Configurar regras de correspondência de pedidos de compra** e depois em **Conjunto de regras como um diagrama**. O gráfico, as suas etapas e um exemplo prático estão descritos na página [Purchase Order Matching Rules](purchase-order/purchase-order-matching-rules.md#conjunto-de-regras-como-um-diagrama). Para o caminho que um único documento percorreu, veja [Touchless Intelligence: diagnóstico de PO Matching](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Configuração de tolerância PO

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-pt.png" alt="O bloco Configuração de tolerância PO com tolerância de quantidade e de preço unitário"><figcaption><p>Tolerância para quantidade e preço unitário.</p></figcaption></figure>

A [**Configuração de tolerância PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) é um interruptor. Quando está ativado, você pode definir níveis de tolerância para quantidade e preço unitário, para que pequenas discrepâncias não sejam marcadas como incompatibilidades. Para cada valor, você escolhe a quantidade e a unidade: um **Valor** absoluto ou uma percentagem (**%**). Uma percentagem tem de estar entre 1 e 100. O bloco também contém a [**Configuração de tolerância PO adicional**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#configuracao-para-configurar-configuracoes-adicionais-de-tolerancia-de-pedido-de-compra) para frete, encargos e impostos, e os [**Status de desativação de PO**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Quando o interruptor **Configuração de tolerância PO** está ativado, as tolerâncias de preço unitário e de quantidade vêm destas configurações do tipo de documento e não do conjunto de regras. O diagrama de regras na [página de regras de correspondência de PO](purchase-order/purchase-order-matching-rules.md) mostra uma nota quando este é o caso.
{% endhint %}

### Mapa de Números de Itens do Fornecedor

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-pt.png" alt="A tabela do Mapa de Números de Itens do Fornecedor"><figcaption><p>O Mapa de Números de Itens do Fornecedor.</p></figcaption></figure>

O [**Mapa de Números de Itens do Fornecedor**](purchase-order/supplier-item-number-map-admin-documentation.md) mapeia os números de item do fornecedor para os seus números de item internos, para que as linhas sejam correspondidas mesmo quando o fornecedor usa números próprios. Pesquise por coluna para encontrar uma entrada.

## Gerenciar layouts, Regras de Validação Personalizadas e Regras de Transformação

Três cartões ficam logo abaixo do cartão Ordem de compra:

* **Gerenciar layouts** ativa a visão geral do Gerenciar layouts para este tipo de documento. Veja o [Layout Manager](../layout-manager/README.md).
* **Regras de Validação Personalizadas** ativa suas próprias regras de validação. **Gerenciar regras de validação** as abre. Veja [Regras de Validação Personalizadas](../custom-validation-rules.md).
* **Regras de Transformação** ativa as regras de transformação. **Gerenciar regras de transformação** as abre. Veja [Regras de Transformação](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-pt.png" alt="Os cartões Gerenciar layouts, Regras de Validação Personalizadas e Regras de Transformação"><figcaption><p>Os três cartões com seus interruptores.</p></figcaption></figure>

## Aprovação e Rejeição

O cartão **Aprovação e Rejeição** contém o fluxo de aprovação e os formulários que os usuários veem ao revisar ou rejeitar um documento.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-pt.png" alt="O cartão Aprovação e Rejeição aberto, com os interruptores do fluxo de aprovação"><figcaption><p>O cartão Aprovação &#x26; Rejeição.</p></figcaption></figure>

* **Aprovar antes de exportar**: Os documentos precisam ser aprovados antes de poderem ser exportados; até lá, aguardam um revisor. **Formulário de Aprovação de Design** abre o **Construtor de layout** para a tela de aprovação. Certifique-se de que existem revisores e permissões antes de ativá-lo.
* **Aprovar antes da exportação V2**: Ativa a Aprovação V2, que suporta campos dinâmicos no lugar de campos estáticos. Aparece apenas enquanto **Aprovar antes de exportar** está ativado.
* **Segunda Aprovação**: Adiciona uma camada adicional de aprovação.
* [**Selo de aprovação**](approval/approval-stamp.md): Adiciona um selo ao documento quando ele é aprovado.
* [**Histórico de aprovação**](approval/approval-history.md): Mostra o histórico de aprovação na tela de aprovação e na validação de campos.
* **Design em forma de revisão**: Configura o layout do formulário de revisão com o **Construtor de layout**.
* **Formulário de rejeição de design**: Configura o layout do formulário de rejeição com o **Construtor de layout**.

Para o **Construtor de layout**, veja o [Layout Manager](../layout-manager/README.md).

## Verificação de impostos Vertex

O cartão **Verificação de impostos Vertex** contém **Verificação de impostos do Design Vertex**. Ele abre o Construtor de layout para o formulário que os usuários veem quando o DocBits compara o imposto do fornecedor com o imposto calculado pela Vertex. O interruptor **Integração de Impostos Vertex** está em **Settings → Third-party integrations → Vertex Tax** (o cartão **Integração de Impostos Vertex** em **Configurações → Módulo → Ordem e Finanças** apenas tem um link para lá). Veja [Verificação de impostos Vertex](vertex-tax-verification.md) para a integração, o gatilho **Antes da exportação** ou **Antes da aprovação**, a tolerância e a tela de resultado da verificação.

## Validação de faturas eletrônicas

O cartão **Validação de faturas eletrônicas** ativa a validação das faturas eletrônicas recebidas e permite decidir se o fornecedor é notificado quando uma fatura é rejeitada. Use-o quando receber faturas eletrônicas e quiser que as inválidas sejam detectadas na chegada; notificar o fornecedor é opcional, por isso verifique se os seus fornecedores devem receber essas mensagens antes de ativá-lo. Veja [Validação de faturas eletrônicas](../../../document-processing/e-documents/validation-rules/).

## Extração de tabela

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-pt.png" alt="O cartão Extração de tabela"><figcaption><p>O cartão Extração de tabela.</p></figcaption></figure>

* **Pular validação de tabela**: Ignora a validação padrão dos dados de tabela. Com o interruptor ativado, a tabela continua a ser verificada, mas o resultado é sempre tratado como válido, de modo que as linhas de tabela extraídas nunca são indicadas como inválidas. O DocBits não fica mais rápido por causa disso. Ignorar a validação reduz a proteção contra linhas extraídas incorretamente, por isso use-a apenas em tipos de documentos cujo conteúdo de tabela é verificado noutro lugar.

## Validação do valor total

O cartão **Validação do valor total** define o rigor com que o valor total calculado de um documento é comparado com o extraído: uma correspondência exata ou uma tolerância como valor ou percentagem. O cartão é exibido para Fatura, Confirmação de pedido, Nota de crédito e Pedidos de clientes. Veja [Validação do valor total](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-pt.png" alt="O cartão Validação do valor total aberto, com o interruptor de tolerância, Diferença máxima e Unidade"><figcaption><p>O cartão Validação do valor total.</p></figcaption></figure>

## Configurações de exportação

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-pt.png" alt="O cartão Configurações de exportação aberto, com Exportação múltipla e Exportar em formato PDF"><figcaption><p>O cartão Configurações de exportação.</p></figcaption></figure>

* **Exportação múltipla**: Permite mais de uma configuração de exportação para o tipo de documento. Está desativado por padrão; sem ele, uma segunda configuração de exportação para o mesmo tipo de documento é recusada. Use-o de forma deliberada: várias configurações que exportam para o mesmo ERP podem criar lançamentos duplicados.
* **Exportar em formato PDF**: **Formato de arquivo de exportação** define o formato PDF usado quando os documentos são exportados, por exemplo **Documento original**.
* [**Exportação Alternativa**](purchase-order/alternate-export.md): Configura uma exportação alternativa para um status de documento escolhido. Escolha o **Status** e a **Configuração de exportação** que é executada para ele e, em seguida, ative a configuração.

## Detecção de duplicatas

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-pt.png" alt="O cartão Detecção de duplicatas"><figcaption><p>O cartão Detecção de duplicatas.</p></figcaption></figure>

O cartão contém **Detecção de documentos duplicados** com os campos que decidem o que conta como duplicata e o intervalo em que os documentos são comparados, além das opções **Detecção de faturas duplicadas**, **Exportação de documentos duplicados em bloco** e **Ignorar linha livre de impostos**. As três têm um rótulo **Recomendado**. **Ignorar linha livre de impostos** está ativada por padrão. Veja [Detecção de duplicatas](duplicate-document-handling.md) para saber como um documento sinalizado é tratado.

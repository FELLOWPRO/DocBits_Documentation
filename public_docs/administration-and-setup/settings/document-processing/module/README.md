# Módulos

<figure><img src="../../../../.gitbook/assets/site-extra-modules-order-finance-pt.png" alt="Módulos de ordens e finanças no estado de configuração existente."><figcaption><p>Módulos de ordens e finanças no estado de configuração existente.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/site-extra-modules-document-integration-pt.png" alt="Módulos de integração de documentos: scripts, digitalização, códigos de barras e dados mestre personalizados. A etiqueta Select do seletor de códigos de barras mantém-se em inglês na versão ilustrada."><figcaption><p>Módulos de integração de documentos: scripts, digitalização, códigos de barras e dados mestre personalizados. A etiqueta Select do seletor de códigos de barras mantém-se em inglês na versão ilustrada.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/module-dashboards-card-en-20261109.png" alt="O cartão Dashboards de Settings → Document Processing → Module → Dashboards &amp; Analytics: Advance Shipment Dashboard, Invoice Dashboard com o seu Invoice Date Limit, Fact Sheet PDF, Invoice Document, Full text search, Analytics dashboard, Change log e os interruptores de Touchless Intelligence e, abaixo do último interruptor, os quatro campos do relatório Touchless."><figcaption><p>O cartão Dashboards com os interruptores e os campos do relatório Touchless.</p></figcaption></figure>

Os módulos são funcionalidades opcionais que a sua organização liga ou desliga. Ligar um módulo disponibiliza a sua função aos usuários; alguns módulos também exigem configuração adicional ou uma assinatura adicional, conforme indicado abaixo.

Abra-os em **Settings → Document Processing → Module** (grupo **Document Processing** da barra lateral). Os módulos estão distribuídos por três páginas: **Order & Finance**, **Dashboards & Analytics** e **Document Integration**. Quando um módulo tem um guia próprio, este está ligado nas tabelas.

## Pedido de compra

Configurações de PO Matching e validação.

| Configuração | Descrição |
|---------|-------------|
| **Auto Export if PO matched 100%** | Exporta o documento automaticamente quando o PO Matching atinge 100%. Consulte [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). |
| **PO Dashboard** | Ativa o painel de pedidos de compra. Inclui o campo **PO Date Limit** para restringir os dados de pedidos de compra por data. |
| **PO Shipment Order** | Ativa o processamento de ordens de remessa vinculadas a pedidos de compra. Consulte [PO Shipment Order](po-shipment-order-setting.md). |
| **Shipment Order Dashboard** | Ativa um painel dedicado para ordens de remessa. |

## Contabilidade automática

| Configuração | Descrição |
|---------|-------------|
| **Auto Accounting** | Ativa a contabilização automática de documentos. Selecione o tipo de ERP (por exemplo, Infor ERP / SAP ou M3). |

## Painéis

| Configuração | Descrição |
|---------|-------------|
| **Advance Shipment Dashboard** | Painel para monitorar atividades de remessa antecipada. |
| **Invoice Dashboard** | Painel para monitoramento e análise de faturas. Com o interruptor ligado, **Invoice Date Limit** limita as faturas que o painel carrega às que são dessa data em diante. |
| **Full Text Search** | Ativa a pesquisa de texto completo em todos os documentos. Consulte [Fulltext Search](fulltext-search.md). |
| **Analytics Dashboard** | Ativa o painel de visão geral de análises e o seu relatório Touchless Intelligence. |
| **Change log** | Ativa o Change Log. |
| **Touchless Intelligence** | Ativa o relatório Touchless Intelligence. Os valores de meta e de custo do relatório são definidos nos campos abaixo do interruptor. |

### Configurações do relatório Touchless

O relatório Touchless mostra quantos documentos passaram sem uma intervenção de processamento e quanto custa uma intervenção. Precisa de dois grupos de valores: a meta com que mede e a visão de custos. Ambos são configurações da organização.

Os quatro campos abaixo do interruptor **Touchless Intelligence** são mostrados enquanto **Analytics dashboard** está ligado. Deixe um campo vazio para usar o padrão mostrado no seu texto de exemplo (placeholder): 70 %, 6 min, 40 por hora, EUR. O DocBits guarda um campo assim que sai dele e não guarda um valor que não consiga usar.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="O interruptor Touchless Intelligence do cartão Dashboards com a indicação “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” e os campos Touchless target (pure rate) com um sinal de percentagem, Minutes per AP intervention com o sufixo min, Cost per AP hour e Currency (ISO code)."><figcaption><p>Os campos do relatório Touchless aparecem abaixo do interruptor Touchless Intelligence.</p></figcaption></figure>

| Configuração | Padrão | O que controla |
|---------|---------|------------------|
| **Touchless target (pure rate)** | 70 % | A parcela de documentos que deve passar sem uma intervenção de processamento. O relatório a usa como marca da meta no gráfico de taxa. |
| **Minutes per AP intervention** | 6 min | O tempo que um funcionário de AP precisa para corrigir e liberar um documento. |
| **Cost per AP hour** | 40 | O custo de uma hora de trabalho de AP na moeda abaixo. |
| **Currency (ISO code)** | EUR | A moeda da visão de custos, como um código ISO 4217 de três letras, por exemplo `EUR`, `CHF` ou `USD`. O DocBits armazena o código em maiúsculas e rejeita um valor que não seja um código de moeda. |

O relatório e o seu cálculo estão descritos no [guia do Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Database Access

| Configuração | Descrição |
|---------|-------------|
| **DB Access** | Ativa o acesso direto ao banco de dados para a organização. Consulte [Acesso direto ao banco de dados](how-to-create-database-access-for-a-specific-organization-user/README.md). |

## AI Dashboard

Estes interruptores estão agrupados na seção **AI Dashboard** da página **Settings → Document Processing → Module → Dashboards & Analytics**. **AI Document Warehouse** exige uma assinatura do Clickhouse; **Clickhouse Direct Access** e **Supplier Statistics** só aparecem depois de **AI Document Warehouse** ser ligado.

| Configuração | Descrição |
|---------|-------------|
| **AI Document Warehouse** | Análises do depósito de documentos com tecnologia de IA. |
| **Clickhouse Direct Access** | Ativa o acesso direto ao banco de dados Clickhouse. |
| **Supplier Statistics** | Ativa estatísticas e relatórios por fornecedor. Consulte o guia do usuário [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Expedição e fornecedores

| Configuração | Descrição |
|---------|-------------|
| **Supplier Portal** | Ativa o portal do fornecedor para colaboração com fornecedores. |

## Document Type

| Configuração | Descrição |
|---------|-------------|
| **Workflow Builder** | Crie e personalize workflows de processamento de documentos. |
| **Annotation Mode** | Permite que os usuários anotem documentos na tela de validação. Consulte [Annotation Mode](annotation-mode.md). |
| **Show Report** | Ativa a geração de relatórios para documentos. |
| **Inbound Emails** | Ativa o tratamento de e-mails de entrada por tipo de documento. Consulte [Inbound Emails](inbound-emails.md). |
| **Models & Labels** | Gerencie modelos de IA e rótulos para o reconhecimento de documentos. |
| **Document Script** | Ativa scripts personalizados para o processamento de documentos. |
| **Document Scan** | Ativa a funcionalidade de digitalização de documentos. Consulte [Doc Scan](doc-scan.md). |
| **Bar-Code/QR Code Extraction** | Extrai dados de código de barras/QR code dos documentos. Selecione os tipos de código compatíveis. Consulte [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Custom Master Data** | Ativa campos personalizados de dados mestres. |
| **Tasks & Notifications** | Ativa os recursos de gerenciamento de tarefas e de notificações. Inclui a opção **Dashboard Tasks Count**. Consulte [Tasks & Notifications](tasks-and-notifications.md). |
| **DocBits Operator** | Ativa o recurso de automação de navegador DocBits Operator. |
| **DocNet** | Ativa a rede de documentos DocNet. |
| **IDM ACL Updater** | Atualiza as listas de controle de acesso do Infor Document Management. Envie um arquivo ION-Mapping e configure os mapeamentos de Infor-Doctype para ACL. Consulte [IDM ACL Updater](idm-acl-updater.md). |
| **Barcode Assignment** | Ativa a atribuição de códigos de barras a documentos. Consulte [Barcode Assignment](barcode-assignment.md). |
| **Set Negative Sign For Credit Notes** | Aplica automaticamente sinais negativos aos valores de notas de crédito. Consulte [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |

## Fluxo de ligação BOD

| Configuração | Descrição |
|---------|-------------|
| **BOD Connection Stream** | Ativa a integração de BOD (Business Object Document). Mostra o **Stream Name** usado na conexão. |

## Analytics

| Configuração | Descrição |
|---------|-------------|
| **Use PostgreSQL for Quality Analytics** | Alterna entre Prometheus (em tempo real, reinicia a cada deploy) e PostgreSQL (persistente por 90 dias, análise de tendências, campos com pior desempenho). |

## Integração fiscal Vertex

| Configuração | Descrição |
|---------|-------------|
| **Vertex Tax Integration** | Ativa o cálculo de impostos do Vertex. Configure **Base URL**, **Client ID** e **Client Secret**. Use **Test Connection** para verificar. |

## Vídeo tutorial: Configurações e módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pt.mp4" %}
Visão geral das configurações e módulos no DocBits
{% endembed %}

O vídeo mostra os cinco grupos da Visão geral das configurações, a pesquisa e os atalhos, e o que as três páginas de Módulo controlam.

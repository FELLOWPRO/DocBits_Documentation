# Módulos

Os módulos são funcionalidades opcionais que a sua organização liga ou desliga. Ligar um módulo disponibiliza a sua função aos usuários; alguns módulos também exigem configuração adicional ou uma assinatura adicional, conforme indicado abaixo.

Abra-os em **Configurações → Módulo** (grupo **Processamento de documentos** da barra lateral). Os módulos estão distribuídos por três páginas: **Ordem e Finanças**, **Painéis e análises** e **Integração de Documentos**. Somente administradores podem abrir essas páginas. Quando um módulo tem um guia próprio, este está ligado nas tabelas.

{% hint style="info" %}
**As alterações são salvas imediatamente.** Cada interruptor e cada lista nessas páginas é salvo no momento em que você o altera, e aparece uma breve confirmação. Não há botão **Salvar** para a página inteira; as exceções estão indicadas nas tabelas. As configurações valem para toda a organização, não para um único tipo de documento. Use **Search Settings** para encontrar uma configuração: os cartões sem correspondência ficam esmaecidos.
{% endhint %}

Os interruptores que iniciam uma função paga (**Construtor de fluxo de trabalho**, **Digitalização de documentos**, **Operador DocBits**, **Força de trabalho de IA**, **Portal do Fornecedor** e **Fluxo de conexão BOD**) mostram primeiro um diálogo de confirmação ou de plano. O interruptor permanece desligado até você confirmar. Verifique o plano e as condições do seu contrato no diálogo.

## Ordem e Finanças

Esta página controla tudo o que envolve pedidos de compra, contabilidade e pedidos de clientes. Tem quatro cartões. **Ordem de compra** está aberto quando você chega; os demais ficam recolhidos até você clicar neles:

| Cartão | Para que serve |
|------|----------------|
| **Ordem de compra** (*Conciliação e Validação de Pedidos de Compra*) | Exportação automática após o PO Matching, os painéis de pedidos de compra e de remessa, o painel de remessa no PO Matching |
| **Contabilidade automática** | Atribuição automática de contas para faturas |
| **Integração de Impostos Vertex** | Somente um aviso: o Vertex é configurado em **Configurações → Integrações de terceiros** |
| **Entrada de Pedidos** | Pedidos de clientes por e-mail ou texto colado. Exibido somente se a sua organização tiver o AI Workforce (DocNet). Consulte [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md) |

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-pt.png" alt="A página Ordem e Finanças de Configurações → Módulo com o cartão Ordem de compra aberto e, recolhidos abaixo dele, os cartões Contabilidade automática, Integração de Impostos Vertex e Entrada de Pedidos."><figcaption><p>A página Ordem e Finanças: o cartão Ordem de compra está aberto, os outros três estão recolhidos.</p></figcaption></figure>

### Ordem de compra

Use este cartão para decidir até onde o PO Matching pode agir por conta própria e quais painéis de pedidos de compra os seus usuários veem. Todos os interruptores ficam desligados até você ligá-los.

| Configuração | Padrão | O que faz | Quem deve alterá-la |
|---------|---------|--------------|----------------------|
| **Exportação automática se o pedido de compra corresponder 100%** | Desligado | Permite que o DocBits exporte uma fatura por conta própria logo após o **Auto Match** na tela de PO Matching. Quando um usuário abre a tela de correspondência (pelo botão **PO** na tela de validação ou pelo painel), o DocBits faz a correspondência da fatura com o pedido de compra e, se a correspondência estiver completa e nada estiver pendente, exporta a fatura sem outro clique. Isso não altera a forma como os documentos são exportados durante a importação ou em workflows do DocFlow. As faturas são então exportadas sem que uma pessoa revise a correspondência; por isso, ative a opção somente quando as suas regras de correspondência forem confiáveis. Consulte [Auto Export if PO matched 100%](auto-export-if-po-matched-100.md). | Um administrador financeiro que confie nas regras de PO Matching |
| **Painel de PO** | Desligado | Adiciona o painel **Purchase Order** ao menu à esquerda. Não altera nenhum dado. | Administradores |
| **Data limite da ordem de compra** | Vazio | Aparece ao lado do interruptor **Painel de PO** enquanto ele está ligado. Os fornecedores que abrem os seus pedidos de compra no portal do fornecedor veem apenas os pedidos de compra criados depois dessa data. Clique no calendário, escolha a data e clique em **Salvar**; clique em **Fechar** para sair sem salvar. Vazio significa que todos os pedidos de compra são exibidos. Não filtra o seu próprio painel. | Administradores que trabalham com o portal do fornecedor |
| **Ordem de Remessa de PO** | Desligado | Mostra o painel **Ordem de Remessa de PO** (quantidade enviada, faturada e em aberto por item) na tela de PO Matching. Exige dados de entrega do seu ERP e não tem efeito sobre a exportação. Consulte [PO Shipment Order](po-shipment-order-setting.md). | Administradores cujo ERP fornece dados de entrada de mercadorias |
| **Painel de Pedidos de Remessa** | Desligado | Adiciona o painel **Shipment Order** ao menu à esquerda. Funciona independentemente de **Ordem de Remessa de PO**. | Administradores |

Além de **Exportação automática se o pedido de compra corresponder 100%**, cada tipo de documento tem a sua própria permissão **Auto Match and Export permission** (tipo de documento **More settings → Purchase Order**). Verifique ambas quando a exportação automática não se comportar como esperado.

<figure><img src="../../../../.gitbook/assets/modules-po-date-limit-20261207-pt.png" alt="O cartão Ordem de compra com o calendário do campo Data limite da ordem de compra aberto; a janela tem os botões Salvar e Fechar."><figcaption><p>Clicar no calendário de <strong>Data limite da ordem de compra</strong> abre um seletor de data; <strong>Salvar</strong> guarda a data, <strong>Fechar</strong> sai sem salvar.</p></figcaption></figure>

### Contabilidade automática

O Auto accounting propõe atribuições de contas e de dimensões para faturas. Ligue-o somente quando os dados mestres do seu ERP estiverem disponíveis. O ícone de informação ao lado do interruptor lembra que ele funciona apenas para **faturas**.

| Configuração | Padrão | O que faz |
|---------|---------|--------------|
| **Contabilidade automática** | Desligado | Disponibiliza a ação **Auto Accounting** nas faturas. |
| **Tipo** | LN | O seu modelo contábil, **LN** ou **M3**. Ele determina quais campos aparecem abaixo. Se o tipo nunca foi salvo, **LN** é exibido; por isso, verifique o tipo antes de ligar o Auto accounting: um tipo incorreto compromete a atribuição de contas. |
| **Contas** | Vazio | A lista de dados mestres que contém as suas contas, por exemplo *chartofaccounts*. Aparece quando o Auto accounting está ligado. |
| **Menu suspenso de intervalo de dimensões** | Vazio | A lista de dados mestres com os intervalos de dimensões. Exibido para os dois tipos; pode ser limpo com o x. |
| **Dimension List Name** (somente LN) | Vazio | A lista de dados mestres com as dimensões. |
| **Menu suspenso geral** (somente M3) | Vazio | A lista de dados mestres com as dimensões gerais. Pode ser limpa. |
| **Nome da lista de contas PO** (somente M3) | Vazio | A lista de dados mestres com as contas usadas para lançamentos baseados em PO. |
| **Limpar linhas contábeis quando os dados fiscais forem editados** | Desligado | Ligado: se uma fatura já tem linhas contábeis e um usuário altera **Net Amount**, **Tax Code** ou **Tax Country** de uma linha de imposto, o DocBits pede confirmação e depois remove as linhas contábeis, para que nenhuma linha desatualizada seja exportada. **Cancelar** mantém o valor original. Desligado: essas edições deixam as linhas inalteradas. A alteração do **Invoice Sub Type** sempre limpa as linhas. Os usuários perdem o trabalho contábil manual quando confirmam. |

As listas que você pode escolher vêm dos dados mestres que você importa em **Configurações → Pesquisar Dados Mestres**. Consulte os guias para [LN](../../../../infor-integration-and-configuration/importing-customer-master-data/ln/auto-accounting.md) e [M3](../../../../infor-integration-and-configuration/importing-customer-master-data/m3/auto-accounting.md), e o [guia de teste](../../../setup/testing/auto-accounting/README.md).

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-pt.png" alt="O cartão Contabilidade automática aberto, com o interruptor ligado, Tipo M3, as listas Contas, Menu suspenso de intervalo de dimensões, Menu suspenso geral e Nome da lista de contas PO, e o interruptor Limpar linhas contábeis quando os dados fiscais forem editados."><figcaption><p>O cartão Contabilidade automática com o tipo <strong>M3</strong>: as listas de dados mestres e o interruptor para limpar linhas contábeis.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-tooltip-20261207-pt.png" alt="A dica de informação do interruptor Limpar linhas contábeis quando os dados fiscais forem editados, que explica o que acontece quando ele está ligado e quando está desligado."><figcaption><p>O ícone de informação ao lado de <strong>Limpar linhas contábeis quando os dados fiscais forem editados</strong> explica os dois estados.</p></figcaption></figure>

### Integração de Impostos Vertex

O cartão **Integração de Impostos Vertex** nesta página não contém mais nenhum campo. Ele mostra a nota *Vertex Tax is now configured under Third-party integrations* e o botão **Imposto de vértice aberto**, que leva você a **Configurações → Integrações de terceiros → Imposto Vertex** (grupo **System & Administration** da barra lateral). Os dados de conexão, a tolerância e o gatilho estão descritos em [Vertex Tax Verification](../../global-settings/document-types/more-settings/vertex-tax-verification.md).

<figure><img src="../../../../.gitbook/assets/modules-vertex-notice-20261207-pt.png" alt="O cartão Integração de Impostos Vertex aberto, com a nota de que o Vertex Tax agora está configurado em Integrações de terceiros e o botão Imposto de vértice aberto."><figcaption><p>O cartão Integração de Impostos Vertex apenas aponta para Integrações de terceiros.</p></figcaption></figure>

### Entrada de Pedidos

O cartão **Entrada de Pedidos** controla o agente que transforma pedidos de clientes em pedidos de venda verificados: ativação, sobre quais divergências o agente pode perguntar ao cliente, o que ele pode enviar ou exportar por conta própria, dados obrigatórios do pedido, limites de correspondência, a verificação de preços e a exportação para o ERP. Cada item é explicado em [Order Intake](../../../../end-user-and-partner-section/end-user-section/order-intake.md#how-to-activate).

<figure><img src="../../../../.gitbook/assets/modules-order-intake-card-20261207-pt.png" alt="O cartão Entrada de Pedidos aberto, com o interruptor Ativar painel de controle de entrada de pedidos, Automação, Requisitos do pedido, Limites de correspondência com Salvar e Cancelar, e a seção Exportação para o ERP."><figcaption><p>O cartão Entrada de Pedidos, do interruptor de ativação até a exportação para o ERP.</p></figcaption></figure>

## Painéis

A página **Painéis e análises** tem quatro cartões nesta ordem: **Painéis**, **Painel de IA**, **Análise** e **Acesso ao banco de dados**. Somente **Painéis** está aberto quando você chega; clique no cabeçalho de um cartão para abrir os demais (os cartões voltam a se fechar na próxima vez que você abrir a página). Use **Search Settings** para encontrar uma configuração; os cartões sem correspondência ficam esmaecidos. Cada interruptor nesta página é salvo assim que você clica nele; não há botão Save. As seções abaixo seguem os cartões. Uma configuração é alterada por um administrador e vale para toda a organização.

O cartão **Painéis** liga os painéis e as funções de pesquisa que os usuários veem no aplicativo.

<figure><img src="../../../../.gitbook/assets/modules-dashboards-card-20261207-pt.png" alt="O cartão Painéis aberto, com os interruptores Painel de Remessa Avançada, Painel de faturas com o campo Data limite da fatura, Ficha informativa em PDF, Documento de fatura, Pesquisa de texto completo, Painel de análise, Registro de alterações e Inteligência sem contato e, abaixo deles, os quatro campos do relatório Touchless."><figcaption><p>O cartão Painéis. <strong>Painel de análise</strong> e <strong>Registro de alterações</strong> aparecem esmaecidos enquanto o <strong>AI Document Warehouse</strong> do cartão Painel de IA está desligado.</p></figcaption></figure>

| Configuração | Padrão | O que faz | Bom saber |
|---------|---------|--------------|--------------|
| **Painel de Remessa Avançada** | Desligado | Mostra o painel Advance Shipment (ASN) e a sua entrada no menu. | Ligue-o quando você receber avisos de remessa antecipada e quiser monitorá-los. A mesma configuração também aparece nas configurações de Shipping & Supplier; alterá-la em um lugar a altera nos dois. |
| **Painel de faturas** | Desligado | Disponibiliza o painel de faturas aos seus fornecedores e usuários. Enquanto estiver ligado, mais três itens aparecem: **Data limite da fatura**, **Ficha informativa em PDF** e **Documento de fatura**. | Desligá-lo oculta o painel e os três itens. Ligue-o somente quando os dados das faturas devem ser visíveis para as pessoas que usam o painel. |
| **Data limite da fatura** | Vazio (exibido como "-") | Limita o painel às faturas criadas depois da data escolhida. | Clique no ícone de calendário, escolha uma data e clique em **Salvar** na janela. **Fechar** deixa o valor armazenado inalterado. A data é exibida no seu próprio formato de data. O ícone (i) ao lado do campo diz: "If date is set, suppliers will be shown invoices created after this date." Uma data muito recente oculta faturas dos seus fornecedores. |
| **Ficha informativa em PDF** | Desligado | Mostra cada fatura como um PDF de ficha informativa gerado, como pré-visualização da fatura. | Somente um entre **Ficha informativa em PDF** e **Documento de fatura** pode estar ligado. Ligar um desliga o outro e redefine a pré-visualização de fatura armazenada. |
| **Documento de fatura** | Desligado | Mostra o documento original da fatura como pré-visualização da fatura. | Consulte **Ficha informativa em PDF**. Escolha esta opção quando os fornecedores devem ver o documento como ele chegou. |
| **Pesquisa de texto completo** | Desligado | Liga a pesquisa no conteúdo dos seus documentos. | Ligar abre um diálogo de assinatura; o índice de pesquisa é criado depois que você confirma. Desligar salva imediatamente, **exclui o índice de pesquisa** e também desliga as opções de pesquisa vetorial das configurações de Fulltext Search. Ligar novamente não religa as opções vetoriais, e o índice precisa ser reconstruído. Planeje o desligamento com os seus administradores. Consulte [Fulltext Search](fulltext-search.md). |
| **Painel de análise** | Desligado | Liga a área de análises e o relatório Touchless Intelligence. | Exige o **AI Document Warehouse** do cartão **Painel de IA**. Enquanto ele estiver desligado, o interruptor fica acinzentado e o ícone de informação laranja diz "Requires AI Document Warehouse subscription". Os usuários só podem abrir as análises se forem administradores ou se a sua função tiver recebido a permissão Analytics Dashboard. |
| **Registro de alterações** | Desligado | Liga o Change Log, o histórico de alterações dos seus objetos. | Também exige o **AI Document Warehouse** e fica acinzentado da mesma forma. Se o warehouse for desligado depois, **Painel de análise** e **Registro de alterações** mantêm o último valor, mas não podem ser alterados até que o warehouse seja ligado novamente. |
| **Inteligência sem contato** | Desligado | Mostra as páginas do Touchless Intelligence no aplicativo. | Funciona em conjunto com **Painel de análise**: o relatório só abre quando **Painel de análise** está ligado e o usuário tem acesso. Diferentemente dos dois interruptores acima, este não fica acinzentado enquanto o warehouse está desligado. |

### Configurações do relatório Touchless

O relatório Touchless mostra quantos documentos passaram sem uma intervenção de processamento e quanto custa uma intervenção. Ele precisa de dois grupos de valores: a meta com que mede e a visão de custos. Ambos são configurações da organização.

Os quatro campos abaixo do interruptor **Inteligência sem contato** são exibidos enquanto **Painel de análise** está ligado. Sob os interruptores, uma dica lembra que um campo vazio usa o padrão (70 %, 6 min, 40 por hora, EUR). O DocBits salva um campo assim que você sai dele e não salva um valor que não consiga usar: uma mensagem vermelha sob o campo significa que o valor não foi salvo. Uma vírgula ou um ponto decimal é aceito.

<figure><img src="../../../../.gitbook/assets/module-touchless-report-settings-en-20261109.png" alt="O interruptor Touchless Intelligence do cartão Dashboards com a indicação “Leave a field empty to use the default (70 %, 6 min, 40 per hour, EUR)” e os campos Touchless target (pure rate) com um sinal de percentagem, Minutes per AP intervention com o sufixo min, Cost per AP hour e Currency (ISO code)."><figcaption><p><em>Imagem · inglês</em> — Os campos do relatório Touchless aparecem abaixo do interruptor Touchless Intelligence.</p></figcaption></figure>

| Configuração | Padrão | Valores permitidos | O que controla |
|---------|---------|----------------|------------------|
| **Alvo sem contato (taxa pura)** | 70 % | Mais de 0 e até 100 | A parcela de documentos que deve passar sem uma intervenção de processamento. O relatório a usa como marca da meta no gráfico de taxa. Defina-a com a meta que a sua organização acordou para a automação. |
| **Minutos por intervenção de AP** | 6 min | Mais de 0 e até 480 | O tempo de que um funcionário de AP precisa para corrigir e liberar um documento. Usado na visão de custos; use a sua própria média medida. |
| **Custo por hora de AP** | 40 | 0 a 10.000 | O custo de uma hora de trabalho de AP, na moeda abaixo. O valor 0 é permitido. |
| **Moeda (código ISO)** | EUR | Um código ISO 4217 de três letras, como `EUR`, `CHF` ou `USD` | A moeda da visão de custos. O DocBits armazena o código em maiúsculas e rejeita um valor que não seja um código de moeda. |

Alterar esses valores altera a marca da meta e os valores de custo do relatório, não o processamento dos documentos. A API verifica novamente os valores armazenados e usa o padrão para um valor com o qual não consiga trabalhar. O relatório e o seu cálculo estão descritos no [guia do Touchless Intelligence](../../../analytics-dashboard/touchless-intelligence/README.md).

## Painel de IA

O cartão **Painel de IA** contém o warehouse de análises. Ele está fechado quando você chega.

| Configuração | Padrão | O que faz | Bom saber |
|---------|---------|--------------|--------------|
| **AI Document Warehouse** | Desligado | Copia os dados dos seus documentos para um warehouse Clickhouse para análises. | Exige uma assinatura do Clickhouse: um diálogo pede que você confirme antes de o interruptor ligar; até você confirmar, ele permanece desligado. Ele libera **Painel de análise** e **Registro de alterações** no cartão Dashboards e as duas configurações abaixo. Desligá-lo também desliga o mecanismo de relatórios e apaga as suas credenciais. |
| **Reporting Engine** (exibido somente enquanto o warehouse está ligado; capturas de tela mais antigas o chamam de **Clickhouse Direct Access**) | Desligado | Cria credenciais de leitura para que ferramentas de BI possam ler o warehouse diretamente. | Mostra **Nome de usuário**, **Senha**, **Banco de dados**, **Hospedar**, **Porta** e a lista **Tabelas disponíveis para relatório**; clique no ícone de copiar ao lado de um valor para copiá-lo. A senha é exibida em texto simples: não compartilhe capturas de tela deste cartão e forneça os dados somente a pessoas autorizadas a ler os dados de análise da sua organização. Desligá-lo apaga as credenciais. |
| **Supplier Statistics** (exibido somente enquanto o warehouse está ligado) | Desligado | Liga as estatísticas de fornecedores. | O DocBits também liga o agrupamento de pedidos de compra usado pelas estatísticas. Consulte o guia do usuário [Supplier Statistics](../../../../end-user-and-partner-section/end-user-section/supplier-statistics.md). |

## Acesso ao banco de dados

O cartão **Acesso ao banco de dados** está fechado quando você chega.

<figure><img src="../../../../.gitbook/assets/modules-database-access-20261207-pt.png" alt="O cartão Acesso ao banco de dados aberto, com o interruptor Acesso ao banco de dados ligado e as credenciais somente leitura Nome de usuário, Senha, Banco de dados, Hospedar e Porta com ícones de cópia, seguidas da lista Tabelas disponíveis para relatório. Os valores mostrados são fictícios."><figcaption><p>O cartão Acesso ao banco de dados com o interruptor ligado. Os valores das credenciais nesta captura de tela são fictícios.</p></figcaption></figure>

| Configuração | Padrão | O que faz | Bom saber |
|---------|---------|--------------|--------------|
| **Acesso ao banco de dados** | Desligado | Fornece à sua organização um usuário de banco de dados somente leitura para ferramentas de SQL e de BI. | Ligar abre um diálogo de assinatura. Depois que você confirma, **Nome de usuário**, **Senha**, **Banco de dados**, **Hospedar**, **Porta** e a lista **Tabelas disponíveis para relatório** aparecem, cada um com um ícone de copiar. Desligar remove as credenciais. Consulte [Acesso direto ao banco de dados](how-to-create-database-access-for-a-specific-organization-user/README.md). |

**Reporting Engine** (cartão AI Dashboard) e **Acesso ao banco de dados** são dois acessos diferentes: o primeiro lê o warehouse de análises, o segundo lê o banco de dados do aplicativo. Trate as credenciais de qualquer um deles como confidenciais.

## Envio e Fornecedor

Este cartão está na página **Integração de Documentos**. Ele fica fechado por padrão; abra-o para ver o interruptor.

| Configuração | Descrição |
|---------|-------------|
| **Portal do Fornecedor** | Liga o portal do fornecedor para a colaboração com fornecedores. **Efeito:** o interruptor apenas disponibiliza o portal para a sua organização; ele não convida nem cadastra nenhum fornecedor. **Dependências:** ligar abre um diálogo de assinatura, e a configuração só é salva depois que você confirma; desligar salva diretamente. **Padrão:** desligado. Consulte o [guia do Supplier Portal](../../../setup/supplier-portal/README.md) para a configuração do portal e os convites. |

## Tipo de documento

Este cartão está na página **Integração de Documentos** e está aberto por padrão. As configurações aparecem na ordem da tabela. A menos que uma linha diga o contrário, um interruptor fica **desligado** até um administrador ligá-lo, e é salvo imediatamente.

<figure><img src="../../../../.gitbook/assets/modules-document-type-top-20261207-pt.png" alt="O início do cartão Tipo de documento na página Integração de Documentos, com os interruptores Construtor de fluxo de trabalho, Modo de anotação, Mostrar relatório, E-mails de entrada, Modelos e Etiquetas, Script de documento, Digitalização de documentos, Extração de código de barras/QR Code com o seu campo Selecione e Dados Mestres Personalizados."><figcaption><p>As primeiras linhas do cartão Tipo de documento, de <strong>Construtor de fluxo de trabalho</strong> até <strong>Dados Mestres Personalizados</strong>.</p></figcaption></figure>

| Configuração | O que faz e quando alterá-la | Dependências, efeito e risco |
|---------|------------------------------------|-------------------------------|
| **Construtor de fluxo de trabalho** | O interruptor principal do DocFlow, o mecanismo de workflows para roteamento, etapas de aprovação, condições e ações subsequentes. Ligue-o quando os documentos devem seguir etapas definidas. Um diálogo pede o plano (DocFlow Standard, opcionalmente DocFlow Advanced). | Ligar inicia uma assinatura; a configuração só é ativada depois que você confirma. **Desligar cancela a assinatura e interrompe todos os workflows da organização.** Combine antes com os responsáveis pelos workflows e com o contrato. Consulte [Workflow Builder](workflow-builder.md). |
| **Modo de anotação** | Os usuários podem colocar anotações em um documento na validação e na aprovação. As anotações são incluídas quando o documento é exportado para o Infor IDM. Ligue-o se os revisores precisarem comentar diretamente no documento. | Sem dependência. Risco baixo. Consulte [Annotation Mode](annotation-mode.md). |
| **Mostrar relatório** | Adiciona **Report** ao menu principal para que os usuários possam abrir a página de relatórios. Desligue-o para remover a entrada do menu. | Sem dependência. Risco baixo. Consulte [Show Report](show-report.md). |
| **E-mails de entrada** | Mostra a seção **E-mails de entrada** em **Configurações → Processamento de documentos → Importar** com o endereço de importação, a lista de remetentes permitidos e a resposta de falha. Ligue-o antes de encaminhar documentos para o endereço de importação. | O interruptor em si apenas mostra a seção; o endereço de importação e os remetentes permitidos são configurados lá. Risco médio: abre uma caixa de correio pela qual documentos entram na sua organização; por isso, mantenha a lista de remetentes permitidos atualizada. Consulte [Inbound Emails](inbound-emails.md). |
| **Modelos e Etiquetas** | Mostra a aba **AI Models** em **Settings → Document Processing → Classify & Extract**, onde os modelos personalizados são gerenciados. Ligue-o somente se a sua organização treina ou mantém modelos próprios. | Sem dependência. Desligá-lo oculta a aba. Consulte [Models & Labels](models-and-labels.md). |
| **Script de documento** | Permite scripts de documento personalizados. Quando está ligado, a lista de tipos de documento oferece um link **Scripts** para cada tipo de documento, e as telas de validação e de aprovação mostram um botão de log de scripts com o número de erros de script. Ligue-o somente se a sua organização usa scripts de documento. | Somente para administradores que conhecem o efeito de um script. Desligá-lo remove esses pontos de entrada. |
| **Digitalização de documentos** | Adiciona o botão **Scan Document** ao painel para que os usuários possam criar documentos com um scanner local. | Ligar abre um diálogo de assinatura; a configuração é salva depois que você confirma. O software do scanner deve estar instalado no PC do usuário. Consulte [Doc Scan](doc-scan.md). |
| **Extração de código de barras/QR Code** | Lê códigos de barras e QR codes enquanto um documento é processado. Depois que você o liga, o campo **Selecione** aparece; escolha os tipos de código que o DocBits deve ler (QR-CODE, EAN-2, EAN-5, EAN-8, EAN-13, UPC-A, UPC-E, ISBN-10, ISBN-13, COMPOSITE, I25, DATABAR, DATABAR-EXP, CODABAR, CODE-39, CODE-93, CODE-128, PDF-417 e SQ-CODE). | Escolha somente os tipos de código que os seus documentos realmente contêm. Os valores extraídos são a base para [Barcode Assignment](barcode-assignment.md). Consulte [Bar-Code/QR Code Extraction](bar-code-qr-code-extraction/README.md). |
| **Dados Mestres Personalizados** | Permite conectar a sua própria API como fonte de dados mestres: libera o diálogo de dados mestres personalizados em Lookup Master Data (**ERP API Data**). Ligue-o quando os seus dados mestres não são entregues por uma das conexões padrão. | Exige um endpoint de API do seu próprio sistema. Consulte [Custom Master Data](../../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md). |
| **Tarefas e Notificações** | Liga o gerenciamento de tarefas: os usuários atribuem documentos uns aos outros e recebem notificações. Mais quatro linhas aparecem abaixo dele enquanto o interruptor está ligado: **Contagem de tarefas do painel**, **Permitir filtro "Todos" para usuários não administradores**, **Exclusão de tarefas por não administradores** e **Conclusão de tarefas por não administradores**. | Desligá-lo também desliga **Contagem de tarefas do painel**. As opções de exclusão e de conclusão determinam o que usuários que não são administradores podem fazer com as tarefas; os administradores nunca são restringidos. **Conclusão de tarefas por não administradores** também afeta o fluxo de aprovação: com uma restrição, as tarefas abertas são rejeitadas automaticamente quando um documento em aprovação é devolvido para a validação. Todas as opções e os seus padrões são explicados em [Tasks & Notifications](tasks-and-notifications.md). |
| **Operador DocBits** | Liga o DocBits Operator, a automação de navegador que executa tarefas a partir de instruções. Ele passa então a aparecer na navegação principal. | Ligar abre um diálogo de assinatura; a configuração é salva depois que você confirma. Consulte [DocBits Operator](../../../../advanced-functions-and-tools/docbits-operator/README.md). |
| **Força de trabalho de IA** | Liga o aplicativo AI Workforce (o nome anterior era DocNet): uma equipe de IA que trata os casos que as suas regras não captam. | Ligar abre um diálogo de assinatura; a configuração é salva depois que você confirma. Enquanto estiver desligado, as páginas do AI Workforce não podem ser abertas. Consulte [AI Workforce](../../../../advanced-functions-and-tools/ai_workforce/README.md). |
| **Company Brain** | Liga o Company Brain: conversa com os seus próprios documentos, com bases de conhecimento, agentes e automações. Depois que você o liga, o Company Brain aparece no menu à esquerda e o bloco **Functions** aparece abaixo do interruptor. | Salva diretamente, sem diálogo. Somente administradores veem o bloco **Functions**. O Company Brain processa os seus documentos com IA; por isso, envolva o responsável pela proteção de dados antes de ligá-lo. Consulte [Company Brain](../../../../advanced-functions-and-tools/knowledge-assistant/README.md) e as funções abaixo. |
| **Atualizador de ACL do IDM** | Mapeia o status de ACL dos documentos exportados para o Infor IDM. Depois que você o liga, é possível enviar um **Arquivo de mapeamento ION** e manter a tabela com as colunas Infor-Doctype, Old-ACL, New-ACL e Actions. **Add** abre o diálogo **Add IDM ACL Mapping** (IDM Document Type, Current IDM ACL status, New IDM ACL status). | Somente para a exportação para o Infor IDM. Risco alto: um mapeamento incorreto dá aos documentos exportados os direitos de acesso errados; por isso, peça ao administrador do Infor que o verifique. Consulte [IDM ACL Updater](idm-acl-updater.md). |
| **Atribuição de código de barras** | Adiciona um botão de código de barras à barra de ferramentas de validação para que os validadores possam atribuir um valor de código de barras a um campo. | Funciona melhor em conjunto com **Extração de código de barras/QR Code**. Risco baixo. Consulte [Barcode Assignment](barcode-assignment.md). |
| **Definir sinal negativo para notas de crédito** | Em faturas cujo tipo de fatura é **credit note**, os valores são tornados negativos; se o tipo for alterado de volta para **invoice**, eles voltam a ser positivos. Desligue-o somente se o seu sistema a jusante trata o sinal por conta própria. | Depende de um tipo de fatura correto. Risco médio: altera os valores que são lançados. Se a configuração nunca foi salva, o processamento a trata como ligada, embora o interruptor possa ser exibido como desligado. Consulte [Set Negative Sign For Credit Notes](set-negative-sign-for-credit-notes.md). |
| **Ignorar extração híbrida de PDF XML** | Processa PDFs ZUGFeRD/Factur-X por OCR e ignora a fatura XML incorporada. O PDF original com o seu XML permanece armazenado. Destina-se a organizações sem obrigação de fatura eletrônica, como organizações dos EUA. | Deixe-o **desligado** na UE e na Alemanha, onde a fatura eletrônica estruturada é a fatura juridicamente relevante. Consulte [Skip Hybrid PDF XML Extraction](skip-hybrid-pdf-xml-extraction.md). |

<figure><img src="../../../../.gitbook/assets/modules-document-type-tasks-ai-20261207-pt.png" alt="O cartão Tipo de documento com Tarefas e Notificações ligado e as suas quatro subfileiras Contagem de tarefas do painel, Permitir filtro "Todos" para usuários não administradores, Exclusão de tarefas por não administradores e Conclusão de tarefas por não administradores, seguidas de Operador DocBits, Força de trabalho de IA e Company Brain."><figcaption><p><strong>Tarefas e Notificações</strong> com as suas quatro subfileiras, depois <strong>Operador DocBits</strong>, <strong>Força de trabalho de IA</strong> e <strong>Company Brain</strong>.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-document-type-idm-barcode-20261207-pt.png" alt="A parte inferior do cartão Tipo de documento com Atualizador de ACL do IDM (campo Arquivo de mapeamento ION e a tabela Infor-Doctype, Old-ACL, New-ACL, Ações), Atribuição de código de barras, Definir sinal negativo para notas de crédito e Ignorar extração híbrida de PDF XML."><figcaption><p><strong>Atualizador de ACL do IDM</strong>, <strong>Atribuição de código de barras</strong>, <strong>Definir sinal negativo para notas de crédito</strong> e <strong>Ignorar extração híbrida de PDF XML</strong>.</p></figcaption></figure>

### Funções do Company Brain

Abaixo de **Company Brain**, o bloco **Functions** (visível para administradores enquanto o Company Brain está ligado) permite escolher quais funções do Company Brain a sua organização usa. Uma alteração vale depois que você reabre o Company Brain; uma mensagem sob a lista lembra isso. Uma linha que diz **Not available in this version.** não pode ser ligada. Uma linha que diz **Switch on "..." first.** precisa antes de outra função (**Skills** precisa de **Code sandbox**). Se a lista não puder ser carregada, o bloco mostra um erro com um botão **Try again**.

| Função | O que faz |
|----------|--------------|
| **Web search** | As respostas podem usar uma pesquisa na web quando a pergunta exige informações atuais. |
| **Import from web addresses** | Adicione páginas da web a uma base de conhecimento pelo endereço delas. |
| **Data sources** | Conecte fontes externas e mantenha as bases de conhecimento sincronizadas. |
| **Code sandbox** | Os agentes podem executar código em um ambiente isolado. |
| **Skills** | Os agentes podem usar habilidades reutilizáveis. Exige o code sandbox. |
| **Local browser** | Os agentes podem abrir e ler páginas em um navegador. |
| **Memory** | O assistente se lembra de fatos de conversas anteriores. Verifique as suas regras de proteção de dados antes de ligá-lo. |
| **Speech input** | Faça perguntas por voz. |
| **Own models** | Use modelos de linguagem que a sua organização conecta por conta própria. Verifique para onde os dados vão antes de ligá-lo. |
| **Channels** | Use o assistente a partir de canais de chat conectados. |
| **MCP services** | Conecte serviços de ferramentas externos para agentes. Verifique as suas regras de segurança antes de ligá-lo. |
| **Images and multimodal** | Compreende imagens em documentos e conversas. |

## Fluxo de conexão BOD

Este cartão está na página **Integração de Documentos** e fica fechado por padrão. O ícone de informação ao lado do interruptor diz **Cloud only feature**: o stream é o destino do fluxo de dados para clientes de nuvem do Infor.

| Configuração | Descrição |
|---------|-------------|
| **Fluxo de conexão BOD** | Ativa a integração de BOD (Business Object Document). **Efeito:** ligar abre um diálogo de confirmação; depois que você confirma, a conexão é criada como uma assinatura e o DocBits gera o **Nome do fluxo**. Desligar cancela a assinatura do stream. **Padrão:** desligado. |
| **Nome do fluxo** | Aparece enquanto o interruptor está ligado. O campo é somente leitura; use o ícone de copiar para copiar o nome e informá-lo no Infor OS em **ION → Data Flows**. Consulte [Stream for Cloud Customers](../../../../infor-integration-and-configuration/exporting-to-infor/stream-for-cloud-customers.md). |

<figure><img src="../../../../.gitbook/assets/modules-shipping-bod-20261207-pt.png" alt="A página Integração de Documentos com o cartão Envio e Fornecedor, que mostra o interruptor Portal do Fornecedor, e o cartão Fluxo de conexão BOD, que mostra o interruptor com o campo somente leitura Nome do fluxo. O nome do fluxo é um valor fictício."><figcaption><p>Os cartões <strong>Envio e Fornecedor</strong> e <strong>Fluxo de conexão BOD</strong> (o nome do fluxo é um valor fictício).</p></figcaption></figure>

## Análise

O cartão **Análise** tem um interruptor, **Use PostgreSQL for Quality Analytics**. Ele escolhe de onde as análises de qualidade leem os seus dados. A alteração é salva imediatamente e nenhuma mensagem de confirmação aparece. Os textos deste cartão são exibidos em inglês em todos os idiomas da interface.

<figure><img src="../../../../.gitbook/assets/modules-analytics-card-20261207-pt.png" alt="O cartão Análise aberto, com o interruptor Use PostgreSQL for Quality Analytics e a tabela Feature Comparison de Prometheus e PostgreSQL. O conteúdo do cartão ainda aparece em inglês no produto."><figcaption><p>O cartão Análise com o interruptor e a comparação de funções. O conteúdo do cartão ainda não está traduzido no produto.</p></figcaption></figure>

| | Prometheus (interruptor desligado) | PostgreSQL (interruptor ligado) |
|---|---|---|
| Persistência dos dados | Reinicia a cada deploy | Mantidos por 90 dias |
| Análise de tendências | Não | Sim |
| Lista dos piores campos | Não | Sim |
| Indicador de atualidade dos dados | Não | Sim |
| Atualizações em tempo real | Imediatas | Atualizadas a cada 15 minutos |

O padrão é desligado. Ligue-o se você quiser tendências e a lista dos campos com pior desempenho. Deixe-o desligado se você precisa apenas da visão em tempo real.

## Vídeo tutorial: Configurações e módulos

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/settings-hub-modules-admin/v1/pt.mp4" %}
Visão geral das configurações e módulos no DocBits
{% endembed %}

O vídeo mostra os cinco grupos da Visão geral das configurações, a pesquisa e os atalhos, e o que as três páginas de Módulo controlam.

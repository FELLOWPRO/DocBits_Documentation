# Plano de subscrição

## Vídeo tutorial: Empresa, assinatura e auditoria

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/pt.mp4" %}
Informações da empresa, plano de assinatura e registros de auditoria no DocBits
{% endembed %}

O vídeo mostra as informações e as preferências da empresa, o plano de assinatura, a atividade de login e os registros de auditoria.

<figure><img src="../../../../.gitbook/assets/subscriptions_overview.png" alt="Plano de subscrição"><figcaption><p>Página Plano de subscrição</p></figcaption></figure>

A página **Plano de subscrição** oferece aos administradores uma visão geral completa da subscrição DocBits num único local: o próprio plano, as subscrições de aplicações e funcionalidades ativadas para a sua organização e a utilização de tokens. Abra-a em **Configurações → Organização e Acesso → Plano de Assinatura**.

> **Acesso:** a página está disponível apenas para administradores.

A página tem quatro secções recolhíveis. **Assinaturas de recursos** e **Análise de utilização** estão abertas quando chega; **Plano de Assinatura** e **Uso da assinatura** começam recolhidas. Duas secções mostram o consumo: **Análise de utilização** compara o seu consumo com a quantidade incluída e avisa antes de esta se esgotar, e **Uso da assinatura** lista o consumo por período em detalhe.

## Plano de subscrição

Esta secção começa recolhida. Mostra um cartão por subscrição principal. O cabeçalho do cartão é o nome do plano da subscrição (por exemplo **DocBits**) com o número de dias restantes e as datas de início e fim. Sem subscrição, o cartão indica **Sem assinatura**. Por baixo existem três cartões com valores em tempo real da sua organização, cada um com uma linha **Contar**:

| Cartão | Descrição |
| --- | --- |
| **Usuários** | O número de usuários na sua organização. |
| **Suborganização** | O número de suborganizações. |
| **Fornecedores** | O número de fornecedores (organizações de fornecedores libertadas para si). |

## Assinaturas de recursos

<figure><img src="../../../../.gitbook/assets/subscriptions_feature_subscriptions.png" alt="Assinaturas de recursos"><figcaption></figcaption></figure>

Esta secção está aberta por predefinição. Lista um conjunto fixo de 11 aplicações e funcionalidades DocBits e mostra se cada uma está subscrita para a sua organização: AI Workforce, Operator, DocFlow, DocFlow Advanced, AI Search, AI Warehouse, BOD Ingestion, Integration 3rd Party, Supplier Portal, SQL BI Connector e DocScan.

| Coluna | Descrição |
| --- | --- |
| **Aplicativo** | A aplicação ou funcionalidade DocBits. |
| **Subscrição** | O plano subscrito para essa aplicação, ou **Não inscrito**. |
| **Status** | Consulte a tabela de estados abaixo. |
| **Data de início / Data de término** | O período da subscrição (duas colunas). |
| **Dias restantes** | Dias restantes até à data de fim. |
| **Ações** | Menu da linha (três pontos). As entradas dependem do estado da aplicação, ver abaixo. |

| Status | Significado |
| --- | --- |
| **Ativo** | A subscrição está em vigor e renova-se automaticamente. |
| **Cancelando** | A subscrição ainda está ativa, mas a renovação automática está desligada, por isso termina na data de fim. |
| **Expirado** | A subscrição já não está ativa. |
| **Nenhum** | A aplicação nunca foi subscrita. |

### Ações por aplicação

<figure><img src="../../../../.gitbook/assets/subscriptions-actions-menu-20261207-pt.png" alt="Assinaturas de recursos com o menu Ações de uma aplicação aberto"><figcaption><p>O menu Ações de uma aplicação. Não use Confirmar na caixa de diálogo do plano só para explorar.</p></figcaption></figure>

| Ação | Mostrada quando | O que faz |
|---|---|---|
| **Subscribe** | O estado é **Nenhum** ou **Expirado** | Abre a caixa de diálogo **Escolha o seu plano**. |
| **Gerenciar** | O estado é **Ativo** | Abre a mesma caixa de diálogo para alterar o plano desta aplicação. |
| **Resume subscription** | O estado é **Cancelando** | Reativa imediatamente a subscrição, para que continue em vez de terminar. |
| **Alterar início do contrato** | A aplicação tem uma subscrição, e apenas para administradores globais do DocBits | Altera a data a partir da qual os tokens restantes são contados por ano de contrato. |

A caixa de diálogo **Escolha o seu plano** mostra um cartão por plano disponível, com o seu nome e a duração em dias. Um selo assinala o plano atualmente **Ativo** e o plano **Recomendado**. Use **Cancelar** para sair sem alterações.

> **Aviso:** **Confirmar** nesta caixa de diálogo cria ou altera uma subscrição real da sua organização. Não o use para explorar a página.

Uma subscrição em cancelamento permanece ativa até à sua data de fim. Verifique a data de fim antes de cancelar uma aplicação de que os seus processos dependem.

## Análise de utilização

<figure><img src="../../../../.gitbook/assets/subscriptions_usage_analytics.png" alt="Análise de utilização"><figcaption><p>Cartão Análise de utilização</p></figcaption></figure>

Esta secção está aberta por predefinição. Mostra quanto da quantidade de tokens incluída as suas aplicações subscritas já utilizaram no período de faturação atual. A linha de cabeçalho indica esse período, por exemplo `Período de faturação atual: 1 de jan. de 2026 – 31 de dez. de 2026`. O período é o seu ano de contrato: vai de um aniversário do início da subscrição ao seguinte, pelo que só é um ano civil se o contrato começar a 1 de janeiro. Só são incluídas as subscrições da própria organização que não expiraram.

Cada aplicação com uma quantidade de tokens tem uma linha:

| Elemento | Descrição |
| --- | --- |
| **Aplicação** e plano | A aplicação e a subscrição a que a quantidade pertence (p. ex. AI Workforce, DocNet). |
| Barra de progresso | Parte dos tokens incluídos já utilizada. |
| Texto de utilização | Tokens utilizados da quantidade incluída, com a percentagem, p. ex. `5.040.000 de 12.000.000 tokens utilizados (42%)`. |
| Estado | **Dentro do limite**, **Approaching limit** a partir de 80% da quantidade incluída, ou **Acima do limite** a partir de 100%. |

Quando uma linha ultrapassa o limite, acrescenta a linha **Acima da quantidade incluída em N tokens**. Se a utilização ainda não foi calculada para uma subscrição, a linha indica **Usage is not available yet for this subscription**, e se o carregamento falhar o cartão mostra **Usage data could not be loaded. Please try again later.** A nota de rodapé do cartão indica os limiares: aviso a partir de 80% da quantidade incluída, acima do limite a partir de 100%.

A página apenas comunica o estado. Esta documentação não faz qualquer afirmação sobre o que acontece ao processamento quando um limite é excedido; pergunte ao seu contacto DocBits se o contrato define consequências.

### Utilização nos últimos seis meses

O gráfico por baixo das linhas mostra o consumo mensal de tokens de uma única aplicação, para o mês atual e os cinco meses anteriores. Escolha a aplicação na lista **Aplicativo** acima do gráfico.

Se nenhuma subscrição tiver uma quantidade de tokens, o cartão mostra **No active subscription with a token allowance** e o gráfico mostra **No usage recorded in the last six months**.

## Uso da assinatura

A secção **Uso da assinatura** (subtítulo: monitorize a utilização de tokens e de fluxos de trabalho) começa recolhida. Abra-a para ver o que a sua organização consumiu num período.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-20261207-pt.png" alt="Secção Uso da assinatura aberta com a tabela de utilização por tipo, período e tokens"><figcaption><p>A secção Uso da assinatura aberta.</p></figcaption></figure>

| Coluna | Descrição |
| --- | --- |
| **Tipo** | A categoria de utilização. **Documento** está sempre listado. **Fluxo de trabalho**, **Fluxo de trabalho avançado** e **DocNet** só são listados quando a respetiva função está ativada para a sua organização. |
| **De / Para** | O período a que se refere a utilização. |
| **Tokens utilizados** | Tokens consumidos no período. |
| **Fichas restantes** | O crédito restante da sua subscrição ativa. Este valor não depende do período selecionado e pode ser negativo quando foram utilizados mais tokens do que os incluídos. |

Por predefinição, a tabela abrange o mês civil atual. Use **Selecione** para abrir um calendário e escolher outro intervalo, e confirme com **OK** (ou saia com **Fechar**). Selecionar um único dia comunica apenas esse dia. Para ordenar, clique na pequena seta para cima ou para baixo junto à etiqueta de **Tipo**, **De**, **Para** ou **Fichas restantes**; clicar na própria etiqueta não ordena.

<figure><img src="../../../../.gitbook/assets/subscriptions-usage-calendar-20261207-pt.png" alt="Tabela Uso da assinatura com o calendário Selecione aberto"><figcaption><p>O calendário para escolher outro período.</p></figcaption></figure>

**Guias relacionados** · [Configurações globais](../README.md)

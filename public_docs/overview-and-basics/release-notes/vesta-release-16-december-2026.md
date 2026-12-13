# VESTA · Versão de dezembro V2612 (Prevista)

> **Disponível no ambiente de testes desde 8 de dezembro de 2026. A entrada em produção está prevista para quarta-feira, 16 de dezembro de 2026.**

Esta antevisão reflete o ambiente de testes em 11 de dezembro. A disponibilidade depende da versão final, dos módulos ativos e das permissões.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/v6/pt.mp4" %}

**00:24 · eDocs** — A validação KoSIT assinala a falta da referência do comprador numa XRechnung.

## Novas funcionalidades

Com a versão V2612, o DocBits introduz duas versões de OCR, **Nexus** e **Nexus Classic**.

### Company Brain

Faça perguntas sobre os documentos da sua organização e abra os excertos citados para confirmar as respostas. Por exemplo, compare uma ficha de produto com os certificados do fornecedor para identificar qual expira primeiro e qual não tem data de validade.

Os administradores podem ativar o Company Brain em **Definições → Módulos → Integração de documentos**. As equipas podem organizar documentos em bases de conhecimento, partilhar fontes e utilizar agentes para questões recorrentes.

Quando está ativo, o grafo de conhecimento relaciona, por exemplo, um fornecedor, um artigo e os respetivos certificados. A equipa pode reunir estes documentos numa base de conhecimento e atribuí-los a um agente para verificações periódicas. O administrador escolhe os modelos e as funções disponíveis. A aplicação Web 11.55.6 inclui a interface Company Brain 0.10.23. A lista de serviços não indica uma versão separada do servidor Company Brain.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md) · [Configurar uma base de conhecimento](../../advanced-functions-and-tools/knowledge-assistant/set-up-a-knowledge-base.md) · [Chat com fontes](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md)

### Entrada de Pedidos

A entrada de pedidos (Order Intake) prepara uma encomenda de venda para revisão a partir de uma mensagem de correio eletrónico do cliente ou de texto colado. O DocBits compara cada linha com o ficheiro mestre de artigos. Se o cliente pedir «dois filtros» sem código, pode comparar as sugestões e escolher o filtro correto antes da aprovação. Para pedidos recebidos por correio eletrónico, pode também pedir esclarecimentos ao cliente.

A organização precisa de **AI Workforce**. O administrador atribui permissões e configura uma exportação ativa para **Sales Order (Order Intake)**. Os pedidos em PDF ainda não são suportados.

Foi confirmada uma exportação para o **Infor M3** no ambiente de testes. O processamento de texto colado ainda pode ficar bloqueado. Falta verificar a correção no ambiente de testes e confirmar outros destinos ERP.

[Entrada de Pedidos](../../end-user-and-partner-section/end-user-section/order-intake.md) · [Como ativar](../../end-user-and-partner-section/end-user-section/order-intake.md#como-ativar) · [Verificar um novo pedido](../../end-user-and-partner-section/end-user-section/order-intake.md#verificar-um-novo-pedido) · [Configurar a exportação para o ERP (administradores)](../../end-user-and-partner-section/end-user-section/order-intake.md#configurar-a-exportacao-para-o-erp-administradores)

### Delegação de aprovações

**Antevisão · Disponibilidade por confirmar na V2612**

Escolha quem pode tratar das suas aprovações pessoais durante as férias. Em caso de ausência imprevista, a chefia pode ativar a substituição de imediato. [Delegação de aprovações](../../end-user-and-partner-section/end-user-section/approval-delegation.md)

### Do relatório Touchless Intelligence aos documentos

Selecione um motivo de intervenção manual, o período e o tipo de documento. Ao abrir **Documentos**, o painel lateral mantém visíveis o motivo, a área, a contagem e os filtros. Pesquise um fornecedor para verificar se o problema se repete em vários documentos. Quando existe uma proposta de alteração, o detalhe mostra o problema e uma pré-visualização. A aplicação de uma seleção editada continua em teste.

[Usar o painel](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-dashboard.md) · [Touchless Intelligence: propostas de alteração e relatórios](../../administration-and-setup/analytics-dashboard/touchless-intelligence/touchless-change-proposals.md)

### Fluxos de trabalho, pedidos de informação e exportações

* **Localizar um fluxo.** Pesquise o registo pelo ID do documento e abra-o noutra janela para manter o painel visível. As notas dos cartões dão contexto à equipa no passo relevante. Falta confirmar que a nota se mantém depois de guardar e voltar a abrir. [Registos do Fluxo de Trabalho](../../administration-and-setup/workflow/workflow-logs.md)
* **Reiniciar fluxos em curso.** Selecione um ou mais documentos e escolha os fluxos a reiniciar. A janela de seleção foi testada. A execução, as permissões e o registo continuam por verificar.
* **Pedir informações em falta.** Com *Pending Input*, o destinatário responde enquanto o documento permanece em modo de leitura. O documento regressa depois à equipa. Este percurso foi testado no ambiente de testes. O correio eletrónico, os lembretes e o fim do prazo continuam por verificar. [Pending Input](../../end-user-and-partner-section/end-user-section/pending-input.md)
* **Repetir um destino de exportação.** Se o arquivo aceitar o documento mas o ERP o rejeitar, a repetição deve enviá-lo apenas para o ERP. A alteração está nas versões candidatas. Falta um teste integral com uma falha parcial.

### Ordens de compra e faturas eletrónicas

* **Conferir as linhas.** O PDF e os dados da encomenda têm deslocamento independente. Em ecrãs estreitos, o PDF aparece por cima dos dados. Uma definição por tipo de documento limita a seleção às linhas que permitem correspondência, com a opção de mostrar todas. Foi testada a seleção predefinida. Falta o teste completo com o filtro ativo. [Painel de ordens de compra](../../end-user-and-partner-section/end-user-section/purchase-order-dashboard.md)
* **Identificar a origem de um valor.** O histórico de um campo do cabeçalho pode indicar quando o valor veio da extração, de uma regra, de um script ou dos dados mestre. Algumas sequências continuam em análise. Os scripts podem ler o conteúdo eletrónico original, incluindo dados ausentes da representação visual da fatura. A seleção do campo nos editores de regras continua em verificação.

## Parceiros e consultoria

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/release-notes/2026-12-16/partner/v3/pt.mp4" %}

**Quanto tempo pode dedicar aos clientes?** Pergunte ao Company Brain onde encontrar a informação no guia do cliente carregado. O chat DocBits ajuda a verificar as configurações. Com MCP, compare campos de destino e prepare questões pendentes para a entrega. O cliente confirma a receção no ERP e aprova as alterações.

> Estimativa para uma configuração recorrente com ligação Infor existente, perfil de campos validado e modelo preparado. Ainda não há estudo de tempos.

| Manual | Com chat | Com MCP |
| ---: | ---: | ---: |
| 240 min | 175 min | 159 min |

Neste exemplo, o tempo estimado para comparar os campos passa de 60 para 32 minutos. O total já inclui esta poupança.

Dez configurações completas com MCP poderiam libertar 13,5 horas mensais antes de descontar preparação e correções.

[**Módulo de testes**](../../administration-and-setup/setup/testing/testing-module/start-a-test.md) · Repita e analise um teste guardado no DocBits ou com um agente MCP ligado. A estimativa exclui o tempo poupado ao reutilizar os passos. Os consultores juniores podem perguntar sem decorar menus e campos.

O exemplo Infor requer as funcionalidades e permissões adequadas. Para iniciar testes via MCP, um administrador da organização permite o arranque externo em **Configurações → Testing → Entradas** e mantém o separador aberto.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/chat-with-sources.md) · [Assistente de configurações](../../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../../advanced-functions-and-tools/docbits-mcp/README.md)

## Melhorias

O editor de esquemas permite anular, refazer e pré-visualizar alterações. As exportações do painel utilizam os formatos de número e de data do Excel para facilitar os cálculos e a ordenação.

* **Esquemas e definições.** A lista de esquemas permite abrir um esquema existente sem criar outro. O assistente indica quem desativou uma definição e quando, se o histórico contiver esses dados.
* **eDocs e contas de correio.** Os formatos eletrónicos estão agrupados por país, com pré-visualização de XML, JSON e PDF. O ecrã de edição de uma conta OAuth permite substituir o segredo do cliente. O ecrã foi verificado. Falta testar uma importação após a substituição.
* **Live Testing.** Importe um modelo de teste JSON no navegador com sessão iniciada ou inicie uma execução por MCP. Depois de eliminar, anular ou reordenar passos gravados, a numeração corresponde ao registo de execução. [Modelos](../../administration-and-setup/setup/testing/testing-module/templates.md)

## Desempenho

A aplicação obtém os dados das subscrições uma vez por sessão e carrega os saldos apenas quando necessário. Ao guardar um documento, o DocBits limpa apenas as entradas de cache afetadas e evita processar os valores extraídos duas vezes.

Num ensaio com um documento sintético de 10,02 MB no ambiente de testes, a preparação dos dados demorou **menos 54,8%**. A poupança total depende do tamanho do documento, das regras e da carga do sistema.

* **Arranque.** Duas sessões novas no ambiente de testes efetuaram um pedido de dados da subscrição cada uma. Oito pedidos medidos demoraram entre 50 e 118 ms, com uma média de 77,9 ms. O saldo é carregado ao abrir a vista de consumo.
* **Gravação de documentos.** No teste acima, a preparação passou de 84,6–93,7 ms para 36,9–41,0 ms. Em 762 gravações observadas não houve erros de limpeza dos dados. A invalidação seletiva da cache foi confirmada em quatro instâncias da API.
* **Processamento paralelo.** A API agrupa consultas de nomes alternativos nos dados mestre e de regras de validação. O ajuste automático da capacidade considera as tarefas pendentes de prioridade normal. A reparação do índice de pesquisa continua após o primeiro lote e ignora organizações com pesquisa vetorial desativada. O impacto em produção poderá ser medido após a implementação.

## Correções de erros

* Nas faturas CII, os acréscimos ao preço são incluídos nos encargos de cada linha e no total de encargos do cabeçalho.
* A opção de divisão por código de barras ou QR mantém-se depois de recarregar a página. A lista do filtro de responsáveis já não regressa ao início ao deslocar-se para baixo.
* Uma nova importação de uma encomenda de grande dimensão preserva as respetivas linhas. Quando um fluxo atinge o limite de aninhamento, é apresentada a razão da paragem.

* **Extração e correspondência.** Um tempo limite temporário ao ler a estrutura de extração desencadeia nova tentativa. Uma tolerância de quantidade recebida como texto já não bloqueia a exportação. Em pré-produção, a mesma encomenda com 7 000 linhas foi importada duas vezes sem perda de linhas.
* **Painel e fornecedores.** Uma ligação direta abre o registo do fluxo mesmo que o documento não apareça nos resultados visíveis. A criação de fornecedores continua acessível após a remoção de um campo personalizado antigo. As tarefas respeitam a ordem local do dia e do mês.
* **Relatórios e exportação.** A taxa de diagnóstico Touchless usa os totais completos do servidor. Uma mensagem explica o bloqueio da exportação duplicada no caso testado. A exportação em lote do painel liberta o bloqueio antes do limite de tempo. Numa versão anterior do ambiente de testes, 472 execuções em oito horas decorreram sem exceder esse limite.

## A versão em números

* **1 804 pull requests associadas à versão**, de 17 de novembro a 11 de dezembro às 18h05 CET. Destas, 1 751 dizem respeito aos 16 serviços e 53 ao novo pacote Company Brain. Os 17 repositórios registaram 4 679 integrações no total, incluindo trabalho fora das versões comparadas.
* **15 392 definições de teste adicionadas e 2 528 removidas**, um aumento líquido de 12 864 nos 16 repositórios. Em 594 relatórios distintos foram identificados 1 855 novos identificadores de casos de teste documentados e 9 097 passos com resultado.
* **Pelo menos 486 712 execuções automatizadas** produziram um resultado nos ambientes de testes da UE e dos EUA. Houve 480 502 resultados positivos e 6 210 falhas. Outras 7 701 execuções foram ignoradas. Os números incluem repetições em várias versões. Em 49 561 execuções com resultado, a revisão ou a árvore de ficheiros coincidiu com a de uma versão candidata.

As verificações finais incluem as permissões do segundo nível de aprovação, a repetição de uma exportação parcialmente bem-sucedida, o processamento OCR e a ativação do Company Brain com acesso às fontes separado por organização.

## Versões em produção e no ambiente de testes a 11 de dezembro

Ambos os ambientes indicam 15/15 serviços carregados. O Ideas indica também uma versão, sem indicador de estado. No Auth Bridge, só diferem os marcadores de versão e de implementação. As 53 PR do Company Brain somam-se às linhas da tabela.

| Componente | Produção | Candidata no ambiente de testes | PR da versão |
|---|---|---|---:|
| API Service | 12.83.695.6 | 14.0.70 | 699 |
| Auth Bridge | 0.5.16.1 | 0.5.16 | 1 |
| Auth Service | 1.78.137 | 1.94.34 | 104 |
| Autoaccounting Service | 1.21.33 | 1.27.11 | 37 |
| Barcode Service | 1.18.42 | 1.23.16 | 29 |
| Docflow Service | 2.10.94 | 2.22.34 | 85 |
| Docnet Service | 1.56.43 | 1.62.19 | 32 |
| Email Service | 1.41.61 | 1.49.20 | 42 |
| Extraction Service | 1.55.133.3 | 1.71.32 | 63 |
| FTP Service | 1.32.65 | 1.41.9 | 34 |
| Fulltext Service | 1.42.88 | 1.52.33 | 90 |
| Ideas Service | 0.3.18 | 0.3.21 | 3 |
| OCR Service | 1.10.46 | 1.16.17 | 61 |
| Operator Service | 1.42.38 | 1.48.11 | 43 |
| Pomatch Service | 1.59.104 | 1.73.19 | 75 |
| Web App | 11.35.2.3 | 11.55.6 | 353 |

[Notas de versão](README.md) · [VESTA · Versão de novembro V2611](vesta-hotfix-18-november-2026.md)

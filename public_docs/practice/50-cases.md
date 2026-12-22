# 50 casos práticos por tarefa

As imagens são de uma organização de teste com acesso de administrador. Os perfis representam tarefas. As outras 45 perguntas remetem para os guias e não têm respostas de chat registadas.

## Cinco perguntas com respostas reais do chat

Abra as **Configurações** do DocBits e clique na **lâmpada**. Faça uma pergunta breve na página relevante e pressione **Enter**. Não é preciso saber o nome da ferramenta. As imagens mostram a navegação em uma organização de teste e não comprovam que uma ferramenta MCP foi executada.

A pergunta depende da sua tarefa. O chat requer acesso às configurações e o assistente deve estar ativo. Apenas administradores da organização podem confirmar as alterações propostas. Se não tiver acesso, encaminhe a pergunta ao administrador. O assistente de validação do documento explica os campos que bloqueiam o processo e não altera as configurações.

Data dos exemplos do chat · 12.12.2026 · NOVA 11.36.8 / 11.36.9 · [Exemplos](../advanced-functions-and-tools/docbits-mcp/examples.md)

### 01 · Cliente · faltam faturas <a href="#chat-1" id="chat-1"></a>

> Onde verifico falhas de importação FTP e o intervalo entre tentativas? Não mostre dados de conexão nem altere nada.

Abra a página de importação e pergunte sobre os erros de FTP. Acesse a configuração pelo cartão e confira a conexão e a última importação. A ausência de erros de autenticação não garante o sucesso da importação.

<figure><img src="../.gitbook/assets/mcp-assistant-a04-20261212-pt.png" alt="Assistente de configurações · Onde verifico falhas de importação FTP e o intervalo entre tentativas?" width="375"><figcaption><p>Assistente de configurações · Onde verifico falhas de importação FTP e o intervalo entre tentativas?</p></figcaption></figure>

### 02 · Consultoria júnior · configurar notas de crédito <a href="#chat-2" id="chat-2"></a>

> Onde encontro as configurações dos campos das notas de crédito (CREDIT\_NOTE)? Mostre o link sem alterar nada.

Na página de tipos de documento, pergunte onde estão os campos das notas de crédito. Abra o cartão de campos e confira o grupo correspondente antes de criar um campo.

<figure><img src="../.gitbook/assets/mcp-assistant-a03-20261212-pt.png" alt="Assistente de configurações · Onde encontro as configurações dos campos das notas de crédito (CREDIT_NOTE)?" width="375"><figcaption><p>Assistente de configurações · Onde encontro as configurações dos campos das notas de crédito (CREDIT_NOTE)?</p></figcaption></figure>

### 03 · Consultoria sênior · verificar uma regra <a href="#chat-3" id="chat-3"></a>

> Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)? Mostre o link sem alterar nada.

Abra o registro indicado e procure a execução pelo ID do documento. Identifique a regra que sinalizou o campo antes de considerar uma alteração.

<figure><img src="../.gitbook/assets/mcp-assistant-u04-20261212-pt.png" alt="Assistente de configurações · Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)?" width="375"><figcaption><p>Assistente de configurações · Onde está o registro de execução das regras de validação personalizadas (Rule Execution Log)?</p></figcaption></figure>

### 04 · Consultoria sênior · divergência em um pedido <a href="#chat-4" id="chat-4"></a>

> Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)? Não altere nada.

Abra as configurações do tipo de documento. Compare as tolerâncias de quantidade e preço unitário com o documento. Verifique a unidade de medida antes de alterar os limites.

<figure><img src="../.gitbook/assets/mcp-assistant-s11-20261212-pt.png" alt="Assistente de configurações · Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)?" width="375"><figcaption><p>Assistente de configurações · Onde verifico as tolerâncias de quantidade e preço unitário na associação de pedidos (PO Matching)?</p></figcaption></figure>

### 05 · Administração da organização · alterar a extração de códigos QR <a href="#chat-5" id="chat-5"></a>

> Proponha desativar a extração de códigos QR (QR\_CODE\_EXTRACTION). Mostre a alteração para confirmação.

Peça ao assistente que mostre o que mudaria ao desativar a extração de códigos QR. O nome técnico na imagem é opcional. O link abre a página de configuração. **Aplicar** abre a prévia.

<figure><img src="../.gitbook/assets/mcp-assistant-a02-20261212-pt.png" alt="Administração da organização · alterar a extração de códigos QR" width="375"><figcaption><p>Administração da organização · alterar a extração de códigos QR</p></figcaption></figure>

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-pt.png" alt="Prévia da extração de códigos QR para toda a organização" width="375"><figcaption><p>Prévia da extração de códigos QR para toda a organização</p></figcaption></figure>

Confira a organização e a mudança de **Ativado para Desligado**. Ao cancelar, como neste exemplo, o valor permanece igual. Confirme apenas depois de verificar e aprovar a alteração. Consulte o valor novamente e confira o prazo para desfazer, se a opção estiver disponível.

## Importação e pesquisa <a href="#set-1" id="set-1"></a>

[Cliente](README.md#role-1)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 6 | Como carrego uma única fatura? | [Importação Manual](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) |
| 7 | Que filtro oculta o documento? | [Filtrar documentos](../end-user-and-partner-section/end-user-section/dashboard/filtering-documents.md) |
| 8 | Como pesquiso pelo número da fatura? | [Pesquisa Rápida Global](../end-user-and-partner-section/end-user-section/global-quick-search.md) |
| 9 | O que significa o estado atual? | [Estado dos documentos](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) |
| 10 | Onde vejo o último passo do processamento? | [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md) |

**Resultado esperado** · Um documento com um ID e um estado identificável.

## Verificação de documentos <a href="#set-2" id="set-2"></a>

[Cliente](README.md#role-1)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 11 | Que campos do cabeçalho diferem do original? | [Verificação de campos de cabeçalho: de onde vêm os dados](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) |
| 12 | O que bloqueia a validação? | [Verificações Automáticas na Tela de Validação](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) |
| 13 | Por que falta texto no resultado do OCR? | [Texto Ausente na Extração de OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md) |
| 14 | Como foram detetadas as linhas da tabela? | [Explicar a extração e diagnosticar](../end-user-and-partner-section/end-user-section/ai-table/explain-extraction.md) |
| 15 | Como verifico uma coluna deslocada? | [Colunas e correções](../end-user-and-partner-section/end-user-section/ai-table/columns-and-corrections.md) |

**Resultado esperado** · Os campos e as linhas correspondem ao original.

## Campos e regras <a href="#set-3" id="set-3"></a>

[Consultor júnior](README.md#role-2)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 16 | O tipo de documento está ativo? | [Ativação](../administration-and-setup/settings/global-settings/document-types/activation.md) |
| 17 | Onde adiciono um campo? | [Adicionando e Editando Campos](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) |
| 18 | Que registo mestre fornece o valor? | [Configurações de dados mestre](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) |
| 19 | Como torno obrigatório o número da fatura? | [Regras de Validação Personalizadas](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) |
| 20 | Quando deve aplicar-se a regra? | [Condições da Regra (Applies when)](../administration-and-setup/settings/global-settings/document-types/rule-conditions-applies-when.md) |

**Resultado esperado** · A regra só se aplica ao caso previsto.

## Ligações e acesso <a href="#set-4" id="set-4"></a>

[Administrador da organização](README.md#role-4)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 21 | Que mensagens de correio são importadas? | [Importar](../administration-and-setup/settings/document-processing/import/README.md) |
| 22 | Onde verifico a pasta FTP? | [Importar](../administration-and-setup/settings/document-processing/import/README.md) |
| 23 | Que grupo vê as faturas? | [Controle de Acesso](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) |
| 24 | Porque posso ler mas não aprovar? | [Resolução de Problemas de Controle de Acesso e Permissões](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/troubleshooting.md) |
| 25 | Porque não aparece a lâmpada? | [Assistente de Configurações](../administration-and-setup/settings/settings-assistant/README.md) |

**Resultado esperado** · É possível distinguir falta de permissão de um resultado vazio.

## Aprovação e fluxo de trabalho <a href="#set-5" id="set-5"></a>

[Consultor júnior](README.md#role-2)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 26 | O que acontece com exatamente 1 000 EUR? | [Caso Advanced: encaminhamento de faturas](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md) |
| 27 | Quem dá a segunda aprovação? | [Configurar e testar aprovações de faturas](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) |
| 28 | Como testo um total em falta? | [Pacote de formação de workflows](../administration-and-setup/workflow/workflow-learning-path/workflow-training-kit.md) |
| 29 | Quem já decidiu? | [Histórico de Aprovação](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md) |
| 30 | Quando começa o fluxo? | [Fluxos de trabalho](../administration-and-setup/workflow/README.md) |

**Resultado esperado** · O limite e o aprovador correspondem ao percurso esperado.

## Diagnóstico <a href="#set-6" id="set-6"></a>

[Consultor sénior](README.md#role-3)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 31 | Que regra assinalou o campo? | [Registos de Execução de Regras](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) |
| 32 | Que método extraiu o valor? | [Qual foi o caminho de extração utilizado?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) |
| 33 | Porque faltam linhas na segunda página? | [Resolução de Problemas de Extração de Tabelas](../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md) |
| 34 | Quando é fiável uma correspondência? | [Validação e limite de correspondência](../administration-and-setup/settings/global-settings/document-types/fields/setting-validation-and-match-score.md) |
| 35 | Porque mostra o painel outros documentos? | [Resolução de problemas](../end-user-and-partner-section/end-user-section/dashboard/troubleshooting.md) |

**Resultado esperado** · Um documento de controlo confirma o primeiro desvio.

## Infor e exportação <a href="#set-7" id="set-7"></a>

[Consultor sénior](README.md#role-3)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 36 | Porque rejeitou o M3 a fatura? | [Guia de Diagnóstico de Exportação da API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) |
| 37 | Como verifico a configuração do LN? | [Configuração LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md) |
| 38 | O documento chegou ao IDM? | [Exportar para o IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md) |
| 39 | Que ligação falta? | [Lista de verificação das integrações LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) |
| 40 | Que campo de destino recebe o número de fatura? | [Mapeamento de Exportação de Documentos](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md) |

**Resultado esperado** · O ID externo ou o motivo exato da rejeição fica registado.

## Execução de testes <a href="#set-8" id="set-8"></a>

[Parceiro](README.md#role-5)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 41 | Que modelo uso no teste? | [Modelos](../administration-and-setup/setup/testing/testing-module/templates.md) |
| 42 | Como adiciono outro ficheiro de exemplo? | [Entradas](../administration-and-setup/setup/testing/testing-module/inputs.md) |
| 43 | Como inicio o teste no separador certo? | [Iniciar um teste](../administration-and-setup/setup/testing/testing-module/start-a-test.md) |
| 44 | Qual foi o primeiro passo a falhar? | [Registros e histórico](../administration-and-setup/setup/testing/testing-module/logs.md) |
| 45 | Como retomo após recarregar? | [Recarregar e retomar](../administration-and-setup/setup/testing/testing-module/reload-and-resume.md) |

**Resultado esperado** · Modelo, entrada, versão e resultado pertencem à mesma execução.

## Operação e entrega <a href="#set-9" id="set-9"></a>

[Administrador da organização](README.md#role-4)

| № | Pergunta prática | Guia |
| --- | --- | --- |
| 46 | Que organização está ativa? | [Informações da empresa](../administration-and-setup/settings/global-settings/company-information/README.md) |
| 47 | Como verifico uma proposta de alteração? | [Assistente de Configurações: o que o chat pode fazer](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) |
| 48 | Como ativo permissões de grupo? | [Ativando Permissões](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/activating-permissions.md) |
| 49 | Como documento a aceitação pelo cliente? | [Teste de Automação de Faturas com DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) |
| 50 | Como comunico que falta um guia? | [Criar um ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md) |

**Resultado esperado** · O responsável, a permissão e o ponto pendente estão documentados.

Sem resultados? Indique no pedido de suporte o termo pesquisado, a página, o idioma e o resultado esperado. Remova os dados de clientes e as credenciais das capturas de ecrã. [Criar um ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)

[O que pretende fazer no DocBits?](README.md) · [A primeira fatura em 15 minutos](first-invoice.md)

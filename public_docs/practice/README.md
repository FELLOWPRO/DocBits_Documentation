# O que pretende fazer no DocBits?

[Verificar uma fatura em 5 minutos](invoice-check.md) · [20 exemplos de pesquisa](search-examples.md) · [Diagnóstico por sintoma](diagnosis.md) · [Configuração e aceitação](implementation.md)

[A primeira fatura em 15 minutos](first-invoice.md) · [50 casos práticos por tarefa](50-cases.md) · [Exemplos](../advanced-functions-and-tools/docbits-mcp/examples.md)

## Qual é o problema?

**Fatura em falta** · Verifique os filtros e a última importação bem-sucedida antes de voltar a carregar o ficheiro. [Importar](../administration-and-setup/settings/document-processing/import/README.md)

**Campo a vermelho** · Compare o texto OCR com o original e localize a regra que assinalou o campo. [Registos de Execução de Regras](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

**Divergência na encomenda** · Verifique número, fornecedor e unidade. Se associar 50 EUR de 118 EUR, ficam por associar 68 EUR. [Tela de Correspondência de Ordem de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

**Aprovação pendente** · Confirme a etapa atual no histórico de aprovações. Verifique a delegação em separado, se disponível. [Histórico de Aprovação](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

**Exportação por confirmar** · Compare o destino, a hora e o ID externo antes de repetir a exportação. [Lista de verificação das integrações LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

## Acesso e alterações

A função profissional não atribui permissões. É preciso ter acesso às definições e o assistente ativo. No documento, o assistente de validação explica os campos que bloqueiam o processo. O MCP usa as permissões da conta ligada.

[Controle de Acesso](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Assistente de Configurações](../administration-and-setup/settings/settings-assistant/README.md) · [DocBits MCP](../advanced-functions-and-tools/docbits-mcp/README.md)

## Cliente · Localizar e verificar uma fatura <a href="#role-1" id="role-1"></a>

Verifique a organização e o estado da fatura. Abra o documento e compare a área assinalada com o original. Se não tiver acesso às definições, indique ao administrador o ID do documento e a hora.

[A primeira fatura em 15 minutos](first-invoice.md) · [Pesquisa Rápida Global](../end-user-and-partner-section/end-user-section/global-quick-search.md) · [Ecrã de validação](../end-user-and-partner-section/end-user-section/validation-screen/README.md) · [Tela de Correspondência de Ordem de Compra](../end-user-and-partner-section/end-user-section/purchase-order-matching/README.md)

[Cliente · faltam faturas](50-cases.md#chat-1)

## Consultor júnior · Configurar um tipo de documento <a href="#role-2" id="role-2"></a>

Para uma nota de crédito, verifique o tipo ativo, o grupo de campos e os dados mestre. Teste o campo obrigatório com e sem encomenda e com o número de fatura vazio. Mantenha o rascunho inativo até à aceitação.

[Ativação](../administration-and-setup/settings/global-settings/document-types/activation.md) · [Adicionando e Editando Campos](../administration-and-setup/settings/global-settings/document-types/fields/adding-and-editing-fields.md) · [Configurações de dados mestre](../administration-and-setup/settings/global-settings/document-types/fields/master-data-settings.md) · [Regras de Validação Personalizadas](../administration-and-setup/settings/global-settings/document-types/custom-validation-rules.md) · [Importar](../administration-and-setup/settings/document-processing/import/README.md)

[Consultoria júnior · configurar notas de crédito](50-cases.md#chat-2)

## Consultor sénior · Localizar um erro <a href="#role-3" id="role-3"></a>

Localize o primeiro passo inesperado através do ID, da hora e da versão da regra. Compare com um documento correto do mesmo fornecedor. Verifique separadamente a unidade, a quantidade e o preço.

[Registos de Execução de Regras](../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md) · [Qual foi o caminho de extração utilizado?](../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md) · [Guia de Diagnóstico de Exportação da API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md) · [Lista de verificação das integrações LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

[Consultoria sênior · verificar uma regra](50-cases.md#chat-3)

## Administrador da organização · Verificar acessos e operações <a href="#role-4" id="role-4"></a>

Verifique diariamente as importações e exportações pendentes. Semanalmente, agrupe os erros por origem e regra. Mensalmente, reveja as permissões dos grupos e as delegações. Registe a organização, o valor anterior e o efeito esperado de cada alteração.

[Assistente de Configurações: o que o chat pode fazer](../administration-and-setup/settings/settings-assistant/settings-assistant-chat.md) · [Controle de Acesso](../administration-and-setup/settings/global-settings/groups-users-and-permissions/groups-and-permissions/access-control.md) · [Delegação de aprovações](../end-user-and-partner-section/end-user-section/approval-delegation.md) · [Registros e histórico](../administration-and-setup/setup/testing/testing-module/logs.md)

[Administração da organização · alterar a extração de códigos QR](50-cases.md#chat-5)

Peça ao assistente que mostre o que mudaria ao desativar a extração de códigos QR. O nome técnico na imagem é opcional. O link abre a página de configuração. **Aplicar** abre a prévia.

<figure><img src="../.gitbook/assets/mcp-assistant-confirm-20261212-pt.png" alt="Prévia da extração de códigos QR para toda a organização" width="375"><figcaption><p>Prévia da extração de códigos QR para toda a organização</p></figcaption></figure>

Confira a organização e a mudança de **Ativado para Desligado**. Ao cancelar, como neste exemplo, o valor permanece igual. Confirme apenas depois de verificar e aprovar a alteração. Consulte o valor novamente e confira o prazo para desfazer, se a opção estiver disponível.

## Parceiro · Preparar a aceitação pelo cliente <a href="#role-5" id="role-5"></a>

Confirme o ambiente, a organização e os módulos ativos. Use documentos fictícios. Registe o resultado esperado, o obtido, a versão e o responsável. Verifique grupos e referências em cada organização.

[Teste de Automação de Faturas com DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Modelos](../administration-and-setup/setup/testing/testing-module/templates.md) · [Entradas](../administration-and-setup/setup/testing/testing-module/inputs.md) · [Registros e histórico](../administration-and-setup/setup/testing/testing-module/logs.md)

## Três cenários de aprovação a testar

Teste o limite exato e o menor montante acima do limite. [Caso Advanced: encaminhamento de faturas](../administration-and-setup/workflow/workflow-learning-path/advanced-workflow-case-study.md)

Se houver delegação, teste antes, durante e depois da ausência. [Delegação de aprovações](../end-user-and-partner-section/end-user-section/approval-delegation.md)

Para dois níveis, confirme os destinatários por centro de custo e a respetiva ordem. Se faltar uma atribuição, registe o encaminhamento para o responsável e pare a exportação. [Configurar e testar aprovações de faturas](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md)

[Aprovação em duas etapas com tabelas de decisão](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/4a66f115ff05dbc3/index.html?v=short-workflow-two-step)

Sem resultados? Indique no pedido de suporte o termo pesquisado, a página, o idioma e o resultado esperado. Remova os dados de clientes e as credenciais das capturas de ecrã. [Criar um ticket](../end-user-and-partner-section/end-user-section/technical-support-in-docbits/create-a-ticket.md)

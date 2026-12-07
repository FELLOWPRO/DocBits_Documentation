# Layout do Fornecedor

<figure><img src="../../../.gitbook/assets/supplier-layout-type-pt.png" alt="Escolha o público externo ou interno antes de guardar um esquema."><figcaption><p>Escolha o público externo ou interno antes de guardar um esquema.</p></figcaption></figure>

Os layouts de fornecedor definem formulários para fornecedores e para o pessoal interno de gestão de fornecedores. Não definem a fatura impressa nem treinam a extração de faturas. Precisa de acesso administrativo e de requisitos de informação acordados para cada público.

Em resumo: use o layout de fornecedor para decidir que campos um fornecedor preenche durante o registo e que campos o seu pessoal vê no registo do fornecedor, e para marcar cada campo como **Obrigatório**, **Somente leitura** ou **Escondido**.

Dois exemplos:

* **Tornar um campo obrigatório.** Para garantir que cada novo fornecedor indica um número fiscal, abra o campo em **Campos de Fornecedores**, ative **Obrigatório** e coloque-o no layout de **USUÁRIO FORNECEDOR**.
* **Manter um campo interno.** Para guardar um valor que só o seu pessoal deve ver, como uma observação interna, adicione o campo ao layout de **GESTÃO DE FORNECEDORES** e deixe-o fora do layout de **USUÁRIO FORNECEDOR**, ou marque-o como **Escondido** nele.

## Escolher o público

1. Abra **Configurações → Configurações do fornecedor → Layout do Fornecedor**.
2. Analise os layouts existentes; abra o pretendido antes de criar outro.
3. Para um novo layout, escolha **Novo**, introduza um **Título** reconhecível e selecione **Nome do documento**: **USUÁRIO FORNECEDOR** para fornecedores ou **GESTÃO DE FORNECEDORES** para o pessoal interno.
4. Salve a definição, abra o seu layout na lista e confirme o público.

## Configurar campos e formulário

1. Abra **Campos de Fornecedores**. Verifique o título, o **Nome do campo ERP**, a lista de valores e as definições **Obrigatório**, **Somente leitura** e **Escondido**.
2. Escolha **Criar campo** para uma nova definição. Indique nome, título e tipo. Os campos de seleção/pesquisa/opção precisam da lista de valores adequada. Os campos de arquivo precisam do seu tipo de documento; para os outros campos, confirme o nome do campo ERP.
3. Salve as definições corretas do campo. As definições e a disposição do layout são passos separados.
4. No layout pretendido, use **Elementos** e **Campos** para organizar grupos e campos. Selecione um elemento e reveja as suas **Propriedades** disponíveis.
5. Indique nomes de grupo e títulos válidos. Não deixe um campo obrigatório escondido/somente leitura sem um valor existente ou um processo adequado.
6. Salve e reabra o layout para verificar a disposição guardada. **Cancelar** sai do editor. **Usar modelo padrão** pode substituir a disposição atual; use-o deliberadamente.

## Testar os dois públicos

Com um fornecedor sintético e uma conta de fornecedor de teste, verifique separadamente o registo do fornecedor e os **Detalhes do fornecedor** internos. Verifique as mensagens de campo obrigatório, os valores selecionáveis, os carregamentos de arquivos e o comportamento de escondido/somente leitura. Salvar no construtor não comprova um registo, uma aprovação ou uma exportação para o ERP bem-sucedidos.

Para campos em falta, verifique a definição, a definição de escondido, o layout e o público. Para valores ERP em falta, inspecione também o mapeamento de exportação do fornecedor.

Consulte [Portal de fornecedores](../../setup/supplier-portal/README.md), [Configurações Gerais do Fornecedor](supplier-general-settings.md) e [Permissões do Fornecedor](supplier-permissions.md).

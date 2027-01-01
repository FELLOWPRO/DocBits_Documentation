# Integrações de terceiros

As **Integrações de terceiros** conectam o DocBits a sistemas externos como o Infor ION e o Vertex Tax. Apenas administradores da organização podem alterar as conexões.

Abra as **Configurações**. Na barra lateral, em **Sistema e administração**, selecione **Integrações de terceiros**. Cada integração tem um cartão próprio. Ao adicionar uma integração, você pode ver quais tipos estão disponíveis e quais já têm uma conexão.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-sidebar-pt.png" alt="Opção Integrações de terceiros selecionada na barra lateral, abaixo de Integração e SSO" width="242"><figcaption></figcaption></figure>

## Infor ION

Selecione **Infor ION**. Por meio do Infor ION API Gateway, o DocBits pode consultar dados dos sistemas ERP Infor M3, LN ou CSD e buscar documentos no Infor Document Management (IDM). O campo **Nome da conexão** é opcional. Um nome como `Infor PROD` ajuda a equipe a identificar a conexão.

### Escolher o tipo de conexão

Em **How should DocBits connect to Infor?**, escolha como o DocBits deve se autenticar no Infor.

| Tipo de conexão | Requisito | Autenticação |
|---|---|---|
| **Infor APIs** | Infor API Gateway | Uma conta de serviço compartilhada pela organização |
| **Infor MCP servers** | Infor Velocity Suite | Cada pessoa usa a própria conta do Infor |

O cartão mostra o tipo de conexão em uso. Só é possível ativar um tipo por vez. A mudança entra em vigor quando você clica em **Salvar**. O DocBits mantém as configurações do tipo anterior para que você possa voltar a usá-lo.

### Configurar as APIs do Infor

1. Se quiser, dê um nome à conexão.
2. Arraste o arquivo `.ionapi` fornecido pelo Infor ION API para a área **Credenciais** ou clique nessa área para selecionar o arquivo. O DocBits só aceita arquivos com essa extensão e os envia ao servidor sem exibir o conteúdo. Você pode substituir ou remover o arquivo depois.
3. Em **Infor systems**, ative os sistemas que o DocBits deve consultar.
   * **Infor LN** permite consultar pedidos, recebimentos, itens e parceiros comerciais.
   * **Infor M3** permite consultar pedidos, entregas, itens e fornecedores.
   * **Infor Document Management (IDM)** permite pesquisar detalhes dos documentos com qualquer um dos dois sistemas.
4. Informe a empresa de cada sistema ativo e, se necessário, a divisão do M3. O identificador da empresa no CSD aceita até oito letras ou números. Para apagar um valor salvo, limpe o campo e salve as alterações.
5. Clique em **Salvar** e depois em **Teste de conexão**. O teste usa as últimas configurações salvas.

As conexões existentes com o **Infor CSD** (CloudSuite Distribution, anteriormente SX.e) continuam ativas. Ainda não é possível ativar as APIs do CSD individualmente.

O cartão **Status da conexão** indica se a conexão está ativa, aguarda um teste, apresenta um erro ou ainda precisa ser configurada. Também mostra o locatário do Infor, o host, a data do último teste e o estado da criptografia das credenciais. Se o servidor não tiver uma chave de criptografia, o DocBits armazena as credenciais em texto simples. Assim que a chave estiver disponível, o DocBits criptografará as credenciais na próxima vez que você salvar a conexão.

### Escolher as APIs para consulta

Se você mudar a seleção em **Infor systems**, clique em **Salvar** para atualizar a lista **APIs disponíveis**. Por padrão, todas as APIs estão desativadas. Cada API indica o nível de risco, que pode ser baixo, médio ou alto. As APIs de alto risco permitem consultar dados sensíveis, como preços e pagamentos. Ative apenas as necessárias.

**O DocBits salva imediatamente cada alteração quando você ativa ou desativa uma API.** Não é necessário clicar em **Salvar**. O DocBits usa a conta de serviço da conexão para acessar os dados somente para leitura. Os administradores da organização podem consultar esses dados pela interface MCP do DocBits.

<figure><img src="../../.gitbook/assets/third-party-integrations-infor-apis-pt.png" alt="APIs disponíveis com informações sobre o acesso somente para leitura e o salvamento imediato das alterações" width="800"><figcaption></figcaption></figure>

### Configurar os servidores MCP do Infor

Selecione **Infor MCP servers** e ative os servidores necessários entre os disponíveis no seu ambiente Infor.

* **Infor LN** permite consultar pedidos, itens e parceiros comerciais.
* **Infor M3** permite consultar dados do M3. Primeiro, ative as ferramentas correspondentes no Infor.
* **Infor IDM** permite pesquisar documentos.

Clique em **Salvar**. Cada pessoa entra com a própria conta do Infor. Não é necessário um arquivo `.ionapi`.

### Excluir uma conexão

O botão **Excluir** remove as credenciais e as configurações das APIs do Infor. Para usar a conexão novamente, você precisará reconfigurá-la. Se a organização usa servidores MCP do Infor, eles permanecem ativos.

## Vertex Tax

Abra **Configurações** → **Integrações de terceiros** → **Vertex Tax** e siga as instruções em [Verificação do Vertex Tax](global-settings/document-types/more-settings/vertex-tax-verification.md).

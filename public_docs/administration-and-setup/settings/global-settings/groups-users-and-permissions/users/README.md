# Usuários

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/users/v1/pt.mp4" %}

<figure><img src="../../../../../.gitbook/assets/users-list-20261207-pt.png" alt="Lista de usuários em Configurações com as colunas Nome, E-mail, Último login, Administrador, Administrador do sistema, Ativo e Ações; nomes e endereços de e-mail são marcadores de posição"><figcaption><p>Configurações → Organização e Acesso → Usuários. Nomes e endereços de e-mail são marcadores de posição.</p></figcaption></figure>

A página Usuários é onde os administradores gerenciam as pessoas que trabalham na sua organização do DocBits: adicionar um usuário, atribuir ou retirar direitos de administrador e desativar contas quando alguém sai. Abra-a em **Configurações → Organização e Acesso → Usuários**. Quem pode ver que documentos não é decidido aqui, mas por [Grupos e Permissões](../groups-and-permissions/README.md).

## Lista de Usuários

A tabela de usuários exibe as seguintes colunas:

| Coluna | Descrição |
|--------|-------------|
| **Nome** | O nome completo do usuário. |
| **E-mail** | O endereço de e-mail do usuário, usado como identificador de login. |
| **Último login** | Data e hora do login mais recente do usuário. A coluna não pode ser ordenada. |
| **Administrador** | Caixa de seleção para privilégios de administrador. Os administradores podem acessar todas as configurações e gerenciar outros usuários. Pode marcá-la ou desmarcá-la diretamente na lista; a alteração é salva **imediatamente**, sem pergunta de confirmação (uma mensagem breve confirma-a). |
| **Administrador do sistema** | Caixa de seleção que indica o único administrador do sistema da organização — a conta que o DocBits utiliza para ações automáticas, realizadas em segundo plano (como importações e exportações automatizadas). Um administrador do sistema tem sempre também privilégios de administrador. Somente leitura na lista. Consulte [Privilégios de Administrador](admin-privileges.md#administrador-vs-administrador-do-sistema) para entender a diferença entre Administrador e Administrador do sistema. |
| **Ativo** | Mostra se a conta do usuário está atualmente ativa (somente leitura na lista). Usuários inativos não conseguem fazer login. Altere-o com **Conta ativa** na caixa de diálogo de edição. |
| **Ações** | Menu da linha com **Editar** e **Excluir**. Clicar numa linha abre a página de detalhes do usuário, que também oferece **Reenviar e-mail de definição de senha**. Consulte [Modificar os dados do usuário](modifying-user-details.md). |

Use a barra de **Pesquisa** no topo para encontrar usuários por nome, sobrenome ou endereço de e-mail (não por ID). A lista é atualizada após uma breve pausa na digitação, ou imediatamente ao premir Enter. As outras colunas podem ser ordenadas clicando no cabeçalho e reordenadas arrastando; o DocBits memoriza a ordem no seu navegador. A lista não tem paginação.

## Histórico de logins

A própria página Usuários mostra apenas a data do último login. Para o histórico completo de logins bem-sucedidos e falhados, abra **Configurações → Sistema e Administração → Activity & Audit** e escolha a aba **Sign-ins**. Consulte [Sign-ins (Activity & Audit)](login-analytics.md).

## Adicionar um novo usuário

1. Clique no botão **Adicionar usuário** no canto superior direito.
2. Preencha a caixa de diálogo:
   * **Primeiro nome** e **Sobrenome**: o nome completo do usuário. O sobrenome é obrigatório.
   * **E-mail**: usado como identificador de login e para notificações. Tem de ser um endereço de e-mail válido e não pode ser alterado depois. Se o endereço já estiver em uso, o DocBits mostra um erro.
   * **Administrador** e **Administrador do sistema**: marque **Administrador** para conceder direitos de administrador. Deixe ambos desmarcados para um usuário padrão. Marcar **Administrador do sistema** concede também direitos de administrador.
3. Clique em **Salvar** para criar a conta do usuário. O novo usuário recebe um e-mail com um link para definir a primeira senha na página Definir senha. Se o e-mail não chegar, abra o usuário e use **Reenviar e-mail de definição de senha**. Consulte [Obter acesso e iniciar sessão](../../../../../end-user-and-partner-section/end-user-section/getting-access-and-signing-in.md#primeira-palavra-passe-para-contas-criadas-pelo-administrador).

<figure><img src="../../../../../.gitbook/assets/users-add-dialog-20261207-pt.png" alt="Caixa de diálogo Adicionar usuário com os campos Primeiro nome, Sobrenome e E-mail e as opções Administrador e Administrador do sistema"><figcaption><p>A caixa de diálogo Adicionar usuário.</p></figcaption></figure>

Não existe campo para nome de usuário nem para senha: o usuário inicia sessão com o endereço de e-mail e define a senha através do link do e-mail.

> **Observação:** Cada organização pode ter apenas um administrador do sistema, e escolhê-lo concede automaticamente também direitos de administrador. Também pode defini-lo ou removê-lo mais tarde na caixa de diálogo **Editar usuário**, mas não para a sua própria conta. Consulte [Privilégios de Administrador](admin-privileges.md#administrador-vs-administrador-do-sistema) para saber quando utilizá-lo.

## Próximos passos

* Alterar ou remover um usuário: [Modificar os dados do usuário](modifying-user-details.md).
* Decidir o que o usuário pode ver e fazer: [Grupos e Permissões](../groups-and-permissions/README.md).
* Compreender as funções: [Privilégios de Administrador](admin-privileges.md).

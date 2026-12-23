# Modificar os dados do usuário

Use esta página para alterar os dados ou os direitos de um usuário, desativar uma conta quando alguém sai ou remover um usuário definitivamente. Precisa de direitos de administrador. Abra **Configurações → Organização e Acesso → Usuários**.

<figure><img src="../../../../../.gitbook/assets/users-row-menu-20261207-pt.png" alt="Lista de usuários com o menu Ações da linha aberto, com Editar e Excluir"><figcaption><p>Configurações → Organização e Acesso → Usuários. Clique numa linha para abrir o usuário ou use o menu Ações da linha, com Editar e Excluir.</p></figcaption></figure>

## Editar um usuário

1. Abra **Configurações → Organização e Acesso → Usuários**.
2. Encontre o usuário (se a lista for longa, use a barra de **Pesquisa**, que procura por nome e endereço de e-mail) e escolha **Editar** no menu da linha, ou clique na linha e use **Editar** na página de detalhes.
3. Altere os campos na caixa de diálogo **Editar usuário**:

   | Campo | O que faz |
   |---|---|
   | **Primeiro nome**, **Sobrenome** | O nome do usuário como é mostrado no DocBits. O sobrenome é obrigatório. |
   | **E-mail** | Somente leitura. O endereço de e-mail não pode ser alterado. |
   | **Senha** e **Confirme sua senha** | Opcionais. Preencha-os apenas se quiser definir uma nova senha para o usuário. A senha precisa de pelo menos 8 caracteres, com uma letra minúscula, uma maiúscula, um dígito e um caractere especial; a caixa de diálogo mostra que regras estão cumpridas e avisa se as duas entradas não coincidirem. Uma nova senha definida aqui encerra as sessões atuais do usuário. |
   | **Conta ativa** | Desligue-a para impedir o usuário de fazer login sem excluir a conta. |
   | **Só é possível fazer login através do SSO (Single Sign-On).** | Restringe o usuário ao seu provedor de identidade e desativa o login com senha. Consulte [Login somente com SSO](../../company-information/sso-only-sign-in.md). |
   | **Administrador** | Concede direitos de administrador: acesso a todas as configurações e à gestão de usuários. Marcar **Administrador do sistema** define-o automaticamente. |
   | **Administrador do sistema** | A única conta que o DocBits usa para ações automáticas. Se a organização já tiver uma, o DocBits recusa uma segunda. Não pode alterar isto para a sua própria conta. Consulte [Privilégios de Administrador](admin-privileges.md#administrador-vs-administrador-do-sistema). |

   <figure><img src="../../../../../.gitbook/assets/prior-u002-pt.png" alt="Caixa de diálogo Editar usuário com nome, e-mail, senha, Conta ativa e campos de função"><figcaption><p>A caixa de diálogo Editar usuário.</p></figcaption></figure>

4. Clique em **Salvar**.

Uma alteração de função aplica-se ao que o usuário pode fazer em Configurações. Se atribuir ou retirar direitos de **Administrador**, verifique depois que o usuário ainda consegue fazer o seu trabalho. Os documentos que o usuário vê são controlados separadamente por [Grupos e Permissões](../groups-and-permissions/README.md).

## A página de detalhes do usuário

Clique numa linha para abrir a página de detalhes. Mostra o nome, um selo **Ativo** ou **Inativo**, o endereço de e-mail e o último login, e oferece os botões **Reenviar e-mail de definição de senha**, **Editar** e **Excluir usuário**. Abaixo, cartões mostram as informações da conta (data de criação, empresa, função, se o usuário é Administrador ou Administrador do sistema), os grupos e suborganizações a que o usuário pertence e a atividade recente (último login, quem editou a conta por último, histórico de logins).

<figure><img src="../../../../../.gitbook/assets/users-detail-20261207-pt.png" alt="Página de detalhes do usuário com os botões Reenviar e-mail de definição de senha, Editar e Excluir usuário e os cartões Informações da conta, Acesso e Associação e Atividade recente; o nome e o endereço de e-mail são marcadores de posição"><figcaption><p>A página de detalhes do usuário. O nome e o endereço de e-mail são marcadores de posição.</p></figcaption></figure>

**Reenviar e-mail de definição de senha** envia um novo link após uma confirmação. O link é válido por 24 horas; um link anterior continua válido. O DocBits permite um e-mail por usuário e por minuto e não o envia para contas desativadas.

## Desativar um usuário em vez de excluir

Quando alguém sai da empresa ou se ausenta por muito tempo, desligue **Conta ativa**. O usuário deixa de poder fazer login e a conta permanece na lista (mostrada com a caixa **Ativo** desmarcada), para que possa voltar a ativá-la mais tarde. As associações a suborganizações são mantidas. Prefira isto à exclusão.

## Excluir um usuário

A exclusão é permanente e remove o usuário da sua organização e de todas as suas suborganizações. Não pode excluir a sua própria conta. O DocBits avisa: *This will permanently remove the user and all assigned permissions. This action cannot be undone.*

1. Antes de excluir, verifique que tarefas ou documentos estão atribuídos ao usuário e passe-os a um colega, para que nada fique por concluir.
2. Escolha **Excluir** no menu da linha do usuário (ou **Excluir usuário** na página de detalhes).
3. Confirme com **Excluir usuário**.

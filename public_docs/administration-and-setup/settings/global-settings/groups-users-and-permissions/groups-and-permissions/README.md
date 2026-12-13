# Grupos e Permissões

Grupos e Permissões determinam o que os usuários podem fazer no DocBits e quais documentos podem ver. Os usuários são reunidos em **grupos** (por exemplo ACCOUNTS_PAYABLE ou PROCUREMENT) e cada grupo recebe os seus próprios direitos por tipo de documento e campo. Um usuário herda os direitos de todos os grupos a que pertence; se vários grupos concederem níveis diferentes para a mesma ação, aplica-se o mais alto. Os administradores da organização nunca são restringidos pelos grupos.

Uso típico: a equipe de contas a pagar deve ver e editar faturas, mas não excluí-las, e a equipe de compras deve ver apenas pedidos de compra. Cria-se um grupo por equipe, adicionam-se os usuários e definem-se as permissões uma só vez, em vez de configurar cada pessoa separadamente.

Abra em **Configurações → Organização e Acesso → Grupos e Permissões**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
Tutorial de grupos e permissões do DocBits: definir funções dos utilizadores, direitos de acesso e proteger a sua área de trabalho
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-pt.png" alt="Página Grupos e Permissões com o navegador de grupos à esquerda e os detalhes do grupo selecionado à direita"><figcaption><p>O navegador de grupos (à esquerda) e os detalhes do grupo selecionado (à direita).</p></figcaption></figure>

## Ativar ou desativar o sistema

O interruptor **Ativar/desativar grupos e permissões** na parte superior da página liga ou desliga todo o sistema baseado em grupos. O interruptor salva imediatamente; não há botão **Salvar**. Enquanto estiver desligado, a lista de grupos não é mostrada, as configurações dos grupos permanecem guardadas mas não são aplicadas, e todos os usuários têm acesso total. O que muda, e os riscos de o desligar, estão descritos em [Ativar Permissões](activating-permissions.md).

## O navegador de grupos

A página está dividida em dois painéis. O painel esquerdo é o navegador de grupos:

| Elemento | Descrição |
|---------|-------------|
| **Grupo de Pesquisa** | Filtra a lista de grupos por nome e descrição à medida que digita. |
| **+ Novo** | Cria um novo grupo. Consulte [Criar ou editar um grupo](#criar-ou-editar-um-grupo). |
| **Entrada de grupo** | Seleciona o grupo e abre os seus detalhes no painel direito. Enquanto nenhum grupo estiver selecionado, o painel direito mostra *Selecione um grupo para ver os detalhes.* |

Cada entrada de grupo tem um menu **⋮** (mais ações). O painel de detalhes à direita oferece as mesmas ações como botões de ícone (editar, gerenciar controle de acesso, excluir) e um botão para fechar.

| Ação | Descrição |
|--------|-------------|
| **Editar** | Altera o nome e a descrição do grupo. |
| **Gerenciar controle de acesso** | Abre a matriz de permissões do grupo, onde se definem as permissões por tipo de documento e por campo. Consulte [Controle de Acesso](access-control.md). |
| **Excluir** | Remove o grupo após uma confirmação. |

## Criar ou editar um grupo

1. Clique em **+ Novo** no navegador de grupos. Para alterar um grupo existente, abra o seu menu **⋮** e escolha **Editar**.
2. Introduza um **Nome do grupo** (obrigatório, até 80 caracteres) e, opcionalmente, uma **Descrição**. O nome só pode conter letras, dígitos e sublinhados; espaços e caracteres especiais não são permitidos, por isso use um nome como ACCOUNTS_PAYABLE.
3. Clique em **Salvar**. O novo grupo aparece no navegador.
4. Selecione o grupo e adicione os seus usuários no cartão **Membros do grupo**: escolha **Adicionar usuário**, selecione o usuário e clique em **Salvar**. A opção **Remover de outros grupos** retira o usuário de todos os outros grupos ao mesmo tempo; deixe-a desligada (padrão) se o usuário deve manter os seus outros grupos. A lista de membros tem a sua própria pesquisa. Para remover um membro, use a ação de excluir na linha do membro; tem efeito imediato.
5. Abra **⋮ → Gerenciar controle de acesso** e defina o que o grupo pode fazer por tipo de documento e campo (consulte [Controle de Acesso](access-control.md)).

<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-pt.png" alt="Caixa de diálogo Criar novo grupo com um nome de grupo que contém um espaço e um ponto de exclamação e a mensagem Espaços e caracteres especiais não são permitidos"><figcaption><p>O nome do grupo aceita apenas letras, dígitos e sublinhados. Qualquer outro caractere é recusado com uma mensagem.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-pt.png" alt="Caixa de diálogo Adicionar usuário de um grupo com o campo Selecionar usuário e a opção Remover de outros grupos"><figcaption><p>Adicionar um usuário a um grupo. A opção <strong>Remover de outros grupos</strong> está em <strong>Não</strong> por padrão.</p></figcaption></figure>

Se um usuário não consegue ver um documento ou uma ação que deveria, consulte [Resolução de problemas](troubleshooting.md).

## Acesso às abas do menu

Os administradores veem uma secção **Abas do menu** no painel de detalhes do grupo. Define, para este grupo, que abas do menu os membros do grupo podem ver:

* Marque uma aba para a conceder a este grupo.
* Desmarque uma aba para a retirar deste grupo.
* Cada clique é salvo imediatamente; uma mensagem breve confirma-o.

Cada grupo é configurado individualmente, por isso dois grupos podem ver abas de menu diferentes. A lista contém apenas abas que um administrador pode entregar a um grupo, atualmente o **Painel de análise**.

{% hint style="info" %}
**Vazio = apenas administradores da organização.** Se nenhuma aba estiver marcada para um grupo, os membros desse grupo não veem nenhuma das abas restritas; apenas os administradores da organização mantêm acesso a elas.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Detalhes do grupo com a secção Abas do menu"><figcaption><p><em>Imagem · inglês</em> — Selecionar um grupo abre os seus detalhes, incluindo a secção <strong>Abas do menu</strong>.</p></figcaption></figure>

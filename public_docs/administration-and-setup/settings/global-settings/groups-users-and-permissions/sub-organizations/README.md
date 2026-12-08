# Suborganizações

As suborganizações permitem dividir uma organização do DocBits em partes, por exemplo por departamento, local ou unidade de negócio, para que usuários e documentos possam ser mantidos separados. Use-as em configurações com várias entidades, em que cada unidade deve trabalhar apenas com os seus próprios documentos. Abra-as em **Configurações → Organização e Acesso → Suborganizações**. A página está disponível apenas para administradores.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/sub_organizations/v1/pt.mp4" %}

<figure><img src="../../../../../.gitbook/assets/sub_organizations.png" alt="Lista de suborganizações com as colunas Nome, Descrição e Ações e o botão Novo"><figcaption><p>Configurações → Organização e Acesso → Suborganizações.</p></figcaption></figure>

## Suborganizações ou grupos?

| Use… | Quando quiser… |
|---|---|
| **Suborganizações** | Separar pessoas e documentos por unidade da empresa. Um usuário trabalha numa suborganização de cada vez e vê os documentos dessa unidade. |
| **[Grupos e Permissões](../groups-and-permissions/README.md)** | Controlar o que os usuários podem fazer (ver, editar, aprovar, excluir) e a que documentos podem aceder dentro da organização. |

Os dois podem ser combinados. Não crie uma suborganização apenas para restringir o que uma função pode fazer; use um grupo para isso.

## Principais vantagens

* **Organização estruturada**: agrupe usuários e documentos por departamento, local ou unidade de negócio.
* **Atribuição clara**: um usuário vê os documentos da suborganização a que está atribuído. As suborganizações não têm direitos próprios; o que um usuário pode fazer define-se com [Grupos e Permissões](../groups-and-permissions/README.md).

## Lista de suborganizações

| Coluna | Descrição |
|--------|-------------|
| **Nome** | O nome da suborganização. |
| **Descrição** | Uma breve descrição da finalidade da suborganização; mostrada como «-» se estiver vazia. |
| **Ações** | Menu da linha com **Gerenciar usuários**, **Editar** e **Excluir**. |

<figure><img src="../../../../../.gitbook/assets/sub-organizations-row-menu-20261207-pt.png" alt="Lista de suborganizações com o menu Ações da linha aberto, com Gerenciar usuários, Editar e Excluir"><figcaption><p>O menu <strong>Ações</strong> da linha com <strong>Gerenciar usuários</strong>, <strong>Editar</strong> e <strong>Excluir</strong>. Alguns nomes e descrições são marcadores de posição.</p></figcaption></figure>

Use a barra **Pesquisar Suborganização** para encontrar suborganizações pelo nome; a lista filtra enquanto digita. As colunas podem ser ordenadas e reordenadas arrastando; o DocBits memoriza a sua ordenação.

## Criar uma suborganização

1. Clique no botão **+ Novo** no canto superior direito.
2. Introduza o **Nome do campo** (o nome da suborganização, obrigatório) e, opcionalmente, uma **Descrição**.
3. Clique em **Salvar**.

Regras para o nome:

* O DocBits guarda o nome em **maiúsculas**, independentemente do que escrever («north» passa a NORTH).
* O formulário aceita letras, dígitos, sublinhados e espaços; outros caracteres, como um hífen, são rejeitados.
* O nome tem de ser único dentro da sua organização; caso contrário, o DocBits indica que já existe outra suborganização com este nome.
* O nome pode ter até 80 caracteres e a descrição até 255.

Criar uma suborganização apenas adiciona o nome e a descrição; não copia configurações nem documentos de outra unidade.

<figure><img src="../../../../../.gitbook/assets/s150-edit_user_in_sub_organization-pt.png" alt="Caixa de diálogo para criar uma suborganização com os campos Nome e Descrição"><figcaption><p>A caixa de diálogo para criar uma suborganização.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/sub-organization-create-error-20261207-pt.png" alt="Caixa de diálogo Criar nova suborganização com um hífen no nome e a mensagem de validação O campo pode conter apenas caracteres"><figcaption><p>Um nome com um caractere não permitido, aqui um hífen, é recusado com uma mensagem abaixo do campo.</p></figcaption></figure>

## Gerenciar os usuários de uma suborganização

Escolha **Gerenciar usuários** no menu **Ações** da linha para ver os usuários da suborganização. A caixa de diálogo tem um campo de pesquisa para o nome do usuário e um botão **Adicionar usuário**.

<figure><img src="../../../../../.gitbook/assets/manage_users_in_sub_organization-20261207.png" alt="Lista dos usuários de uma suborganização"><figcaption><p>Os usuários de uma suborganização.</p></figcaption></figure>

Para adicionar um usuário, selecione-o na caixa de diálogo **Adicionar usuário**. A opção **Remover de outras suborganizações** decide se o usuário é retirado das suas outras suborganizações ao mesmo tempo; deixe-a desligada se o usuário deve trabalhar em várias unidades.

<figure><img src="../../../../../.gitbook/assets/sub-organization-add-user-20261207-pt.png" alt="Caixa de diálogo Adicionar usuário sobre a lista de usuários de uma suborganização, com o campo Selecionar usuário e a opção Remover de outras suborganizações"><figcaption><p>Adicionar um usuário a uma suborganização. Os nomes na lista por trás da caixa de diálogo são marcadores de posição.</p></figcaption></figure>

Para retirar um usuário da suborganização, abra o menu da linha do usuário na caixa de diálogo e escolha **Excluir**. Isto remove apenas a atribuição; a conta do usuário permanece. As próprias contas de usuário (nome, direitos, estado ativo) são editadas na página [Usuários](../users/README.md).

## Editar ou excluir uma suborganização

* **Editar** no menu **Ações** da linha altera o **Nome** e a **Descrição**.
* **Excluir** pede confirmação antes de remover a suborganização. A suborganização é marcada como excluída e desaparece da lista, mas nada é movido ou excluído com ela: as atribuições de usuários, os documentos e a configuração não são migrados. Um usuário que trabalha atualmente na suborganização excluída volta para a organização principal. Não pode anular a exclusão nesta página, por isso verifique que usuários e documentos pertencem à unidade antes de a excluir.

## Mostrar opção de organização cruzada

Esta configuração é um interruptor na parte superior da página Suborganizações. Aplica-se a toda a organização e é salva imediatamente. Quando está ligada, é possível selecionar **CROSS** no seletor de organização (mostrado quando existem suborganizações) e o painel passa a mostrar documentos de todas as suborganizações numa vista combinada, em vez de apenas uma.

### Como usar Cross

1. Aceda ao **Painel**.
2. No canto superior direito, onde é possível alternar entre suborganizações, selecione **CROSS**.
3. A página é recarregada e apresenta os documentos de todas as suborganizações.
4. Para voltar à vista de uma única suborganização, selecione uma suborganização no seletor.

<figure><img src="../../../../../.gitbook/assets/cross_org_switcher.png" alt="Seletor de suborganizações cruzadas"><figcaption><p>Selecionar Cross no seletor de organização no canto superior direito</p></figcaption></figure>

Isto é útil para administradores que precisam de uma visão centralizada de todos os documentos da organização.

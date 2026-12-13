# Resolução de problemas de controle de acesso e permissões

Use esta página quando os usuários relatarem restrições inesperadas, como documentos em falta, campos que não podem ser editados ou ações negadas. Percorra primeiro a tabela rápida e depois a lista de verificação.

## Tabela rápida

| O que o usuário relata | Verificar primeiro |
|---|---|
| «Não vejo nenhum documento de um tipo» | O tipo de documento está **Habilitado** para um dos grupos do usuário e **Listar** e **Visualizar** não estão em **No Access** ([passo 3](#3-rever-as-permissoes-de-acesso-do-grupo)) |
| «Vejo alguns documentos, mas não outros» | O escopo **Owner** ou **Assignee** de **Listar**/**Visualizar** e se o documento está atribuído ao usuário ([passo 5](#5-verificar-as-atribuicoes-de-documentos)) |
| «Não consigo editar um campo» | O nível do campo é **Somente leitura** ou **Sem acesso** ([passo 4](#4-confirmar-as-permissoes-ao-nivel-do-campo)) |
| «Não consigo aprovar» | **Primeira/Segunda Aprovação** está definida e **Editar** e **Visualizar** também foram concedidos ([Controle de Acesso](access-control.md#a-aprovacao-tambem-requer-editar)) |
| «Nada está restringido para ninguém» | O interruptor de Grupos e Permissões está desligado, ou o usuário é administrador ([passo 1](#1-verificar-se-grupos-e-permissoes-esta-ativado)) |

## 1. Verificar se Grupos e Permissões está ativado

O Controle de Acesso só é aplicado enquanto o sistema de grupos estiver ligado.

* Abra **Configurações → Organização e Acesso → Grupos e Permissões**.
* Certifique-se de que o interruptor **Ativar/desativar grupos e permissões** na parte superior está ligado.
* Se estiver desligado, as permissões de grupo não são aplicadas. Lembre-se também de que **os administradores da organização ignoram sempre o Controle de Acesso**, por isso teste com um usuário não administrador.

## 2. Verificar as atribuições de grupo

* Em **Configurações → Organização e Acesso → Grupos e Permissões**, selecione o grupo no navegador.
* Confirme que o usuário é membro do grupo esperado.
* Um usuário que não pertence a nenhum grupo fica limitado aos documentos que carregou ou que lhe foram atribuídos. Se o usuário pertencer a vários grupos, aplica-se a permissão mais alta por ação.

## 3. Rever as permissões de acesso do grupo

O acesso é concedido por tipo de documento e por ação.

* Abra o menu **⋮** do grupo e escolha **Gerenciar controle de acesso**.
* Verifique o tipo de documento (por exemplo Invoice ou Purchase Order): o seu selo **Acesso** está **HABILITADO**? Os tipos de documento novos começam como **Desabilitado** com **No Access**.
* Verifique as ações **Listar**, **Visualizar**, **Editar**, **Excluir**, **Atualização em Massa**, **Primeira Aprovação** e **Segunda Aprovação**.
* Verifique o escopo de cada ação: **No Access**, **Everyone**, **Owner**, **Assignee** ou **Owner & Assignee**. Um escopo **Owner** ou **Assignee** só funciona para documentos que o usuário carregou ou que lhe foram atribuídos.

## 4. Confirmar as permissões ao nível do campo

* No Controle de Acesso do grupo, clique na linha do tipo de documento e abra o painel **Permissões de Campo**.
* Verifique se o campo está em **Leitura/Escrita**, **Somente leitura**, **Aprovação** ou **Sem acesso**. Ajuste-o de acordo com a função do usuário.

## 5. Verificar as atribuições de documentos

Se uma ação estiver definida como **Owner**, **Assignee** ou **Owner & Assignee**, os usuários só veem ou tratam documentos que carregaram ou que lhes foram atribuídos, ou a um dos seus grupos. Abra o documento como administrador e verifique ou altere a atribuição na vista de detalhes do documento. Consulte [Ativar Permissões](activating-permissions.md#limitar-os-usuarios-aos-seus-proprios-documentos-ou-aos-atribuidos).

## 6. Comparar com um usuário que funciona

Inicie sessão como um usuário de um grupo com acesso confirmado e compare que documentos e ações estão disponíveis. Isto mostra se o problema é específico de um usuário, de um grupo ou de toda a organização.

## 7. Alterar permissões com cuidado

Se as permissões foram alteradas recentemente ou se usuários mudaram de grupo, verifique se as configurações de Controle de Acesso ainda correspondem à nova estrutura de grupos.

{% hint style="warning" %}
Não experimente com permissões amplas num grupo em produção. Crie um grupo de teste e um usuário de teste para experimentar alterações, ou use uma organização de teste, porque um grupo com permissões amplas dá aos seus membros acesso a documentos reais.
{% endhint %}

**Porque posso ler mas não aprovar?** · [Ligações e acesso](../../../../../practice/50-cases.md#set-4)

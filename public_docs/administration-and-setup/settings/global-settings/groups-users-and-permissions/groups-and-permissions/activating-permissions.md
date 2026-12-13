# Ativar Permissões

O sistema de permissões baseado em grupos é ligado ou desligado com um único interruptor, **Ativar/desativar grupos e permissões**, na parte superior de **Configurações → Organização e Acesso → Grupos e Permissões**. O interruptor afeta de uma só vez todos os usuários da organização e é salvo imediatamente, por isso decida com cuidado quando o alterar.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
Tutorial de grupos e permissões do DocBits: definir funções dos utilizadores, direitos de acesso e proteger a sua área de trabalho
{% endembed %}

| | Ligado | Desligado |
|---|---|---|
| Lista de grupos na página | Mostrada; pode criar grupos e definir permissões | Não mostrada |
| Acesso dos usuários | Os usuários sem direitos de administrador recebem apenas o que os seus grupos permitem; se um usuário estiver em vários grupos, aplica-se a permissão mais alta por ação | As permissões de grupo não são aplicadas; todos os usuários têm acesso total |
| Administradores da organização | Nunca restringidos | Nunca restringidos |

## Ativar o sistema de permissões

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Página Grupos e Permissões com o interruptor de ativação ligado e a lista de grupos"><figcaption><p>O interruptor de ativação na parte superior da página está ligado; os grupos são listados abaixo dele.</p></figcaption></figure>

* Quando o sistema de permissões está ativado, as permissões de acesso de usuários e grupos são aplicadas.
* Os usuários só têm acesso ao que as permissões dos seus grupos permitem explicitamente.
* Os administradores gerenciam as permissões por grupo e garantem que apenas pessoas autorizadas possam ver ou editar os dados.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Página de Controle de Acesso de um grupo com Acesso, Listar, Visualizar, Editar, Excluir, Atualização em Massa e níveis de aprovação por tipo de documento"><figcaption><p>A matriz de permissões de um grupo (consulte <a href="access-control.md">Controle de Acesso</a>).</p></figcaption></figure>

{% hint style="warning" %}
Antes de ativar o sistema numa organização em produção, configure primeiro os grupos e as suas permissões e teste-os com um usuário de teste sem direitos de administrador. Um tipo de documento que nenhum grupo tenha habilitado não está disponível para usuários não administradores. Um usuário que não pertence a nenhum grupo fica limitado, no painel, aos documentos que carregou ou que lhe foram atribuídos, por isso verifique se cada usuário está no grupo certo.
{% endhint %}

## Limitar os usuários aos seus próprios documentos ou aos atribuídos

Não existe um interruptor separado para isto. No [Controle de Acesso](access-control.md) do grupo, defina o escopo de uma ação como **Listar** ou **Visualizar** como **Owner**, **Assignee** ou **Owner & Assignee**. Os membros passam então a ver ou tratar apenas documentos que carregaram ou que lhes foram atribuídos, ou a um dos seus grupos. Os documentos que ninguém atribuiu ficam invisíveis para esses membros, por isso verifique o seu processo de atribuição antes de usar estes escopos.

## Desativar o sistema de permissões

* Quando o sistema de permissões está desligado, as configurações dos grupos permanecem guardadas mas não são aplicadas, e todos os usuários têm acesso total.
* Isto pode ser útil quando é temporariamente necessária uma colaboração aberta.
* O risco de fuga de dados ou de acesso não autorizado aumenta, porque os usuários podem conseguir abrir informações sensíveis que não estão autorizados a ver.

Ativar ou desativar o sistema de permissões é uma decisão importante, baseada nos seus requisitos de segurança e na forma de trabalhar da sua organização. Onde a privacidade e o controle de acesso são críticos, deixe o sistema ativado. Desligue-o apenas temporariamente e com cautela.

## Páginas relacionadas

* [Controle de Acesso](access-control.md) para a matriz de permissões.
* [Resolução de problemas](troubleshooting.md) se os usuários não conseguirem ver documentos ou ações.

**Como ativo permissões de grupo?** · [Operação e entrega](../../../../../practice/50-cases.md#set-9)

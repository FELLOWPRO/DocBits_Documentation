# Grupos, usuários e permissões

Estas três áreas respondem a três perguntas diferentes: **quem** pode iniciar sessão (Usuários), **em que unidade da empresa** trabalha (Suborganizações) e **o que** pode fazer e ver (Grupos e Permissões). Todas se encontram em **Configurações → Organização e Acesso**.

| Se precisa de… | Abra… |
| --- | --- |
| Adicionar ou editar a conta de uma pessoa, atribuir ou retirar direitos de administrador | **Configurações → Organização e Acesso → Usuários**; leia [Usuários](users/README.md). |
| Separar pessoas e documentos por unidade da empresa | **Configurações → Organização e Acesso → Suborganizações**; leia [Suborganizações](sub-organizations/README.md). |
| Controlar o que uma equipe pode ver e fazer, por tipo de documento e campo | **Configurações → Organização e Acesso → Grupos e Permissões**; leia [Grupos e Permissões](groups-and-permissions/README.md). |

## Vídeo: criar um grupo e testar o acesso aos documentos

Com as permissões de grupo já ativadas, o vídeo cria um grupo de revisão isolado e adiciona um usuário de teste sem direitos de administrador. O grupo pode listar, consultar e editar faturas atribuídas; a exclusão, as alterações em massa e as aprovações permanecem indisponíveis. Depois de salvar e reabrir as configurações, o usuário comum vê a fatura atribuída e não vê um documento de controle não atribuído.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/pt.mp4" %}

[Ver com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/groups-permissions-admin/v1/pt.html)

## Se um usuário não consegue ver um documento ou uma ação

Verifique primeiro a conta do usuário e a organização. Depois, verifique as permissões de grupo do usuário: consulte [Controle de acesso](groups-and-permissions/access-control.md) e [Resolução de problemas](groups-and-permissions/troubleshooting.md). Use uma conta de teste sem privilégios de administrador para confirmar o acesso que um usuário comum realmente terá antes de alterar uma organização em produção, porque os administradores nunca são restringidos pelas permissões de grupo. Ativar ou desativar todo o sistema de permissões é descrito em [Ativar permissões](groups-and-permissions/activating-permissions.md).

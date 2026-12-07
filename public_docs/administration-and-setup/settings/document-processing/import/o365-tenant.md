# Ligar uma caixa de correio Microsoft 365 com a sua própria aplicação Entra (Tenant)

Use este guia para ligar uma caixa de correio Microsoft 365 da organização através de uma aplicação Microsoft Entra que registe e controle por si (**OAuth Office365 - Tenant**). Isto difere da opção padrão **OAuth Office365**, em que um utilizador inicia sessão com um código de dispositivo e não é necessária nenhuma aplicação Entra própria; consulte [Import](README.md#adicionar-nova-ligacao-oauth-office365). Um administrador precisa de acesso ao tenant Entra pretendido e à organização DocBits correspondente. Combine a caixa de correio, o destino dos documentos e o responsável pelas credenciais antes de ativar a importação.

## 1. Preparar a aplicação Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

No [Microsoft Entra admin center](https://entra.microsoft.com/), abra **Identity → Applications → App registrations → New registration** no tenant pretendido. Escolha um nome reconhecível e o tipo de conta aprovado pelo seu administrador de identidade. Uma aplicação usada apenas dentro da sua organização usa normalmente a opção de conta de tenant único. Anote o **Directory (tenant) ID** e o **Application (client) ID**. Siga as [instruções de registo atuais](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) da Microsoft para os passos no portal.

O formulário de tenant do DocBits pede um segredo de cliente. Em **Certificates & secrets**, crie o segredo segundo a política de validade aprovada e anote o seu **Value** enquanto estiver disponível. Guarde-o em segurança e atribua a responsabilidade pela rotação antes de expirar. Introduza este Value em **Client App Value** no DocBits. Mantenha os segredos fora de capturas de ecrã, tickets e documentação.

Mantenha desativados os fluxos de cliente público (public-client flows) para esta configuração baseada em segredo, a menos que o seu administrador de identidade tenha estabelecido um requisito separado. As [orientações da Microsoft sobre tipos de cliente](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) explicam porque é que as aplicações de cliente público não podem guardar segredos de aplicação com segurança.

## 2. Aprovar a permissão e o âmbito da caixa de correio

Peça ao administrador do Microsoft 365 que aprove as operações de correio e o âmbito da caixa de correio para esta aplicação. A **permissão de aplicação Mail.ReadWrite** do Microsoft Graph permite aceder ao correio e alterá-lo sem um utilizador com sessão iniciada e exige consentimento do administrador. Mail.ReadWrite não concede permissão para enviar correio; as funcionalidades de envio exigem uma revisão de permissões separada.

{% hint style="warning" %}
Uma concessão de aplicação Mail.ReadWrite sem restrições abrange as caixas de correio de toda a organização. Restrinja-a à caixa de correio pretendida antes de ativar a origem.
{% endhint %}

Consulte a [referência de permissões do Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Reveja o acesso restrito a caixas de correio com o administrador do Exchange, usando o [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). As concessões de permissões do Entra e as concessões de RBAC do Exchange combinam-se: adicionar apenas uma concessão RBAC restrita não reduz uma concessão Entra existente que abranja todo o tenant. Peça ao administrador que confirme o acesso efetivo à caixa de correio pretendida antes de ativar a origem.

## 3. Configurar a ligação de tenant no DocBits

Abra **Settings** → **Document Processing** → **Import** → **Email Import** na organização DocBits pretendida e selecione **New**.

<figure><img src="../../../../.gitbook/assets/dbdc-179-email-overview-en-20261030.png" alt="Secção Email Import atual em inglês com New, o controlo do registo de importação e os cabeçalhos da tabela; os dados da tabela e o endereço de entrada gerado estão cobertos."><figcaption><p>New abre o assistente de configuração de e-mail. Os dados existentes da tabela e o endereço de entrada gerado estão cobertos nesta imagem da documentação.</p></figcaption></figure>

Selecione **OAuth Office365 - Tenant** em **Protocol** e escolha **Document Routing** para o destino pretendido. Preencha os campos de tenant fornecidos pelo seu administrador:

| Campo no DocBits | Introduza                                                             |
| ---------------- | --------------------------------------------------------------------- |
| Tenant ID        | Directory (tenant) ID do tenant Entra pretendido.                     |
| Client App ID    | Application (client) ID da aplicação registada.                       |
| Client App Value | O Value do segredo de cliente desse registo.                          |
| Tenant Type      | O ambiente cloud do tenant, por exemplo Commercial ou GCC High. Selecione o valor que corresponde à sua cloud Microsoft 365; a lista pendente no DocBits mostra os tipos disponíveis. |

<figure><img src="../../../../.gitbook/assets/dbdc-198-email-tenant-wizard-en-20261030.png" alt="Assistente atual em inglês com OAuth Office365 - Tenant, encaminhamento DocBits, três campos de credenciais em branco, tipo de tenant Commercial, Test connection e Save."><figcaption><p>A variante Tenant tem o seu próprio formulário de credenciais. Este exemplo usa a rota DocBits e o tipo de tenant Commercial; os três campos de credenciais estão em branco. Test connection e Save não foram usados nesta captura para a documentação.</p></figcaption></figure>

Use **Test connection** com as credenciais autorizadas do tenant antes de **Save**. O teste contacta o serviço configurado; Save submete a configuração do tenant. Um teste de ligação bem-sucedido não prova que uma mensagem ou um documento foi importado. Se estiver apenas a inspecionar o formulário, use **Cancel** ou o controlo de fechar.

## 4. Verificar a origem guardada

Numa implementação autorizada, use uma caixa de correio de teste designada e um anexo de exemplo inofensivo. Depois de guardar a origem, envie uma mensagem de teste para essa caixa de correio, inspecione a lista Email Import e os registos de importação e confirme que o documento chega ao destino selecionado. Reveja com o administrador, conforme necessário, as opções de caixas de correio partilhadas e de movimentação de mensagens. Registe a rota, a caixa de correio e o responsável pela validade do segredo no runbook interno, sem o segredo.

# Ligar uma caixa de correio Microsoft 365 com a sua própria aplicação Entra (Tenant)

Use este guia para ligar uma caixa de correio Microsoft 365 da organização através de uma aplicação Microsoft Entra que registe e controle por si (**OAuth Office365 - Tenant**). Isto difere da opção padrão **OAuth Office365**, em que um utilizador inicia sessão com um código de dispositivo e não é necessária nenhuma aplicação Entra própria; consulte [Import](README.md#adicionar-nova-ligacao-oauth-office365). Um administrador precisa de acesso ao tenant Entra pretendido e à organização DocBits correspondente. Combine a caixa de correio, o destino dos documentos e o responsável pelas credenciais antes de ativar a importação.

## 1. Preparar a aplicação Entra <a href="#register-app-on-azure-a-d" id="register-app-on-azure-a-d"></a>

No [Microsoft Entra admin center](https://entra.microsoft.com/), abra **Identity → Applications → App registrations → New registration** no tenant pretendido. Escolha um nome reconhecível e o tipo de conta aprovado pelo seu administrador de identidade. Uma aplicação usada apenas dentro da sua organização usa normalmente a opção de conta de tenant único. Anote o **Directory (tenant) ID** e o **Application (client) ID**. Siga as [instruções de registo atuais](https://learn.microsoft.com/en-us/graph/auth-register-app-v2) da Microsoft para os passos no portal.

O formulário de tenant do DocBits pede um segredo de cliente. Em **Certificates & secrets**, crie o segredo segundo a política de validade aprovada e anote o seu **Value** enquanto estiver disponível. Guarde-o em segurança e atribua a responsabilidade pela rotação antes de expirar. Introduza este valor em **Valor do aplicativo do cliente** no DocBits. Mantenha os segredos fora de capturas de ecrã, tickets e documentação.

Mantenha desativados os fluxos de cliente público (public-client flows) para esta configuração baseada em segredo, a menos que o seu administrador de identidade tenha estabelecido um requisito separado. As [orientações da Microsoft sobre tipos de cliente](https://learn.microsoft.com/en-us/entra/identity-platform/msal-client-applications) explicam porque é que as aplicações de cliente público não podem guardar segredos de aplicação com segurança.

## 2. Aprovar a permissão e o âmbito da caixa de correio

Peça ao administrador do Microsoft 365 que aprove as operações de correio e o âmbito da caixa de correio para esta aplicação. A **permissão de aplicação Mail.ReadWrite** do Microsoft Graph permite aceder ao correio e alterá-lo sem um utilizador com sessão iniciada e exige consentimento do administrador. Mail.ReadWrite não concede permissão para enviar correio; as funcionalidades de envio exigem uma revisão de permissões separada.

{% hint style="warning" %}
Uma concessão de aplicação Mail.ReadWrite sem restrições abrange as caixas de correio de toda a organização. Restrinja-a à caixa de correio pretendida antes de ativar a origem.
{% endhint %}

Consulte a [referência de permissões do Microsoft Graph](https://learn.microsoft.com/en-us/graph/permissions-reference#mailreadwrite).

Reveja o acesso restrito a caixas de correio com o administrador do Exchange, usando o [RBAC for Applications](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac). As concessões de permissões do Entra e as concessões de RBAC do Exchange combinam-se: adicionar apenas uma concessão RBAC restrita não reduz uma concessão Entra existente que abranja todo o tenant. Peça ao administrador que confirme o acesso efetivo à caixa de correio pretendida antes de ativar a origem.

## 3. Configurar a ligação de tenant no DocBits

Abra **Configurações** → **Processamento de Documentos** → **Importar** → **Importação de e-mail** na organização DocBits pretendida e selecione **Novo**.

<figure><img src="../../../../.gitbook/assets/import-email-list-20261207-pt.png" alt="Cartão Importação de e-mail com Novo, o botão de log e a lista de ligações"><figcaption><p>O cartão <strong>Importação de e-mail</strong>: <strong>Novo</strong> inicia o assistente de ligação. Os nomes das caixas de correio e os endereços são valores de exemplo.</p></figcaption></figure>

Em **Protocolo**, selecione **OAuth Office365 - Tenant**. Escolha o destino em **Roteamento de Documentos**. Em **Configuração do locatário do Azure**, introduza os dados fornecidos pelo seu administrador. Neste formulário, «locatário» e «tenant» referem-se à mesma entidade do Microsoft Entra.

| Campo no DocBits | Introduza                                                             |
| ---------------- | --------------------------------------------------------------------- |
| ID do tenant        | Directory (tenant) ID do tenant Entra pretendido.                     |
| ID do aplicativo do cliente    | Application (client) ID da aplicação registada.                       |
| Valor do aplicativo do cliente | O valor (Value) do segredo de cliente desse registo.                          |
| Tipo de tenant      | O ambiente cloud do tenant, por exemplo Comercial (Commercial) ou GCC High. Selecione o valor que corresponde à sua cloud Microsoft 365; a lista pendente no DocBits mostra os tipos disponíveis. |

<figure><img src="../../../../.gitbook/assets/o365-tenant-wizard-pt-20270102.png" alt="Formulário OAuth Office365 - Tenant com três campos de credenciais em branco e os botões Teste de conexão, Salvar e Cancelar."><figcaption><p>Neste exemplo, o destino dos documentos é o DocBits e o tipo de tenant selecionado é Comercial. Os três campos de credenciais estão em branco.</p></figcaption></figure>

Clique em **Teste de conexão** para contactar o serviço configurado com as credenciais autorizadas do tenant. Se o teste for bem-sucedido, clique em **Salvar** para guardar a configuração. O teste por si só não confirma a importação de uma mensagem ou de um documento. Se quiser apenas consultar o formulário, clique em **Cancelar** ou feche a janela.

## 4. Verificar a origem guardada

Numa implementação autorizada, use uma caixa de correio de teste designada e um anexo de exemplo inofensivo. Depois de guardar a origem, envie uma mensagem de teste para essa caixa de correio, inspecione a lista Importação de e-mail e os registos de importação e confirme que o documento chega ao destino selecionado. Reveja com o administrador, conforme necessário, as opções de caixas de correio partilhadas e de movimentação de mensagens. Registe a rota, a caixa de correio e o responsável pela validade do segredo no runbook interno, sem o segredo.

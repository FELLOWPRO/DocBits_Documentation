# Configuração do Identity Service Provider

As **Configurações do Provedor de Serviços de Identidade** indicam ao DocBits qual fornecedor de identidade (IdP) autentica os seus usuários. Configure-as depois de ter registado o DocBits no seu IdP, porque o arquivo de metadados do IdP de que precisa aqui só está disponível nessa altura. A secção aplica-se a qualquer fornecedor SAML, por exemplo Microsoft Entra ID ou Infor OS Portal.

**Onde:** Configurações → Sistema e Administração → Integração e SSO → Configurações do Provedor de Serviços de Identidade. Precisa de acesso de administrador.

<figure><img src="../../../../.gitbook/assets/image (199).png" alt="Configurações do Provedor de Serviços de Identidade com o campo ID do tenant, a linha Carregar arquivo com o botão Importar e o botão Configurar"><figcaption><p>Configurações do Provedor de Serviços de Identidade: ID do tenant, arquivo de metadados e Configurar.</p></figcaption></figure>

## Campos

| Campo | O que introduzir |
| --- | --- |
| **ID do tenant** | O identificador do tenant do seu fornecedor de identidade, por exemplo o ID do tenant da Microsoft ou o ID do tenant da Infor. |
| **Carregar arquivo** | Os metadados XML SAML exportados do seu fornecedor de identidade. Use **Importar** para selecionar o arquivo. |
| **Configurar** | Carrega o arquivo juntamente com o ID do tenant e salva a configuração. |

## Passos

1. Registe o DocBits no seu fornecedor de identidade com os valores de **Configurações do provedor de serviços SSO** (ID da entidade, URL do SSO, URL SLO, ou os metadados do provedor de serviços transferidos).
2. Exporte os metadados XML SAML do fornecedor de identidade.
3. No DocBits, introduza o **ID do tenant**, selecione o arquivo XML com **Importar** e selecione **Configurar**. Um ID do tenant sozinho não é suficiente; selecione o arquivo antes de escolher **Configurar**.
4. Teste o início de sessão com um usuário atribuído.

Não carregue aqui os metadados do provedor de serviços do DocBits. Eles descrevem o DocBits, não o seu fornecedor de identidade.

{% hint style="warning" %}
Um ID do tenant ou um arquivo de metadados errado pode impedir os usuários de iniciar sessão através do SSO. Mantenha uma sessão de administrador aberta enquanto configura e testa, e teste com um usuário antes de informar todos.
{% endhint %}

Para os procedimentos completos, consulte [SSO do Microsoft Entra](configuring-single-sign-on-sso/sso-configuration/azure-sso.md) e [Infor OS Portal V2](configuring-single-sign-on-sso/sso-configuration/v2.md). As notas gerais encontram-se em [Configurar o início de sessão único (SSO)](configuring-single-sign-on-sso/README.md) e [Resolução de Problemas Comuns](troubleshooting-common-issues.md).

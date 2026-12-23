# Integração e SSO

A página **Integration & SSO** é onde os administradores permitem que outros sistemas e provedores de identidade se conectem ao DocBits: as **API keys** dão a scripts, ao seu ERP ou a aplicações parceiras acesso sem que um usuário inicie sessão, e o **single sign-on (SSO)** permite que os seus usuários iniciem sessão com o login da empresa. Abra-a em **Settings → System & Administration → Integration & SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-en.png" alt="Integration and SSO page with the sections API Key, ID, SSO Service Provider Settings and Identity Service Provider Settings"><figcaption><p>A página Integration & SSO.</p></figcaption></figure>

| Seção da página | Para que serve | Detalhes |
|---|---|---|
| **API Key** | Criar, nomear, editar, revogar e excluir as chaves que outros sistemas usam para chamar a API do DocBits | [Gerenciar API keys](api-key-management.md), [Chamadas à API e exemplos](api-calls-and-examples.md) |
| **ID** | Mostra o seu **Org ID** e o **Sub Org ID** da suborganização em que está trabalhando. Você precisa deles quando contata o suporte ou quando uma integração pede a sua organização | abaixo |
| **SSO Service Provider Settings** | Os valores do DocBits (Entity ID, SSO Url, SLO Url, certificado, metadados) que você fornece ao seu provedor de identidade. Visível para os administradores | [Configurar o single sign-on (SSO)](configuring-single-sign-on-sso/README.md) |
| **Identity Service Provider Settings** | Onde você insere o Tenant ID e envia o XML de metadados do seu provedor de identidade. Visível para os administradores | [Configurar o Identity Service Provider](identity-service-provider-configuration.md) |

## ID

| Campo | Descrição |
|-------|-------------|
| **Org ID** | O identificador único da sua organização. |
| **Sub Org ID** | O ID da suborganização selecionada no momento. Ele muda quando você troca de suborganização. |

## Planejar uma integração

Antes de configurar uma integração, identifique quais sistemas precisam trocar dados e quais workflows você quer automatizar. Use uma API key por sistema, para poder desativar uma sem perturbar as outras. Consulte [Gerenciar API keys](api-key-management.md) e [Resolver problemas comuns](troubleshooting-common-issues.md).

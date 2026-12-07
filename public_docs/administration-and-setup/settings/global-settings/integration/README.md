# Integração e SSO

A página **Integração e SSO** é onde os administradores permitem que outros sistemas e fornecedores de identidade se liguem ao DocBits: as **chaves de API** dão acesso a scripts, ao seu ERP ou a aplicações de parceiros sem que um usuário inicie sessão, e o **início de sessão único (SSO)** permite que os seus usuários iniciem sessão com o login da empresa. Abra-a em **Configurações → Sistema e Administração → Integração e SSO**.

<figure><img src="../../../../.gitbook/assets/prior-t010-pt.png" alt="Página Integração e SSO com as secções Chave de API, ID, Configurações do provedor de serviços SSO e Configurações do Provedor de Serviços de Identidade"><figcaption><p>A página Integração e SSO.</p></figcaption></figure>

| Secção da página | Para que serve | Detalhes |
|---|---|---|
| **Chave de API** | Criar, nomear, editar, revogar e excluir as chaves que outros sistemas usam para chamar a API do DocBits | [Gestão de chaves API](api-key-management.md), [Chamadas de API e Exemplos](api-calls-and-examples.md) |
| **ID** | Mostra o seu **ID da organização** e o **ID da suborganização** da suborganização em que está a trabalhar. Precisa deles quando contacta o suporte ou quando uma integração pede a sua organização | abaixo |
| **Configurações do provedor de serviços SSO** | Os valores do DocBits (ID da entidade, URL do SSO, URL SLO, certificado, metadados) que fornece ao seu fornecedor de identidade. Visível para administradores | [Configurar o início de sessão único (SSO)](configuring-single-sign-on-sso/README.md) |
| **Configurações do Provedor de Serviços de Identidade** | Onde introduz o ID do tenant e carrega os metadados XML do seu fornecedor de identidade. Visível para administradores | [Configuração do fornecedor de serviços de identidade](identity-service-provider-configuration.md) |

## ID

| Campo | Descrição |
|-------|-------------|
| **ID da organização** | O identificador único da sua organização. |
| **ID da suborganização** | O ID da suborganização atualmente selecionada. Muda quando troca de suborganização. |

## Planear uma integração

Antes de configurar uma integração, identifique que sistemas precisam de trocar dados e que fluxos de trabalho pretende automatizar. Use uma chave de API por sistema, para poder desligar uma sem perturbar as outras. Consulte [Resolução de problemas comuns](troubleshooting-common-issues.md).

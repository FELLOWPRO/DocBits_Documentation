# Configurar o início de sessão único (SSO)

Com o início de sessão único, os seus usuários iniciam sessão no DocBits com o login da empresa, em vez de uma senha DocBits separada. O DocBits atua como fornecedor de serviços SAML (SP); o seu fornecedor de identidade (IdP) garante a identidade do usuário. Configura os dois lados: fornece ao seu IdP os valores do DocBits e fornece ao DocBits os metadados do seu IdP.

Precisa de acesso de administrador ao DocBits e ao seu fornecedor de identidade. Apenas os administradores do DocBits veem as secções de SSO.

{% hint style="warning" %}
Mantenha disponível um início de sessão de administrador existente até um usuário de teste ter iniciado sessão com sucesso através do SSO. Uma configuração errada pode impedir os usuários de iniciar sessão.
{% endhint %}

{% hint style="success" %}
**Recomendado:** deixe o assistente guiá-lo. Mostra cada valor, verifica o ficheiro do fornecedor, aguarda um início de sessão de teste e ajuda a proteger o início de sessão: [Configurar o SSO com o Assistente de Configurações](set-up-sso-with-the-assistant.md).
{% endhint %}

## Escolher o seu fornecedor de identidade

| O seu fornecedor de identidade | Guia |
|---|---|
| Microsoft Entra ID | [SSO do Microsoft Entra](sso-configuration/azure-sso.md) |
| Infor Ming.le Portal V1 (com Infor ERP / SAP ou uma interface M3 mais antiga) | [Infor Ming.le Portal V1](sso-configuration/v1.md) |
| Infor OS Portal V2 (o portal Infor mais recente) | [Infor OS Portal V2](sso-configuration/v2.md) |
| Outro fornecedor de identidade SAML 2.0 | Siga os passos gerais abaixo e a [Configuração do fornecedor de serviços de identidade](../identity-service-provider-configuration.md) |

Se não tiver a certeza de que o seu tenant Infor usa o Ming.le Portal V1 ou o mais recente Infor OS Portal V2, pergunte ao seu administrador Infor antes de começar.

## Abrir as configurações de SSO

Inicie sessão no DocBits como administrador e abra **Configurações → Sistema e Administração → Integração e SSO**. A página tem duas secções de SSO: **Configurações do provedor de serviços SSO** (os valores do DocBits para o seu IdP) e **Configurações do Provedor de Serviços de Identidade** (onde carrega os metadados do seu IdP).

<figure><img src="../../../../../.gitbook/assets/site-extra-sso-settings-pt.png" alt="Configurações do provedor de serviços SSO com os campos só de leitura ID da entidade, URL SLO e URL do SSO, um botão de cópia para cada campo e os botões Baixar Certificado e Baixar metadados"><figcaption><p>Configurações do provedor de serviços SSO. Use os valores da sua própria organização.</p></figcaption></figure>

## Passos gerais

1. **Leia os valores do provedor de serviços do DocBits.** O DocBits mostra **ID da entidade**, **URL do SSO** e **URL SLO** como valores só de leitura. Copie-os, ou use os metadados do SP, ao configurar a aplicação DocBits no seu IdP. Não introduza valores de substituição nestes campos do DocBits. O **ID da entidade** identifica o fornecedor de serviços; a **URL do SSO** é o ponto de ligação que recebe a resposta SAML (a URL de resposta ou ACS); a **URL SLO** é o ponto de ligação do fim de sessão único. Não confunda as URLs de SSO e SLO.
2. **Transfira o certificado e os metadados se o seu IdP precisar deles.** **Baixar Certificado** e **Baixar metadados** descrevem o DocBits como fornecedor de serviços. São distintos dos metadados do IdP que carrega no DocBits no passo 4.
3. **Configure o IdP.** No seu IdP, configure o DocBits com os valores do passo 1 ou com os metadados do SP transferidos. Use o ID do tenant do DocBits se o seu fornecedor o exigir.
4. **Carregue os metadados do IdP no DocBits.** Exporte os metadados XML SAML da aplicação configurada a partir do seu IdP. Em **Configurações do Provedor de Serviços de Identidade**, introduza o **ID do tenant**, selecione o arquivo XML em **Carregar arquivo** e clique em **Configurar**. Não carregue em seu lugar os metadados do SP do DocBits transferidos.
5. **Teste.** Verifique se um usuário de teste consegue iniciar sessão no DocBits através do IdP. Teste o fim de sessão único apenas se o seu IdP e o DocBits o suportarem e estiver configurado em ambos os lados. Terminar a sessão no DocBits não termina, por si só, a sessão do usuário em todas as outras aplicações ligadas.

## Recomendações

* **Mantenha um início de sessão de administrador funcional** enquanto configura e testa o SSO, e teste com um usuário atribuído antes de mudar todos.
* **Restrinja os usuários ao SSO** quando ele estiver funcionando, se não devem mais usar uma senha do DocBits. Consulte [Login somente com SSO](../../company-information/sso-only-sign-in.md).
* **Acompanhe a validade do certificado e dos metadados** no seu fornecedor de identidade. Quando o certificado for renovado, exporte os novos metadados e importe-os novamente em Configurações do Provedor de Serviços de Identidade.
* **Trate certificados e metadados como confidenciais** e guarde-os onde apenas os administradores lhes possam aceder.
* **Registe as alterações** às configurações de SSO (quem, quando, que arquivo de metadados) para poder voltar à configuração anterior, se necessário.

## Páginas relacionadas

* [Configuração do fornecedor de serviços de identidade](../identity-service-provider-configuration.md)
* [Resolução de Problemas Comuns](../troubleshooting-common-issues.md)

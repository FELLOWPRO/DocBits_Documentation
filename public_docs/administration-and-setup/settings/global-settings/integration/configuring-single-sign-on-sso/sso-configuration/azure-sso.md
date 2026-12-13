---
description: Inicie sessão no DocBits através do Microsoft Entra ID com início de sessão único SAML.
---

# SSO do Microsoft Entra

Use este guia se a sua organização quer que os usuários iniciem sessão no DocBits através do Microsoft Entra ID. Precisa de um administrador tanto do DocBits como do tenant Microsoft Entra. Teste com um usuário atribuído antes de alterar o início de sessão para todos.

## 1. Obter os dados do provedor de serviços do DocBits

No DocBits, abra **Configurações → Sistema e Administração → Integração e SSO**. Em **Configurações do provedor de serviços SSO**, escolha **Baixar metadados** para obter o XML de metadados do provedor de serviços. Contém o ID da entidade, a URL do Assertion Consumer Service (ACS) e a URL de fim de sessão único necessários para a configuração do Entra. **Baixar Certificado** fornece o certificado do DocBits, caso o seu fornecedor de identidade o peça. Use o arquivo da sua própria organização e ambiente; a imagem oculta os valores específicos da organização.

Os botões de cópia junto a **ID da entidade**, **URL do SSO** e **URL SLO** copiam os valores apresentados. Antes de os usar, compare cada endereço completo com o XML transferido. Se um valor diferir, use o valor correspondente dos metadados e comunique a discrepância. Mantenha o esquema, o host e o caminho completos, incluindo qualquer prefixo de caminho.

<figure><img src="../../../../../../.gitbook/assets/dbdc-191-sso-settings-en-20261030.png" alt="Configurações de Integração e SSO do DocBits com ID da entidade, URLs de SSO e SLO, transferência de metadados, ID do tenant, importação de arquivo e Configurar"><figcaption><p><em>Imagem · inglês</em> — Configurações de SSO do DocBits: consulte os valores do provedor de serviços ou baixe os seus metadados e o certificado acima; selecione o XML do fornecedor de identidade e configure-o abaixo. Os valores específicos da organização estão ocultos.</p></figcaption></figure>

## 2. Criar a aplicação Microsoft Entra

No [centro de administração do Microsoft Entra](https://entra.microsoft.com/), crie uma **Enterprise application** com **New application → Create your own application** e a opção que não é da galeria. Abra **Single sign-on → SAML**. Em **Basic SAML Configuration**, use o ID da entidade dos metadados do DocBits (`EntityDescriptor` → `entityID`) como **Identifier (Entity ID)** da Microsoft. Use o endereço ACS (`AssertionConsumerService` → `Location`) como **Reply URL (ACS URL)**. Defina a URL de fim de sessão a partir de `SingleLogoutService` → `Location`, se a sua configuração o exigir. Verifique com o seu administrador de identidade qualquer URL de início de sessão adicional e os requisitos de claims.

Atribua um usuário ou grupo de teste em **Users and groups**. O [guia atual de configuração de SAML e atribuição de usuários](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso) da Microsoft mostra os passos do portal Entra e explica estes campos. A Microsoft mantém as capturas de tela do portal Entra.

## 3. Importar os metadados da Microsoft para o DocBits

Na configuração SAML da aplicação Entra, baixe o **Federation Metadata XML**. A Microsoft documenta este arquivo no seu [guia de metadados de federação](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/add-application-portal-setup-sso-rpsts#download-metadata-and-certificates-from-microsoft-entra). Volte a **Configurações → Sistema e Administração → Integração e SSO → Configurações do Provedor de Serviços de Identidade** no DocBits. Introduza o **ID do tenant** da Microsoft. Na linha **Carregar arquivo**, use **Importar** para selecionar o arquivo Federation Metadata XML e, depois, selecione **Configurar** para o carregar e salvar. Selecione o arquivo XML antes de escolher **Configurar**; um ID do tenant sozinho não é suficiente. Mantenha disponível um início de sessão de administrador funcional enquanto testa o SSO.

## 4. Testar o início de sessão

Peça ao usuário de teste atribuído que inicie uma nova sessão do navegador e inicie sessão com a conta Microsoft configurada. Verifique se o usuário chega à organização DocBits pretendida e tem o acesso esperado. Se o início de sessão falhar, compare o ID da entidade, a URL ACS, o tenant, as atribuições, os claims e os metadados nos dois sistemas antes de alterar a configuração.

**Guias relacionados** · [Configurar o início de sessão único (SSO)](../README.md) · [Conectar DocBits com Infor SSO](../../../../../../advanced-functions-and-tools/course/connect-docbits-with-infor-sso.md)

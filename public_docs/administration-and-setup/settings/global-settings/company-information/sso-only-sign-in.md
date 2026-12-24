# Login somente com SSO

## Visão geral

Você pode restringir usuários específicos ao **Single Sign-On (SSO)**. Um usuário restrito faz login pelo provedor de identidade da sua organização e não pode mais usar uma senha do DocBits, uma chave de acesso nem o login com Microsoft, Google ou LinkedIn.

Você decide isso para cada usuário. Todos os outros mantêm as formas atuais de login, para que pelo menos um administrador consiga acessar o DocBits se o provedor de identidade estiver indisponível.

## Antes de começar

* Configure o SAML para a sua organização e teste-o com um usuário. Consulte [Configurar o início de sessão único (SSO)](../integration/configuring-single-sign-on-sso/README.md). Sem uma configuração SAML, o DocBits recusa a restrição.
* Prefere ser guiado? O assistente acompanha a configuração e pode mudar vários usuários de uma só vez: [Configurar o SSO com o Assistente de Configurações](../integration/configuring-single-sign-on-sso/set-up-sso-with-the-assistant.md).
* Mantenha pelo menos um administrador que possa fazer login sem SSO. O DocBits não permite restringir o último.
* Você não pode restringir a sua própria conta nem um usuário que também pertença a outra organização. As suborganizações da sua própria organização não contam como outra organização.

## Restringir um usuário ao SSO

1. Vá para **Configurações → Organização e Acesso → Usuários**.
2. Encontre o usuário e escolha **Editar** no menu da linha.
3. Marque **Só é possível fazer login através do SSO (Single Sign-On).** e clique em **Salvar**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-dialog-20261223-pt.png" alt="Caixa de diálogo Editar usuário com a opção de login somente por SSO marcada"><figcaption><p>A caixa de diálogo Editar usuário com a opção de login somente por SSO marcada.</p></figcaption></figure>

{% hint style="warning" %}
Salvar encerra as sessões atuais do usuário. O usuário precisa fazer login novamente, pelo provedor de identidade.
{% endhint %}

A lista de usuários marca os usuários restritos com **Somente SSO**.

<figure><img src="../../../../.gitbook/assets/users-sso-only-list-20261223-pt.png" alt="Lista de usuários com a etiqueta Somente SSO ao lado do nome de um usuário"><figcaption><p>A etiqueta <strong>Somente SSO</strong> na lista de usuários.</p></figcaption></figure>

Para remover a restrição, desmarque a opção e salve. O usuário poderá então voltar a fazer login com uma senha.

## Restringir novos usuários automaticamente

O DocBits pode criar uma conta quando alguém faz login pela primeira vez pelo provedor de identidade. Para restringir essas novas contas ao SSO desde o início:

1. Vá para **Configurações → Organização e Acesso → Informações da empresa**.
2. Abra a seção **Login somente com SSO**.
3. Ative **Novos usuários que fizerem login por meio de SSO só poderão usar o SSO.** e clique em **Salvar**.

<figure><img src="../../../../.gitbook/assets/company-sso-policy-20261223-pt.png" alt="Seção Login somente com SSO com o botão para novos usuários"><figcaption><p>A seção Login somente com SSO em Informações da empresa.</p></figcaption></figure>

O botão não altera os usuários existentes.

## O que os usuários restritos veem

* Clicam em **Entrar com SSO** na página de login e introduzem o endereço de e-mail profissional. O DocBits encaminha-os para o seu provedor de identidade.
* Se tentarem fazer login com uma senha, o DocBits os orienta a usar o SSO.
* Se solicitarem a redefinição da senha, recebem em vez disso um e-mail com um link para o login por SSO.

## Páginas relacionadas

* [Modificar os dados do usuário](../groups-users-and-permissions/users/modifying-user-details.md)
* [Autenticação de Dois Fatores (Admin)](two-factor-authentication.md)

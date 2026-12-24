---
description: >-
  Deixe que o Assistente de Configurações o guie na configuração do SSO: valores, ficheiros,
  um início de sessão de teste real e, se quiser, um início de sessão mais restrito depois.
---

# Configurar o SSO com o Assistente de Configurações

O Assistente de Configurações guia-o passo a passo no início de sessão único (SSO). Mostra os valores do DocBits de que precisa no seu fornecedor de identidade, verifica o ficheiro que recebe de volta, aguarda um início de sessão de teste real e depois propõe proteger o início de sessão. Confirma cada passo que executa no fornecedor. O DocBits não altera nada antes do seu clique.

Prefere fazê-lo manualmente? Consulte [Configurar o início de sessão único (SSO)](README.md).

## Antes de começar

* É administrador da sua organização no DocBits.
* O próprio, ou um colega, tem acesso de administrador ao fornecedor de identidade: Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID ou outro fornecedor SAML 2.0.
* Tem um utilizador de teste com o **mesmo endereço de e-mail** no DocBits e no fornecedor.

## Iniciar a configuração

Abra o Assistente de Configurações e pergunte, por exemplo:

* «Configurar o SSO»
* «Como ligo o SSO da Infor?»
* «Os utilizadores só devem iniciar sessão com SSO»

Depois clique em **Configurar o SSO passo a passo** por baixo da resposta.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-chat-20261223-pt.png" alt="Resposta do Assistente de Configurações a uma pergunta sobre SSO com o botão Configurar o SSO passo a passo"><figcaption><p>O assistente propõe a configuração guiada por baixo da sua resposta.</p></figcaption></figure>

Também pode abrir **Configurações → Sistema e Administração → Integração e SSO** e clicar em **Configurar o SSO com o assistente**. A forma mais rápida: escreva `/sso` no chat e a configuração abre de imediato.

O assistente pede-lhe que confirme o que fez no fornecedor e assinala com um visto cada passo concluído. Clique num passo concluído para o rever. Pode parar em qualquer altura: o assistente continua no passo em que ficou.

{% hint style="info" %}
Se vir _A configuração de SSO ainda não está disponível para esta organização_, utilize o [guia manual](README.md).
{% endhint %}

## Exemplo: ligar o Infor OS Portal V2

Neste exemplo, Anna é a administradora de uma empresa de demonstração e Ben é o utilizador de teste.

### 1. Escolher o fornecedor

Selecione **Infor OS Portal V2** e clique em **Seguinte**. Todos os passos, nomes de campos e caminhos de menu seguintes dependem desta escolha.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-provider-20261223-pt.png" alt="Seleção do fornecedor com Infor OS Portal V2, Infor Ming.le Portal V1, Microsoft Entra ID e Outro fornecedor SAML"><figcaption><p>Escolha o fornecedor de identidade da sua organização.</p></figcaption></figure>

### 2. Obter os valores do DocBits

O assistente mostra o **ID da entidade**, o **URL de SSO** e o **URL de SLO** da sua organização e disponibiliza o certificado e os metadados como ficheiros.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-values-20261223-pt.png" alt="Valores do DocBits com ID da entidade, URL de SSO e URL de SLO e as ligações Transferir certificado e Transferir metadados"><figcaption><p>Os valores e ficheiros do DocBits para o seu fornecedor.</p></figcaption></figure>

### 3. Criar o DocBits na Infor

O assistente indica o caminho de menu na Infor e apresenta cada campo com o respetivo valor. Copie cada valor para o campo com o mesmo nome e utilize o certificado transferido como **Signing Certificate**. Quando o fornecedor de serviços estiver guardado na Infor, clique em **Sim, criado**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-register-20261223-pt.png" alt="Tabela com os campos da Infor, o valor do DocBits para cada campo e botões de cópia, com o texto de ajuda aberto"><figcaption><p>Cada campo da Infor com o respetivo valor do DocBits. <strong>Preciso de ajuda</strong> abre uma explicação.</p></figcaption></figure>

{% hint style="info" %}
Os nomes dos campos e os caminhos de menu são apresentados em inglês, tal como o fornecedor os utiliza. Por baixo de cada campo pode ler o que significa.
{% endhint %}

### 4. Exportar os metadados na Infor

Na Infor, abra o fornecedor de serviços guardado e escolha **View → Export SAML Metadata**. Guarde o ficheiro e clique em **Sim, exportado**.

### 5. Carregar os metadados para o DocBits

Introduza o **ID do inquilino** e escolha o ficheiro do passo 4. O DocBits verifica o ficheiro e mostra o emissor, o endereço de início de sessão e a data de validade do certificado. Clique em **Guardar metadados** quando estiverem corretos.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-upload-20261223-pt.png" alt="Resultado da verificação do ficheiro com emissor, endereço de início de sessão e data de validade do certificado, e o botão Guardar metadados"><figcaption><p>O DocBits verifica o ficheiro antes de o guardar.</p></figcaption></figure>

Se escolher o ficheiro errado, o assistente avisa. A confusão mais comum é com o ficheiro do DocBits do passo 2:

<figure><img src="../../../../../.gitbook/assets/sso-assistant-wrong-file-20261223-pt.png" alt="Mensagem a indicar que o ficheiro escolhido é o ficheiro do DocBits do passo 2 e que são necessários os metadados do fornecedor"><figcaption><p>Foi escolhido o ficheiro do DocBits em vez do ficheiro da Infor.</p></figcaption></figure>

Pode anular o carregamento durante 15 minutos com **Anular**.

### 6. Domínio SSO

O domínio SSO é a parte dos endereços de e-mail dos seus utilizadores a seguir ao @, por exemplo _empresa.com_. **O DocBits introduz e confirma o domínio**, pelo que este passo não o atrasa. Se o domínio faltar, contacte o suporte do DocBits.

### 7. Atribuir o utilizador de teste

Dê a Ben acesso ao DocBits na Infor e clique em **Sim, atribuído**.

### 8. Testar o início de sessão

Copie a ligação de início de sessão e abra-a numa **janela privada**, para que a sua própria sessão continue aberta. Ben inicia sessão com o login da empresa. O assistente deteta o início de sessão sozinho.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-test-20261223-pt.png" alt="Passo de teste com a ligação de início de sessão e a mensagem de que o assistente aguarda o início de sessão de teste"><figcaption><p>O assistente aguarda um início de sessão real.</p></figcaption></figure>

Se não chegar nenhum início de sessão em cinco minutos, o assistente apresenta as causas habituais. Consulte [Se o teste não funcionar](#se-o-teste-não-funcionar).

### 9. Adicionar o mosaico do portal (opcional)

Apenas para o Infor OS Portal V2: adicione o DocBits como mosaico. Utilize o endereço normal do DocBits, não o URL de SSO. Se não precisar de um mosaico, clique em **Continuar (adicionado ou não é necessário)**.

### 10. Confirmar o resultado

O assistente mostra quem iniciou sessão e quando. Se estiver certo, clique em **Sim, está correto**. O SSO está agora configurado.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-confirm-20261223-pt.png" alt="Confirmação de que o SSO funciona, com o nome do utilizador de teste e a hora do início de sessão"><figcaption><p>O início de sessão de teste chegou.</p></figcaption></figure>

## Proteger o início de sessão

Após a confirmação, o assistente propõe quatro pontos. Cada um é opcional.

| Ponto | O que faz |
|---|---|
| **Administradores de emergência** | Mostra que administradores ainda podem iniciar sessão com palavra-passe. Tem de permanecer pelo menos um, para que consiga aceder ao DocBits se o seu fornecedor estiver indisponível. |
| **Somente SSO** | Os utilizadores selecionados deixam de poder utilizar uma palavra-passe. |
| **Novos utilizadores** | Os novos utilizadores que iniciam sessão com SSO só podem utilizar SSO desde o início. |
| **Obrigatoriedade de dois fatores** | Os utilizadores têm de configurar o início de sessão de dois fatores. |

**Exemplo.** Anna quer que todos, exceto os administradores de emergência, utilizem apenas SSO:

1. Em **Somente SSO**, clica em **Mudar**. Os administradores de emergência já estão assinalados: um visto significa que o utilizador **mantém** a palavra-passe.
2. Clica em **Pré-visualizar**. O assistente apresenta todos os utilizadores que serão alterados e explica porque é que um utilizador não pode ser alterado, por exemplo porque também pertence a outra organização.
3. Clica em **Sim, executar**.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-secure-20261223-pt.png" alt="Os quatro pontos para um início de sessão seguro com uma pré-visualização que muda dois utilizadores para Somente SSO"><figcaption><p>A pré-visualização indica cada utilizador antes de algo mudar.</p></figcaption></figure>

{% hint style="warning" %}
Os utilizadores que mudar para «Somente SSO» têm a sessão terminada de imediato. Depois iniciam sessão através do seu fornecedor de identidade.
{% endhint %}

Pode reverter a alteração durante 15 minutos com **Desfazer**. Depois disso, altere os utilizadores individualmente como descrito em [Login somente com SSO](../../company-information/sso-only-sign-in.md).

No final, o assistente mostra um resumo do que está ativo e do que ainda falta fazer.

<figure><img src="../../../../../.gitbook/assets/sso-assistant-summary-20261223-pt.png" alt="Resumo de SSO com o número de utilizadores com Somente SSO, os administradores de emergência e a definição para novos utilizadores"><figcaption><p>O resumo no final da configuração.</p></figcaption></figure>

## Diferenças para outros fornecedores

| Fornecedor | O que é diferente |
|---|---|
| Infor Ming.le Portal V1 | O caminho de menu no passo 3 é **User Management → Security Administration → Service Provider**. Não há passo do mosaico. |
| Microsoft Entra ID | Cria uma aplicação empresarial com início de sessão SAML. No passo 4, transfere **Federation Metadata XML**. Não há passo do mosaico. |
| Outro fornecedor SAML | Os nomes dos campos podem ser diferentes. Procure «IdP metadata» ou «SAML metadata» para obter o ficheiro do passo 5. |

## Se o teste não funcionar

| Causa | O que fazer |
|---|---|
| O URL de SSO e o URL de SLO estão trocados | Compare os dois campos no fornecedor com o passo 3. |
| Foi carregado o ficheiro errado | Clique em **Carregar outro ficheiro de metadados** e escolha o ficheiro do fornecedor. |
| O endereço de e-mail é diferente | Utilize o mesmo endereço para o utilizador no DocBits e no fornecedor. |
| O utilizador não está atribuído | Dê ao utilizador acesso ao DocBits no fornecedor. |

## Páginas relacionadas

* [Configurar o início de sessão único (SSO)](README.md)
* [Login somente com SSO](../../company-information/sso-only-sign-in.md)
* [Assistente de Configurações: o que o chat pode fazer](../../../settings-assistant/settings-assistant-chat.md)

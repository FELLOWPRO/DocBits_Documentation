# Informações da empresa

## Vídeo tutorial: Empresa, assinatura e auditoria

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/company-subscription-audit-admin/v2/pt.mp4" %}
Informações da empresa, plano de assinatura e registros de auditoria no DocBits
{% endembed %}

O vídeo mostra as informações e as preferências da empresa, o plano de assinatura, a atividade de login e os registros de auditoria.

<figure><img src="../../../../.gitbook/assets/company-information-page-20261207-pt.png" alt="Página Informações da empresa com as seções Informações da empresa, Preferências da empresa, Domínios de e-mail, Canal de lançamento, Autenticação de dois fatores e Assistentes"><figcaption><p>Configurações → Organização e Acesso → Informações da empresa. Somente a primeira seção fica aberta quando a página é carregada.</p></figcaption></figure>

**Informações da empresa** reúne os dados cadastrais da sua organização e algumas chaves que valem para toda a organização: como o DocBits é entregue a você, se um segundo fator de login é exigido e se os assistentes estão disponíveis. Abra em **Configurações → Organização e Acesso → Informações da empresa**. Selecione o título de uma seção para expandi-la ou recolhê-la; apenas a primeira seção fica aberta quando a página é carregada, e um ícone de link para a documentação no cabeçalho de cada seção leva a esta página. As duas primeiras seções estão disponíveis para todos que podem abrir a página; Domínios de e-mail, Canal de lançamento, Autenticação de dois fatores e Assistentes são exibidos somente para administradores da organização. As seções com formulário (Informações da empresa, Preferências da empresa, Canal de lançamento, Autenticação de dois fatores) têm o próprio botão **Salvar**; Domínios de e-mail e Assistentes salvam cada ação imediatamente.

A cor da interface (App-Color) e o plano de assinatura **não** fazem mais parte desta página: consulte [Configurações relacionadas](#configuracoes-relacionadas).

| Seção | O que controla | Onde está descrita |
|---|---|---|
| Informações da empresa | Nome, endereço, identificadores legais, dados de contato | abaixo |
| Preferências da empresa | Como datas e valores são exibidos | [Preferências da empresa](company-preferences.md) |
| Domínios de e-mail | Quais logins são atribuídos automaticamente a esta organização | abaixo |
| Canal de lançamento | Apenas correções urgentes (Vesta) ou novos recursos a cada lançamento (Nova) | abaixo |
| Autenticação de dois fatores | Exigir um segundo fator de login de todos os membros | [Autenticação de Dois Fatores (Admin)](two-factor-authentication.md) |
| Login somente com SSO | Restringir novos usuários de SSO ao Single Sign-On | [Login somente com SSO](sso-only-sign-in.md) |
| Assistentes | Chaves do Assistente de configurações, do Assistente de validação e da narração dos vídeos explicativos | [Assistente de Configurações](../../settings-assistant/README.md) |

## Informações da empresa

Esta seção contém os dados principais da sua empresa, agrupados em quatro áreas. Apenas o **Nome** é obrigatório; se ele ficar vazio, é exibido "Este campo é obrigatório".

### Identidade da empresa

* **Nome** *(obrigatório)*: o nome legal da sua empresa.

### Endereço

* **Rua + Número**: o endereço (rua) da sua empresa.
* **Código postal**: CEP ou código postal.
* **Cidade**: nome da cidade.
* **País**: selecione o seu país na lista suspensa.

Se você selecionar **Estados Unidos**, os campos de endereço passam a ser **Cidade**, **Estado** e **CEP** em vez de **Código postal** e **Cidade**.

### Informações legais

* **ID da empresa**: um identificador interno da sua empresa (a dica do ícone **?** diz "Identificador interno da empresa").
* **Número de identificação fiscal**: seu número de identificação fiscal.
* **ID do registro comercial**: seu número de identificação no registro comercial.

### Contato

* **Número de telefone oficial da empresa**: o telefone principal da sua empresa.
* **E-mail**: o endereço de e-mail principal usado para comunicações oficiais. O DocBits verifica o formato e exibe "O e-mail é inválido" se ele não parecer um endereço de e-mail.

Depois de inserir ou atualizar qualquer campo, clique em **Salvar** para aplicar as alterações. Uma mensagem confirma "Informações da empresa atualizadas com sucesso". Os ícones **?** ao lado dos identificadores legais mostram orientações curtas sobre o campo.

## Domínios de e-mail

Os administradores da organização podem abrir **Configurações → Organização e Acesso → Informações da empresa → Domínios de e-mail** para gerenciar os domínios usados na atribuição automática à organização. Quando alguém entra com Microsoft ou Google e ainda não é membro de uma organização, o DocBits pode atribuí-lo a esta organização se o endereço de e-mail dessa pessoa usar um dos domínios listados. Um domínio pode pertencer a apenas uma organização.

<figure><img src="../../../../.gitbook/assets/company_email_domains_en.png" alt="Seção Domínios de e-mail expandida com lista de domínios vazia, campo de entrada e botão Adicionar domínio"><figcaption><p><em>Imagem · inglês</em> — A seção Domínios de e-mail antes de um domínio ser adicionado. Insira um domínio da empresa e selecione Adicionar domínio.</p></figcaption></figure>

Insira apenas o domínio, como `example.com`, no campo e selecione **Adicionar domínio** ou pressione Enter. O primeiro domínio que você adiciona se torna o domínio principal (marcado com o selo **Primário**). Se houver mais domínios listados, use **Faça o primário** em outra linha para alterá-lo ou o ícone de lixeira (**Remover domínio**) para remover um domínio. Não há botão Salvar: cada inclusão, alteração e remoção entra em vigor imediatamente. Os erros aparecem abaixo do campo: "Este não é um domínio válido.", "Domínios de e-mail públicos (por exemplo, gmail.com) não podem ser atribuídos." e "Este domínio já está atribuído a uma organização." **Ainda não existem domínios atribuídos** significa que esta organização não tem nenhuma regra de domínio.

Antes de adicionar um domínio, verifique qual organização deve receber os novos logins. Para gerenciar as associações existentes, continue em [Usuários](../groups-users-and-permissions/users/README.md).

## Canal de lançamento

A seção **Canal de lançamento** (somente para administradores da organização) controla como esta organização recebe as atualizações do DocBits. Na parte superior, ela mostra a versão que a sua organização executa no momento ("Esta organização executa atualmente a API v…") junto com o selo do canal.

<figure><img src="../../../../.gitbook/assets/company-release-channel-20261207-pt.png" alt="Seção Canal de lançamento expandida com o aviso da versão atual e as opções Vesta e Nova"><figcaption><p>A seção Canal de lançamento com o aviso da versão. O Vesta entrega apenas correções urgentes, o Nova entrega novos recursos a cada lançamento.</p></figcaption></figure>

| Canal | Você recebe | Escolha-o quando |
|---|---|---|
| **Vesta** | Apenas correções urgentes | A organização deve permanecer em uma versão comprovada, para máxima estabilidade |
| **Nova** | Novos recursos a cada lançamento | Você quer novas funcionalidades a cada lançamento |

Selecione um canal e clique em **Salvar**. A alteração entra em vigor em até um minuto, e o DocBits recarrega o aplicativo (inclusive suas outras abas abertas) para que ele use o novo canal. A escolha vale para toda a organização, portanto combine-a com as pessoas que operam os seus processos no DocBits antes de alterá-la. Consulte as [Notas de versão](../../../../overview-and-basics/release-notes/README.md) para saber o que cada versão contém.

{% hint style="warning" %}
Em alguns ambientes o canal está bloqueado. Nesse caso, as duas opções ficam esmaecidas, **Salvar** fica desativado e a seção mostra "O canal de lançamento está bloqueado para este ambiente no momento. Entre em contato com o suporte se precisar trocar." Entre em contato com o suporte do DocBits nesse caso.
{% endhint %}

Alguns recursos de Aparência (temas da organização) estão disponíveis apenas no canal Nova; consulte [Aparência](../../appearance.md).

## Autenticação de dois fatores

A seção **Autenticação de dois fatores** permite que um administrador da organização exija que todos os membros confirmem um login com senha com um segundo fator. Os logins com Single Sign-On (SSO) estão isentos, pois o provedor de identidade já aplica o MFA. O painel **adoção do MFA** mostra quantos membros já usam um segundo fator. Ativar a exigência bloqueia os logins com senha dos membros sem segundo fator até que eles configurem um; eles são guiados pelo cadastro no próximo login. Leia primeiro [Autenticação de Dois Fatores (Admin)](two-factor-authentication.md).

## Assistentes

A seção **Assistentes** (somente para administradores da organização) tem três chaves. Cada chave salva imediatamente quando você a altera e mostra uma mensagem de confirmação; não há botão Salvar.

| Chave | O que faz | Padrão |
|---|---|---|
| **Assistente de configurações** (*Ative o assistente de configurações*) | Um chat na área de configurações que lê a configuração da sua organização e responde a perguntas sobre ela. Uma alteração só é feita depois que um administrador confirma uma prévia. | Desativado |
| **Assistente de validação** (*Ativar o assistente de validação*) | Um chat na validação de documentos que explica quais campos bloqueiam o documento aberto e por quê. Todo usuário que pode abrir um documento pode usá-lo; ele não pode alterar configurações nem valores. | Desativado |
| **Narração dos vídeos explicativos** (*Reproduzir a narração dos vídeos explicativos*) | Permite que as explicações do assistente de validação reproduzam uma narração falada. Quando desativada, as explicações são exibidas em silêncio, com legendas. | Ativado, mas a chave só pode ser alterada enquanto o assistente de validação estiver ativado ("Ative o assistente de validação para alterar esta definição.") |

Consulte [Assistente de Configurações](../../settings-assistant/README.md).

<figure><img src="../../../../.gitbook/assets/company-assistants-20261207-pt.png" alt="Seção Assistentes expandida com as chaves Assistente de configurações, Assistente de validação e Narração dos vídeos explicativos"><figcaption><p>A seção Assistentes com as suas três chaves.</p></figcaption></figure>

## Configurações relacionadas

* **Preferências da empresa** (padrão de data e formato de valores): [Preferências da empresa](company-preferences.md).
* **App-Color** (a cor primária da interface) faz parte de **Configurações → Organização e Acesso → Aparência**: [Definindo a cor do app](defining-app-color-in-company-settings.md) e [Aparência](../../appearance.md).
* **Plano de assinatura e uso** têm uma página própria em **Configurações → Plano de Assinatura** (`/settings/subscriptions`): [Plano de assinatura](../subscription-plan/README.md).

**Que organização está ativa?** · [Operação e entrega](../../../../practice/50-cases.md#set-9)

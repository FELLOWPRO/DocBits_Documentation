# Assistente de Configurações

O **Assistente de Configurações** é um painel de chat dentro da área Configurações. Você faz uma pergunta em linguagem natural e ele lê a configuração da sua organização, responde e leva-o diretamente à configuração certa. Também pode avisá-lo quando algo na sua configuração deixou de funcionar e, com a sua confirmação, alterar uma configuração por você. Encontra ainda a página de ajuda correspondente em docs.docbits.com.

Ajuda mais quando você sabe **o que** quer («parar de dividir documentos por código de barras») mas não **onde** fica a configuração, ou quando se pergunta **por que** algo não acontece («Por que a correspondência de pedidos de compra não está ativa?»).

<figure><img src="../../../.gitbook/assets/settings-assistant-panel-open-pt.png" alt="O painel do Assistente de Configurações no lado direito da área Configurações, com uma saudação para a página atual, três perguntas de exemplo e o campo de pergunta"><figcaption><p>O Assistente de Configurações na página Informações da empresa: uma saudação para a página atual, três perguntas de exemplo e o campo de pergunta.</p></figcaption></figure>

O que você pode perguntar e o que ele pode alterar está descrito em [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md).

## Quem pode usá-lo

* O **administrador da organização** liga ou desliga o assistente para toda a organização. Ele vem **desligado por padrão**.
* Depois de ligado, cada administrador que pode abrir **Configurações** pode mostrar ou ocultar o painel para si.
* As alterações (aplicar uma recomendação, desligar ou excluir uma conexão de importação, criar uma regra) são limitadas aos **administradores da organização**. Os outros usuários recebem a mensagem _Disponível apenas para administradores._

## Ligar o assistente

1. Vá a **Configurações → Organização e Acesso → Informações da empresa**.
2. Abra a seção **Assistentes**.
3. Ative **Ative o assistente de configurações**.

<figure><img src="../../../.gitbook/assets/settings-assistant-org-switch-pt.png" alt="A seção Assistentes em Informações da empresa com os interruptores do assistente de configurações, do assistente de validação e da narração explicativa"><figcaption><p>A seção Assistentes. O assistente de configurações tem o seu próprio interruptor; o assistente de validação e a narração explicativa são funcionalidades separadas.</p></figcaption></figure>

Uma mensagem breve confirma **Assistente de configurações ativado**. Enquanto o interruptor estiver desligado, o painel e o seu botão não aparecem em lado nenhum.

{% hint style="warning" %}
O **assistente de validação** na mesma seção é uma funcionalidade diferente. Explica os campos que bloqueiam dentro de um documento e não pode alterar nenhuma configuração. Ligar ou desligar um dos dois não afeta o outro.
{% endhint %}

## Abrir e fechar o painel

Em todas as páginas da área Configurações, um pequeno **botão de lâmpada de génio** junto ao campo de pesquisa de configurações mostra ou oculta o assistente.

<figure><img src="../../../.gitbook/assets/settings-assistant-in-company-settings-pt.png" alt="A página Informações da empresa em Configurações com a navegação de configurações à esquerda, a página ao centro e o painel do Assistente de Configurações à direita"><figcaption><p>O assistente fica no lado direito de todas as páginas de Configurações. O botão para o mostrar ou ocultar é o ícone de lâmpada junto a <strong>Configurações de pesquisa</strong> no topo da navegação.</p></figcaption></figure>

* O painel memoriza a sua escolha por usuário.
* Num ecrã largo (1280 píxeis ou mais) fica ao lado da página e você pode arrastar o seu bordo para alterar a largura. Num ecrã estreito abre como sobreposição; **Esc** ou um clique fora fecha-o.
* **Novo bate-papo** (o ícone de balão de fala no cabeçalho) limpa a conversa. A conversa sobrevive a um recarregamento da página, mas não ao fecho do separador do navegador.

## Faça a sua primeira pergunta

1. Abra **Configurações** e vá à área em que precisa de ajuda. Se o painel estiver oculto, selecione o botão de lâmpada.
2. Clique numa das três perguntas sugeridas para a página atual, ou escreva a sua própria pergunta e prima **Enter**. Por exemplo: «Onde posso alterar as regras de validação das faturas?»
3. Leia a resposta. Use **Configuração aberta** para saltar para a configuração, ou a ligação para a documentação para o procedimento completo.

Mencione a configuração ou a tarefa que quer concluir. Se uma resposta não tiver uma fonte útil, torne a pergunta mais específica ou pesquise diretamente na [documentação do DocBits](https://docs.docbits.com/portuguese).

## O que o assistente conhece

* **A sua configuração.** Lê as configurações da sua organização para responder a perguntas como «A importação de e-mail está ativa para nós?». Não lê o conteúdo das faturas carregadas nem de outros documentos de negócio. Para pesquisar nesses, use a [Pesquisa de texto completo](../document-processing/module/fulltext-search.md).
* **As páginas de ajuda públicas.** As ligações de documentação apontam para docs.docbits.com. A pesquisa na documentação usa as páginas de ajuda em **inglês** e em **alemão**; quando a interface do DocBits usa outro idioma, o assistente recorre aos resultados em inglês, e a página ligada mostra o seu próprio idioma. Uma página recém-publicada pode demorar um pouco a aparecer no assistente.

## Resolução de problemas

| Problema | Causa e solução |
|---|---|
| Não há botão de lâmpada na área Configurações | O interruptor da organização está desligado. Um administrador da organização liga-o em **Informações da empresa → Assistentes**. |
| A seção **Assistentes** não aparece em Informações da empresa | Só os administradores da organização a veem. |
| O painel diz **O assistente está sendo configurado** | A funcionalidade ainda não está disponível no seu ambiente. |
| O painel está lá, mas as respostas dizem _Disponível apenas para administradores._ | A sua conta não é de administrador da organização. |

## Páginas relacionadas

* [Assistente de Configurações: o que o chat pode fazer](settings-assistant-chat.md)
* [Informações da empresa](../global-settings/company-information/README.md)

**Porque não aparece a lâmpada?** · [Ligações e acesso](../../../practice/50-cases.md#set-4)

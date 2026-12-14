# Chat com fontes

[Que agente corresponde à minha pergunta?](choose-the-right-agent.md)

No **Chat**, faz uma pergunta com as suas próprias palavras e o Company Brain responde a partir dos documentos das suas bases de conhecimento. Cada resposta que provém de um documento mostra uma referência de fonte. Um clique abre o documento ao lado da resposta.

{% hint style="info" %}
Todos os exemplos nesta página utilizam **dados de demonstração inventados**: empresas, números de documentos e valores fictícios.
{% endhint %}

## Fazer uma pergunta

1. Abra **Company Brain** → **Chat**.
2. Escolha um agente com o botão por baixo do campo de introdução. **Standard** é o predefinido.
3. Escreva a pergunta em **Faça uma pergunta ou descreva uma tarefa...** e envie-a.

<figure><img src="../../.gitbook/assets/cb-agent-picker-pt.png" alt="Campo de introdução do chat com a seleção de agente aberta: agentes integrados Standard, Thorough, Perguntas ao wiki e Analista de dados DocBits, depois os agentes personalizados"><figcaption><p>A seleção de agente por baixo do campo de introdução. Primeiro vêm os agentes integrados, depois os seus agentes personalizados.</p></figcaption></figure>

Por baixo do campo de introdução encontra ainda:

* **Clipe:** anexar um ficheiro à pergunta.
* **@:** escolher uma ou várias bases de conhecimento para esta pergunta. Aparecem como chips acima do campo de introdução. Sem escolha, aplicam-se as definições do agente selecionado.
* **Modelo:** mostra o modelo que o agente utiliza, por exemplo **DocBits Fast**.

Seja preciso. Use o número do documento, se o tiver. Se perguntar por um número que não existe, o assistente responde «não consta dos documentos» em vez de dar o valor de um número semelhante.

## Standard ou Thorough

| Modo | O que faz | Use-o para |
| --- | --- | --- |
| **Standard** | Uma resposta rápida a partir dos seus documentos. | Valores isolados e perguntas claras. |
| **Thorough** | Pesquisa em vários passos e verifica as fontes. | Comparações, contradições e perguntas que exigem vários documentos. |

Os restantes agentes integrados e os agentes dos seus modelos setoriais estão descritos em [Escolher o agente certo](choose-the-right-agent.md) e em [Agentes](agents.md).

## Ler a resposta e abrir a fonte

Uma resposta indica quantas chamadas de ferramenta o agente precisou e quanto tempo demorou, por exemplo «2 chamada(s) de ferramenta · 5s». O texto nomeia o documento e o local onde o valor se encontra. Por baixo, um chip de fonte mostra o nome do ficheiro.

<figure><img src="../../.gitbook/assets/cb-chat-answer-pt.png" alt="Resposta no chat sobre o peso bruto de uma remessa, com um chip de fonte por baixo do texto e a base de conhecimento escolhida acima da pergunta"><figcaption><p>Uma resposta com o respetivo chip de fonte. A base de conhecimento da pergunta aparece acima dela.</p></figcaption></figure>

Clique no chip de fonte. A pré-visualização abre-se à direita e mostra o documento com a página onde a resposta foi encontrada. Consulte [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md#fazer-uma-pergunta-e-abrir-a-fonte) para saber como cada tipo de ficheiro se comporta na pré-visualização.

* Se um valor não existir nos seus documentos, a resposta diz «não consta dos documentos». As referências de fonte ao lado listam documentos que o agente verificou. Não são prova de um valor.
* Se um documento existir em duas versões, a resposta indica o valor mais recente e nomeia a versão que substituiu.
* Se dois documentos se contradisserem, a resposta nomeia ambos os valores com as respetivas fontes.

## Histórico de chats

A lista à esquerda guarda as suas conversas. Use **Novo bate-papo** para uma conversa vazia e **Pesquisar chats** para encontrar uma anterior. Abra uma conversa para ler de novo as respostas e as fontes. As definições **Chat history** e **Memory** em **Settings** controlam o que é guardado.

## Pedir ao assistente que altere algo

O assistente não se limita a responder: também pode criar um agente, configurar uma automação ou preencher um formulário. Antes de alterar seja o que for, pergunta-lhe, a menos que tenha escolhido outro nível de acesso. Consulte [Aprovações e níveis de acesso](approvals.md).

## Limites

* A resposta é uma ajuda de investigação. Abra a fonte antes de agir com base num valor.
* Um agente só responde a partir das bases de conhecimento que pode utilizar. Uma pergunta sobre um tema que não consta delas recebe «não consta dos documentos».
* Totais e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») provêm do dashboard do DocBits, não do Chat.

Consulte [O que pode e não pode fazer](what-it-can-and-cannot-do.md) e [Resolução de problemas](troubleshooting.md).

# Ativar e controlar a pesquisa web

> Em Definições, Organização, Funções, vê o estado. Ativo significa que a organização permite a função. Em Desativado, verifique os pré-requisitos. Ainda não disponível significa que não pode ativar a função aqui neste momento. No nosso ambiente de teste, modelos próprios e serviços MCP estavam ativados. Pesquisa web, fontes de dados externas, ambiente de código e canais ainda não estavam disponíveis. A exibição de um interruptor não prova uma ligação utilizável. [Administração](administration.md)

Com a pesquisa web, o Company Brain pode consultar **informação pública na internet**. Como administrador, ativa-a **por organização**. Está **desativada por predefinição**. Os seus utilizadores encontram como perguntar e ler resultados em [Utilizar a pesquisa web no assistente](web-search-use.md).

{% hint style="warning" %}
A pesquisa web é uma função de **melhor esforço**. Os resultados são ligações com um pequeno excerto de texto de sítios web públicos. Não são verificados e não substituem uma consulta a um registo oficial.
{% endhint %}

{% hint style="info" %}
Medimos o comportamento aqui descrito na nossa instalação de teste DocBits Local em 28 de novembro de 2026. A fiabilidade da pesquisa web no seu ambiente não é abrangida por esta página.
{% endhint %}

## Ativar a pesquisa web

1. Abra **Company Brain** → **Settings** e escolha o separador **Organisation**. Apenas os administradores veem este separador.
2. Desloque-se até **Functions**.
3. Ative **Web search**.

A definição aplica-se a toda a organização. Se a pesquisa web estiver desativada, o assistente informa o utilizador de que um administrador a pode ativar em **Functions**.

O aviso no ecrã diz: «The assistant may search the internet. Search queries leave DocBits.» Ative a pesquisa web apenas se a sua empresa o permitir.

## Pesquisa sem confirmação

Em **Functions** existe um segundo interruptor, **Web search without confirmation**. Exige que a pesquisa web esteja ativada e está desativado por predefinição.

* **Desativado (predefinição):** antes de cada pesquisa, o assistente mostra ao utilizador o texto de pesquisa e pede confirmação (**Send** ou **Don't send**). Nada sai do DocBits até o utilizador confirmar.
* **Ativado:** um texto de pesquisa que provém da pergunta do utilizador é enviado sem perguntar. De acordo com o aviso no ecrã, os textos de pesquisa que o próprio assistente formulou continuam a ser sempre confirmados.

## Proteção de dados

* **Sem números longos no texto de pesquisa.** O assistente não pode escrever sequências de números mais longas, como números de faturas, números de conta ou IBAN, num texto de pesquisa. O texto de pesquisa é verificado antes de ser enviado. Se contiver carateres ou números que não são enviados por razões de proteção de dados, a pesquisa não é enviada e o utilizador vê uma mensagem.
* **Os textos de pesquisa não são registados.**
* **Os resultados web são conteúdo web não verificado** com uma fonte. O assistente indica a fonte; o utilizador decide se confia nela.

## Fornecedor e melhor esforço

Por predefinição, a pesquisa web funciona **através do DocBits**. Não precisa de uma chave nem de uma conta num fornecedor de pesquisa.

* A pesquisa passa pelo DocBits **sem chave**. Está identificada como **Best effort**: com consultas automatizadas pode ser bloqueada ou imprecisa, e então uma pesquisa não devolve resultado ou devolve um resultado fraco.
* Um resultado é composto por uma **ligação e um pequeno excerto de texto**, não pelo texto da página.
* O fornecedor não pode ser alterado no ecrã. A utilização do seu próprio fornecedor de pesquisa com a sua própria chave está **planeada**, mas **ainda não disponível** na interface.

## Limites

* **No máximo 3 pesquisas por pergunta.** As pesquisas rejeitadas (**Don't send**) não contam para as 3, até 10 rejeições.
* A pesquisa web funciona no modo Smart Reasoning e está desativada no Quick Answer. Consulte [Escolher o agente certo](choose-the-right-agent.md).
* A pesquisa web **não é uma consulta a um registo** e **não presta aconselhamento jurídico**.

## Mensagens que os seus utilizadores podem ver

| Mensagem | O que significa | O que pode fazer |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | O interruptor está desativado. | Ative **Web search** em **Functions**, se a sua empresa o permitir. |
| The search text contains characters or numbers that are not sent for data protection reasons. | O texto de pesquisa continha uma sequência longa de números ou outros carateres. | O utilizador deve perguntar sem o número. |
| The web search was not sent because it was not confirmed. | O utilizador escolheu **Don't send** ou não confirmou. | Nada; o utilizador pergunta novamente. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | O serviço de pesquisa não respondeu ou não devolveu nada. Pode acontecer com a pesquisa de melhor esforço. | O utilizador tenta novamente mais tarde. |
| Too many web searches in a short time. | O número de pesquisas é limitado. | O utilizador aguarda um momento. |
| Web search is not allowed for this account. | A conta não pode utilizá-la. | Verifique as permissões da conta. |

Consulte também: [Utilizar a pesquisa web no assistente](web-search-use.md), [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

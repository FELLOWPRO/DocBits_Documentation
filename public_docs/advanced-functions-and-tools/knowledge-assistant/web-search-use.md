# Utilizar a pesquisa web no assistente

> Em Definições, Organização, Funções, vê o estado. Ativo significa que a organização permite a função. Em Desativado, verifique os pré-requisitos. Ainda não disponível significa que não pode ativar a função aqui neste momento. No nosso ambiente de teste, modelos próprios e serviços MCP estavam ativados. Pesquisa web, fontes de dados externas, ambiente de código e canais ainda não estavam disponíveis. A exibição de um interruptor não prova uma ligação utilizável. [Administração](administration.md)

Com a pesquisa web, o Company Brain pode consultar **informação pública na internet** além dos seus próprios documentos, por exemplo a morada atual de uma empresa ou a taxa de juro de base atual. Um administrador ativa-a por organização. Está **desativada por predefinição**. Esta página destina-se a **utilizadores**; os administradores encontram as definições em [Ativar e controlar a pesquisa web](web-search-admin.md).

{% hint style="warning" %}
A pesquisa web é uma função de **melhor esforço**. Os resultados são ligações com um pequeno excerto de texto de sítios web públicos. Não são verificados e não substituem uma consulta a um registo oficial. Verifique cada valor na página para a qual o resultado aponta.
{% endhint %}

{% hint style="info" %}
Os exemplos desta página são genéricos. Medimos o comportamento aqui descrito na nossa instalação de teste DocBits Local em 28 de novembro de 2026. A fiabilidade da pesquisa web com as suas perguntas e no seu ambiente não é abrangida por esta página.
{% endhint %}

## Como é uma pesquisa

1. Faz uma pergunta no **Chat** que exige informação pública, por exemplo: «Qual é a morada registada deste fornecedor?»
2. O assistente propõe um texto de pesquisa. A menos que o seu administrador tenha ativado **Web search without confirmation**, vê o texto com a pergunta «This search text will be sent to the web search:» e escolhe **Send** ou **Don't send**. Nada sai do DocBits até confirmar.
3. O assistente recebe os resultados e responde com as fontes que utilizou. Os resultados web são ligações para páginas públicas.

O ecrã indica que a pesquisa web funciona no modo Smart Reasoning e está desativada no Quick Answer. Consulte [Escolher o agente certo](choose-the-right-agent.md).

Se o seu administrador tiver ativado **Web search without confirmation**, um texto de pesquisa que provém da sua pergunta é enviado sem perguntar. De acordo com o aviso no ecrã, os textos de pesquisa que o próprio assistente formulou continuam a ser sempre confirmados.

## O que pode perguntar

* **Verificar um fornecedor:** nome e morada de uma empresa fornecedora que pretende comparar com os dados de uma fatura.
* **Taxas de referência atuais:** por exemplo a taxa de juro de base atual quando verifica uma cláusula de juros de mora do seu contrato.

Em ambos os casos, o resultado web é uma **indicação**. Compare-o com a fonte original antes de o utilizar.

## Fontes

Um resultado é composto por uma **ligação e um pequeno excerto de texto**, não pelo texto da página. O assistente indica a fonte que utilizou. Valores como uma taxa de juro ou uma taxa de câmbio nem sempre fazem, por isso, parte do excerto. Se um valor faltar, o assistente di-lo; abra a página ligada e leia lá o valor.

Os resultados web são **conteúdo web não verificado**. Confiar ou não numa fonte é decisão sua.

## Limites de melhor esforço

* A pesquisa passa pelo DocBits **sem chave** e está identificada como **Best effort**: com consultas automatizadas pode ser bloqueada ou imprecisa, e então uma pesquisa não devolve resultado ou devolve um resultado fraco.
* Uma pesquisa pode não devolver resultado, devolver um resultado antigo ou errado. As páginas podem bloquear consultas automatizadas.
* **No máximo 3 pesquisas por pergunta.** As pesquisas rejeitadas (**Don't send**) não contam para as 3, até 10 rejeições.

## O que não funciona

* A pesquisa web **não é uma consulta a um registo**. Para verificações de registo comercial, número de contribuinte ou NIF-IVA, utilize o registo oficial.
* A pesquisa web **não presta aconselhamento jurídico** e não toma decisões de aprovação ou pagamento.
* O assistente não lê sítios web inteiros; trabalha com ligações e pequenos excertos.
* **Sem números longos no texto de pesquisa.** O assistente não pode escrever sequências de números mais longas, como números de faturas, números de conta ou IBAN, num texto de pesquisa. Pergunte sem o número, por exemplo apenas com o nome da empresa.

## Mensagens que pode ver

| Mensagem | O que significa | O que fazer |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | O interruptor está desativado. | Fale com o seu administrador. |
| The search text contains characters or numbers that are not sent for data protection reasons. | O texto de pesquisa continha uma sequência longa de números ou outros carateres. | Pergunte sem o número, por exemplo apenas com o nome da empresa. |
| The web search was not sent because it was not confirmed. | Escolheu **Don't send** ou não confirmou. | Pergunte novamente e confirme o texto de pesquisa. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | O serviço de pesquisa não respondeu ou não devolveu nada. Pode acontecer com a pesquisa de melhor esforço. | Tente novamente mais tarde ou consulte o valor diretamente no sítio web. |
| Too many web searches in a short time. | O número de pesquisas é limitado. | Aguarde um momento. |
| Web search is not allowed for this account. | A sua conta não pode utilizá-la. | Fale com o seu administrador. |

Consulte também: [Ativar e controlar a pesquisa web](web-search-admin.md), [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md), [Escolher o agente certo](choose-the-right-agent.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

# Escolher o agente certo

No **Chat**, escolhe um **agente** por baixo do campo de introdução. O agente decide como a sua pergunta é respondida: com uma consulta rápida aos seus documentos ou em vários passos com ferramentas. Esta página explica os cinco agentes integrados e quando usar cada um. Os agentes dos modelos setoriais são abordados no final.

{% hint style="info" %}
Testámos em detalhe os assistentes dos modelos setoriais. Não testámos sistematicamente os cinco agentes integrados. As descrições abaixo seguem a forma como estão configurados. Verifique sempre uma resposta na respetiva fonte, qualquer que seja o agente utilizado.
{% endhint %}

## Os cinco agentes integrados

| Agente | Utilização | Como funciona | Velocidade e custo (aproximado) | Requisitos | Limites |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (predefinido) | Uma pergunta sobre um ou vários documentos: um valor, uma cláusula, uma data. | Procura as melhores passagens nas suas bases de conhecimento e responde a partir delas numa só passagem. Reformula primeiro a pergunta para encontrar mais resultados. | Normalmente o agente mais rápido. | Documentos numa base de conhecimento. | Uma só passagem: não planeia nem compara passo a passo. Abra a fonte para verificar o valor. |
| **Smart Reasoning** | Uma pergunta que exige vários passos: comparar documentos, dar seguimento a um primeiro resultado, ler um documento na íntegra. | Trabalha em ciclo: pensa, pesquisa, lê documentos e repete até conseguir responder. Pode também consultar o grafo de conhecimento e fazer-lhe uma pergunta. | Em geral mais lento do que o Quick Answer, porque trabalha em vários passos e chama o modelo mais do que uma vez. | Documentos numa base de conhecimento. | Pode demorar mais e usar mais passos do que a pergunta exige. Para uma consulta simples, use o Quick Answer. |
| **Wiki Questioner** | Perguntas sobre uma base de conhecimento com **Wiki**: páginas de resumo geradas e ligadas entre si, a partir dos seus documentos. | Pesquisa e lê as páginas do Wiki e segue as ligações. Para citações exatas abre o documento original. | Vários passos, como o Smart Reasoning. | Uma base de conhecimento com a indexação «Wiki». | Numa base de conhecimento sem Wiki não tem nada para pesquisar, como nos modelos setoriais. |
| **DocBits Data Analyst** | Valores de uma folha de cálculo: totais, médias, percentagens, contagens num documento **CSV ou Excel**. | Lê a estrutura da tabela e depois calcula com consultas SQL só de leitura, em vez de estimar. Indica os pressupostos e verifica se os totais coincidem. | Vários passos; o cálculo é feito por uma consulta, não pelo modelo. | Um documento CSV ou Excel numa base de conhecimento. | Só funciona com ficheiros CSV e Excel. Não substitui o dashboard do DocBits. |
| **Knowledge Graph Expert** | Perguntas sobre **relações entre documentos**: que contratos tem uma parte, quem é fiador, que filiais estão envolvidas. | Procura o elemento no grafo de conhecimento e depois verifica cada nome, número e data nas passagens de origem. Recorre a uma pesquisa de texto se o grafo não devolver nada. | Vários passos. | Uma base de conhecimento com um **grafo de conhecimento**. | Tão bom quanto o grafo. Sem grafo, é uma pesquisa de texto. Não dá aconselhamento jurídico. |

## Que agente devo usar?

1. **É uma pergunta sobre um valor, uma cláusula ou uma data nos seus documentos?** Use o **Quick Answer**.
2. **A resposta exige vários passos, por exemplo comparar duas versões ou seguir uma referência?** Use o **Smart Reasoning** ou um assistente do seu modelo setorial.
3. **Os dados são uma tabela CSV ou Excel e precisa de valores calculados?** Use o **DocBits Data Analyst**.
4. **A sua base de conhecimento tem um Wiki e pretende uma visão geral ou contexto ligado?** Use o **Wiki Questioner**.
5. **Pergunta como pessoas, empresas e contratos se relacionam entre documentos e a base de conhecimento tem um grafo de conhecimento?** Use o **Knowledge Graph Expert**.

Se tiver dúvidas, comece com o **Quick Answer** ou com o assistente do seu modelo e abra a fonte.

## Agentes dos modelos setoriais

Os **Custom Agents** na lista são os assistentes dos seus modelos setoriais (consulte [Modelos setoriais](industry-templates/README.md)). Estão preparados para os documentos de um setor: cada um tem instruções fixas e trabalha com as bases de conhecimento do respetivo modelo. Todos trabalham em vários passos e utilizam a pesquisa, a leitura de documentos e a listagem de documentos; alguns podem também fazer-lhe uma pergunta. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Quando escolhe um, as respetivas bases de conhecimento aparecem como chips acima do campo de introdução. Para perguntas sobre os documentos do seu setor, escolha o assistente correspondente em vez de um agente integrado.

## Escolher as bases de conhecimento

Os agentes integrados estão configurados para pesquisar todas as bases de conhecimento que pode ler. Os chips acima do campo de introdução mostram as bases de conhecimento utilizadas; pode remover uma com o respetivo **×** para restringir a pesquisa. Menos bases de conhecimento, mas adequadas, dão respostas mais precisas.

## Wiki e grafo de conhecimento: o que esperar

Os dois agentes especializados só ajudam em bases de conhecimento que tenham o índice correspondente. Oito dos nove modelos setoriais utilizam a pesquisa de documentos padrão («RAG Search») e não têm Wiki nem grafo de conhecimento. O modelo **Legal and contracts** constrói um grafo de conhecimento na sua base de conhecimento **Contracts and amendments** (consulte [Legal and Contracts](industry-templates/legal-and-contracts.md)). A opção Wiki e a definição do grafo de conhecimento são oferecidas nas definições da base de conhecimento, e ambos os agentes aparecem na lista de agentes. Testámos o Wiki e o grafo de conhecimento em bases de conhecimento de demonstração separadas, não de ponta a ponta nos modelos setoriais.
## O que está ativado no seu ambiente?

Em Definições, Organização, Funções, vê o estado. Ativo significa que a organização permite a função. Em Desativado, verifique os pré-requisitos. Ainda não disponível significa que não pode ativar a função aqui neste momento.

No nosso ambiente de teste, modelos próprios e serviços MCP estavam ativados. Pesquisa web, fontes de dados externas, ambiente de código e canais ainda não estavam disponíveis. A exibição de um interruptor não prova uma ligação utilizável.

[Administração](administration.md) · [Como trabalhar com vários agentes](multi-agent.md)

## Como reconhecer um agente na lista

Guie-se pelo **nome**; é o mesmo na lista e por baixo do campo de introdução. Os ícones ajudam apenas um pouco: o Wiki Questioner, o DocBits Data Analyst e o Knowledge Graph Expert mostram uma pequena imagem (livros, gráfico de barras, rede). O Quick Answer e o Smart Reasoning mostram um símbolo simples. Os agentes personalizados dos modelos setoriais mostram um mosaico colorido com a primeira letra do seu nome.

Consulte também: [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md#fazer-uma-pergunta-e-abrir-a-fonte) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

# Escolher o agente certo

## Que agente corresponde à minha pergunta?

A Demo Nord vai deixar de fornecer P7. A equipa de compras precisa de esclarecer três pontos. Quando termina o fornecimento? Quanto valem as encomendas confirmadas? Que fábricas precisam de uma alternativa? Escolha o agente de acordo com a pergunta a que pretende responder.

Estas cinco entradas são agentes integrados. A seleção do modelo de linguagem é uma definição própria. Pode configurar agentes próprios separadamente para tarefas fixas e fontes de dados.

<figure><img src="../../.gitbook/assets/cb-select-pt-choice.png" alt="Que agente corresponde à minha pergunta?"><figcaption><p>Que agente corresponde à minha pergunta?</p></figcaption></figure>

| A sua pergunta | Agente no chat | O que verifica |
| --- | --- | --- |
| Encontrar uma data | [Standard](choose-the-right-agent/standard.md) | Data de receção e data de fim de fornecimento |
| Comparar vários documentos | [Thorough](choose-the-right-agent/thorough.md) | Regra e exceção |
| Compreender um processo | [Perguntas ao wiki](choose-the-right-agent/wiki-questioner.md) | Responsabilidades e etapas de verificação |
| Calcular com tabelas | [Analista de dados DocBits](choose-the-right-agent/docbits-data-analyst.md) | Montante e linhas excluídas |
| Rastrear dependências | [Especialista em grafo de conhecimento](choose-the-right-agent/knowledge-graph-expert.md) | Ligação e comprovativo original |

<figure><img src="../../.gitbook/assets/cb-select-pt-menu.png" alt="Entrada no menu de seleção"><figcaption><p>Entrada no menu de seleção</p></figcaption></figure>

Em versões mais antigas, as duas primeiras entradas podem ainda chamar-se Quick Answer e Smart Reasoning. A ordem e os agentes visíveis dependem das funcionalidades ativadas.

Alguns nomes aparecem em alemão nas capturas de ecrã. Consulte as correspondências. **Perguntas ao wiki** ↔ Wiki-Fragen · **Analista de dados DocBits** ↔ DocBits Datenanalyst · **Especialista em grafo de conhecimento** ↔ Wissensgraph-Experte

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

### Introdução rápida com um ficheiro

Para a pergunta rápida, pode carregar K57.pdf diretamente num novo chat. Para os exercícios de wiki e grafo, um anexo isolado não é suficiente.

### Ficheiros

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.
3. Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

[Ativar o grafo de conhecimentos](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-pt-index.png" alt="Base de conhecimentos e pesquisa"><figcaption><p>Base de conhecimentos e pesquisa</p></figcaption></figure>

Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.

Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

## Um caso, cinco perspetivas

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

### 1 · [Standard](choose-the-right-agent/standard.md)

Em que data termina, segundo K57, o fornecimento de P7? Indica a fonte.

<figure><img src="../../.gitbook/assets/cb-select-pt-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

O K57 confirma a data de fim de fornecimento do P7 em 30.09.2027. O 15.06.2027 é a data de receção do documento. Esta fonte não diz nada sobre o P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Escreve a resposta em português de Portugal para a equipa de compras. Compara V57, N57 e K57. Começa por «O fornecimento de P7 termina» e explica também que prazo se aplica a P8. Indica a fonte de cada data.

<figure><img src="../../.gitbook/assets/cb-select-pt-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

O V57 indica 31.12.2027. O N57 antecipa o termo apenas para o P7, para 30.09.2027. O K57 confirma esta data. O P8 mantém-se em 31.12.2027. O aprovisionamento precisa de uma solução alternativa mais cedo para o P7.

### 3 · [Perguntas ao wiki](choose-the-right-agent/wiki-questioner.md)

Escreve em português de Portugal para uma nova colega. Começa por «A equipa de compras». Segundo a wiki, quem prepara, verifica e confirma a mudança de fornecedor de P7? Indica a fonte original e usa o título da página sem o alterar.

<figure><img src="../../.gitbook/assets/cb-select-pt-out3.png" alt="Perguntas ao wiki · W57.pdf"><figcaption><p>Perguntas ao wiki · W57.pdf</p></figcaption></figure>

O aprovisionamento regista a rescisão e determina as fábricas. O controlo de qualidade verifica Z17 e Z18. Se faltar uma data, solicita-a por escrito. Só após a verificação a direção da fábrica confirma a conversão.

### 4 · [Analista de dados DocBits](choose-the-right-agent/docbits-data-analyst.md)

Escreve em português de Portugal. Começa por «As encomendas confirmadas de P7». Em B57.csv, seleciona apenas as encomendas confirmadas de P7. Exclui os restantes produtos e as encomendas canceladas. Indica os números das encomendas e calcula o valor líquido por fábrica e no total (quantidade × preço unitário).

<figure><img src="../../.gitbook/assets/cb-select-pt-out4.png" alt="Analista de dados DocBits · B57.csv · B57.pdf"><figcaption><p>Analista de dados DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Para o P7, B01 e B02 na fábrica Norte somam 1900 EUR. B03 na fábrica Sul resulta em 1200 EUR. O valor líquido confirmado é 3100 EUR. B04 está cancelado e B05 pertence ao P8. O montante é um valor de encomenda, não uma previsão de custos adicionais.

### 5 · [Especialista em grafo de conhecimento](choose-the-right-agent/knowledge-graph-expert.md)

Que fábricas e linhas estão ligadas a Demo Nord através de P7? Mostra as relações com fontes.

<figure><img src="../../.gitbook/assets/cb-select-pt-out5.png" alt="Especialista em grafo de conhecimento · R57.pdf"><figcaption><p>Especialista em grafo de conhecimento · R57.pdf</p></figcaption></figure>

A Demo Nord fornece P7. A fábrica Norte utiliza P7 em L1 e a fábrica Sul em L2. A fábrica Oeste utiliza P8 em L3. Apenas o fornecedor comum ainda não torna L3 uma linha afetada.

## Cinco resultados para a transmissão

Reúna os cinco resultados verificados numa tabela com fonte, constatação, questão em aberto e pessoa responsável. A mudança no menu de seleção não transmite automaticamente uma tarefa. Em caso de delegação, verifique as chamadas de ferramentas e a conclusão de cada tarefa. Se a função faltar, transmita os resultados manualmente.

```text
Resuma exclusivamente as constatações verificadas sobre a mudança de fornecedor. Separe datas-limite, valor de encomenda confirmado, linhas afetadas, comprovações em falta e responsabilidades. Indique a fonte de cada afirmação. Sinalize lacunas. Não acione encomendas, aprovações nem mensagens.
```

### Testar duas sub-tarefas no mesmo chat

Selecione para este exercício o segundo agente na lista. Inicie um novo chat. A tarefa contém os dados já verificados. Com isso, testa a delegação. Para a pesquisa em documentos originais, utilize os exercícios individuais.

```text
Inicie dois sub-agentes em paralelo com spawn_agent. Utilize apenas estes dados verificados do exercício. A verifica os prazos de V57 e N57. B verifica o âmbito de R57 e B57. V57 termina em 31.12.2027, N57 antecipa P7 para 30.09.2027. R57 indica P7 em L1 e L2, P8 em L3. O valor confirmado de P7 segundo B57 é 3100 EUR. Aguarde ambos e resuma os resultados para os aprovisionamentos em no máximo três frases. Sem envio, sem aprovação. Se não conseguir iniciar os dois subagentes, indique qual deles não foi iniciado. Responde em português em até três frases curtas com fontes.
```

Abra as chamadas de ferramentas e procure duas tarefas concluídas. Dois parágrafos na resposta não são suficientes como comprovação. As funções A e B são válidas para esta tarefa. Os cinco itens no menu não são executados automaticamente em conjunto por esse facto. Na captura, as duas tarefas têm o mesmo nome, P7 Check. Abra cada tarefa e confira se uma verificou os prazos e a outra o âmbito da mudança.

<figure><img src="../../.gitbook/assets/cb-select-pt-joint.png" alt="Verificar chamadas de ferramentas"><figcaption><p>Verificar chamadas de ferramentas</p></figcaption></figure>

[Colaboração de vários agentes](multi-agent.md) · [Configurar agentes próprios](agents.md) · [Automatizações](automations.md) · [Base de conhecimentos e pesquisa](knowledge-bases-and-search.md)

## Teste agora por si mesmo

Para a primeira tentativa, escolha um caso com resultado conhecido. Substitua depois os ficheiros de exercícios por documentos próprios aprovados. Verifique primeiro um caso com documentos completos e depois um caso com uma lacuna.

[Colaboração de vários agentes · 12](multi-agent-use-cases.md)

## Agentes dos modelos setoriais

Os **Custom Agents** na lista são os assistentes dos seus modelos setoriais (consulte [Modelos setoriais](industry-templates/README.md)). Estão preparados para os documentos de um setor: cada um tem instruções fixas e trabalha com as bases de conhecimento do respetivo modelo. Todos trabalham em vários passos e utilizam a pesquisa, a leitura de documentos e a listagem de documentos; alguns podem também fazer-lhe uma pergunta. <!-- docbits/templates/*/agents.yaml: 27 agents, all mode smart-reasoning, tools search_knowledge, read_document, list_documents, 17 with ask_user, 2 with query_knowledge_graph -->

Quando escolhe um, as respetivas bases de conhecimento aparecem como chips acima do campo de introdução. Para perguntas sobre os documentos do seu setor, escolha o assistente correspondente em vez de um agente integrado.

## Escolher as bases de conhecimento

Os agentes integrados estão configurados para pesquisar todas as bases de conhecimento que pode ler. Os chips acima do campo de introdução mostram as bases de conhecimento utilizadas; pode remover uma com o respetivo **×** para restringir a pesquisa. Menos bases de conhecimento, mas adequadas, dão respostas mais precisas.

## Wiki e grafo de conhecimento: o que esperar

Os dois agentes especializados só ajudam em bases de conhecimento que tenham o índice correspondente. Oito dos nove modelos setoriais utilizam a pesquisa de documentos padrão («RAG Search») e não têm Wiki nem grafo de conhecimento. O modelo **Legal and contracts** constrói um grafo de conhecimento na sua base de conhecimento **Contracts and amendments** (consulte [Legal and Contracts](industry-templates/legal-and-contracts.md)). A opção Wiki e a definição do grafo de conhecimento são oferecidas nas definições da base de conhecimento, e ambos os agentes aparecem na lista de agentes. Testámos o Wiki e o grafo de conhecimento em bases de conhecimento de demonstração separadas, não de ponta a ponta nos modelos setoriais.
## O que está ativado no seu ambiente?

Em Definições, Organização, Funções, vê o estado de cada função. Aplica-se à sua organização e pode diferir do nosso ambiente de teste.

* **Ativo:** a organização permite a função. Por exemplo, os modelos que adicionou só podem ser usados enquanto a função de modelos próprios (**Own models**) estiver em **Ativo**.
* **Desativado:** a função é oferecida, mas está desativada. Verifique os pré-requisitos; depois um administrador pode ativá-la.
* **Ainda não disponível:** a função não é oferecida de momento no seu ambiente e não a pode ativar.

No nosso ambiente de teste (verificado a 14 de dezembro de 2026), modelos próprios e serviços MCP estavam ativados. Pesquisa web, fontes de dados externas, ambiente de código e canais apresentavam Ainda não disponível. É um exemplo, não uma promessa: não nos comprometemos com estas funções, nem com um canal ou uma ligação concretos, para o seu ambiente. Decide o que é apresentado em Definições, Organização, Funções. A exibição de um interruptor não prova uma ligação utilizável.

[Administração](administration.md) · [Como trabalhar com vários agentes](multi-agent.md)

Consulte também: [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md#fazer-uma-pergunta-e-abrir-a-fonte) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

# Especialista em grafo de conhecimento · Rastrear dependências

A Demo Nord fornece P7 e P8. Em setembro termina apenas o fornecimento de P7. Que linhas de produção precisam de uma alternativa nessa data?

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

**Ficheiros** · R57.pdf

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.

## Ativar o grafo de conhecimentos

A entrada não aparece no chat? Verifique primeiro a organização e depois a base de conhecimentos individual. Necessita das permissões de gestão adequadas. Se não vir o espaço da organização, contacte o seu administrador.

### 1. Ativar a organização

Abra as definições no Company Brain e mude para Organização. Procure o grafo de conhecimentos nas funcionalidades. Verifique se se encontra na organização pretendida. O interruptor aplica-se a toda a organização.

Se as opções aparecerem em inglês, procure **Knowledge graph** na organização e **Advanced** na base de conhecimento.

<figure><img src="../../../.gitbook/assets/cb-select-pt-setting.png" alt="Ativar a organização"><figcaption><p>Ativar a organização</p></figcaption></figure>

Ative o interruptor e aguarde a confirmação. Segundo a interface, a alteração pode demorar até 30 segundos. Abra depois novamente o Company Brain e verifique a seleção de agentes. Uma janela já aberta pode ainda mostrar o estado anterior.

Se o agente continuar a não aparecer, abra as bases de conhecimento, aguarde até ver a lista e inicie uma nova conversa nessa página. Volte a verificar o menu.

### 2. Ativar a extração na base de conhecimentos

Abra as definições da base de conhecimentos de exercícios. Despliegue Avançado, selecione Grafo de conhecimentos e ative a extração de entidades e relações. As entidades aqui são fornecedor, bomba, fábrica e linha.

<figure><img src="../../../.gitbook/assets/cb-select-pt-graph.png" alt="Ativar a extração na base de conhecimentos"><figcaption><p>Ativar a extração na base de conhecimentos</p></figcaption></figure>

### 3. Selecionar tipos de relação

Introduza individualmente os três tipos de relação abaixo. Depois de cada termo, clique na sugestão. Verifique se permanecem três entradas separadas com uma pequena cruz. O texto introduzido sozinho pode desaparecer ao sair do campo.

`fornece` · `utiliza` · `opera`

Os três termos abaixo descrevem relações no exemplo. Para os seus próprios ficheiros, utilize as designações habituais na sua empresa. A pesquisa automática por novos tipos de relação não é necessária para este exercício.

<figure><img src="../../../.gitbook/assets/cb-select-pt-tags.png" alt="Selecionar tipos de relação"><figcaption><p>Selecionar tipos de relação</p></figcaption></figure>

### 4. Testar com texto de exemplo

Copie o parágrafo seguinte de R57 para o campo de texto de exemplo. Inicie a extração. Verifique a lista de relações da esquerda para a direita. Se aparecer apenas uma mensagem de erro genérica, verifique primeiro os tipos de relação selecionados.

```text
Demo Nord fornece a P7. A fábrica Norte utiliza a P7 na linha L1. A fábrica Sul utiliza a P7 na linha L2. A fábrica Oeste utiliza exclusivamente a P8 na linha L3. A conversão afeta as linhas que utilizam a P7. Não existem informações sobre subfornecedores.
```

No teste, estavam visíveis quatro relações. Uma delas liga Demo Nord a P7. As linhas constavam do texto. Verifique se o grafo inclui também a ligação da fábrica à linha. Uma lacuna no grafo não prova uma falha.

Guarde as definições e adicione os ficheiros. Em documentos já existentes, verifique se foram criadas relações. Se necessário, teste um novo processamento numa cópia de exercício separada.

No wiki, a vista de grafo mostra referências entre páginas. Para a questão técnica, necessita das relações extraídas dos documentos. Peça as fontes se uma ligação aparecer apenas no resumo.

Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

## Experimentar no chat

1. Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.
2. Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.
3. Configure a extração conforme descrito abaixo. Pergunte pelo caminho do fornecedor ao produto, à fábrica e à linha. Abra o R57 e verifique cada ligação individualmente.

**Especialista em grafo de conhecimento** ↔ Wissensgraph-Experte

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

```text
Que fábricas e linhas estão ligadas a Demo Nord através de P7? Mostra as relações com fontes. Responde em português em até três frases curtas com fontes.
```

<figure><img src="../../../.gitbook/assets/cb-select-pt-in5.png" alt="Pergunta inicial · Especialista em grafo de conhecimento"><figcaption><p>Pergunta inicial · Especialista em grafo de conhecimento</p></figcaption></figure>

## Resposta do teste

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

<figure><img src="../../../.gitbook/assets/cb-select-pt-out5.png" alt="Especialista em grafo de conhecimento · R57.pdf"><figcaption><p>Especialista em grafo de conhecimento · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-pt-proof.png" alt="Verificar chamadas de ferramentas"><figcaption><p>Verificar chamadas de ferramentas</p></figcaption></figure>

Abra a fonte indicada e compare a resposta com a solução de controlo. Se faltar uma ligação para a fonte, abra o ficheiro diretamente na base de conhecimentos. Uma resposta sozinha ainda não mostra qual ferramenta o agente utilizou de facto.

### Solução de controlo

A Demo Nord fornece P7. A fábrica Norte utiliza P7 em L1 e a fábrica Sul em L2. A fábrica Oeste utiliza P8 em L3. Apenas o fornecedor comum ainda não torna L3 uma linha afetada.

### Se algo faltar

Sem o R57 faltam os dados sobre as linhas. Uma pesquisa de texto pode dar uma resposta, embora falte uma aresta no grafo. Verifique as chamadas de ferramentas e a lista de relações antes de considerar uma ligação como extraída.

## Dez perguntas para copiar

A primeira pergunta corresponde ao teste. As outras nove perguntas são exercícios para a sua própria base de conhecimentos. As referências às fontes nas gravações referem-se aos dados de exemplo.

1. Que fábricas e linhas estão ligadas a Demo Nord através de P7? Mostra as relações com fontes.
2. Que produtos fornece Demo Nord segundo as fontes?
3. Que linha na fábrica Norte utiliza P7?
4. Que bomba é utilizada na L2?
5. Porque é que a L3 não faz parte da transição de P7?
6. Que fábricas dependem do mesmo tipo de bomba?
7. Que comprovativos estão ligados a P7?
8. Que ligação existe entre Demo Nord e a fábrica Oeste?
9. Para que ligações falta um comprovativo sobre subfornecedores?
10. Que linhas os aprovisionamentos deveriam contactar em caso de avaria de P7?

## Quando deve mudar

Para o cálculo do valor do pedido, utilize o agente de tabelas. Para regras ou responsabilidades, abra o wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Perguntas ao wiki](wiki-questioner.md) · [Analista de dados DocBits](docbits-data-analyst.md)

## Continuar a trabalhar em equipa

Para verificações recorrentes, pode configurar um agente próprio com os acessos de leitura necessários. Teste a tarefa primeiro no chat. Limite uma futura automatização a um rascunho interno e verifique o histórico antes de cada utilização regular.

### Instruções para o agente próprio

```text
Determine para cada comunicação do fornecedor os produtos, fábricas e linhas afetados. Indique a fonte de cada ligação. Sinalize ligações indiretas e comprovações em falta para a direção da fábrica.
```

[Colaboração de vários agentes](../multi-agent.md) · [Configurar agentes próprios](../agents.md) · [Automatizações](../automations.md) · [Base de conhecimentos e pesquisa](../knowledge-bases-and-search.md)

[Voltar à seleção](../choose-the-right-agent.md)

# Perguntas ao wiki · Compreender um processo

Uma nova colega assume o aprovisionamento. Ainda não conhece os nomes dos ficheiros e quer perceber quem prepara uma alteração e quem a confirma.

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

**Ficheiros** · W57.pdf

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.

<figure><img src="../../../.gitbook/assets/cb-select-pt-index.png" alt="Base de conhecimentos e pesquisa"><figcaption><p>Base de conhecimentos e pesquisa</p></figcaption></figure>

Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

## Experimentar no chat

1. Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.
2. Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.
3. Abra o separador Wiki na base de conhecimento. Aguarde pela geração das páginas. Comece no chat com a pergunta sobre o processo. Siga uma ligação temática até à instrução de trabalho W57.

**Perguntas ao wiki** ↔ Wiki-Fragen

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

```text
Escreve em português de Portugal para uma nova colega. Começa por «A equipa de compras». Segundo a wiki, quem prepara, verifica e confirma a mudança de fornecedor de P7? Indica a fonte original e usa o título da página sem o alterar. Responde em português em até três frases curtas com fontes.
```

<figure><img src="../../../.gitbook/assets/cb-select-pt-in3.png" alt="Pergunta inicial · Perguntas ao wiki"><figcaption><p>Pergunta inicial · Perguntas ao wiki</p></figcaption></figure>

## Resposta do teste

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

<figure><img src="../../../.gitbook/assets/cb-select-pt-out3.png" alt="Perguntas ao wiki · W57.pdf"><figcaption><p>Perguntas ao wiki · W57.pdf</p></figcaption></figure>

Abra a fonte indicada e compare a resposta com a solução de controlo. Se faltar uma ligação para a fonte, abra o ficheiro diretamente na base de conhecimentos. Uma resposta sozinha ainda não mostra qual ferramenta o agente utilizou de facto.

### Solução de controlo

O aprovisionamento regista a rescisão e determina as fábricas. O controlo de qualidade verifica Z17 e Z18. Se faltar uma data, solicita-a por escrito. Só após a verificação a direção da fábrica confirma a conversão.

### Se algo faltar

Verifique sem o W57 se a responsabilidade pela confirmação permanece em aberto. Se faltarem páginas wiki, verifique a indexação, a criação automática e o estado de processamento. Para uma citação exata, leia o W57 no original.

## Dez perguntas para copiar

A primeira pergunta corresponde ao teste. As outras nove perguntas são exercícios para a sua própria base de conhecimentos. As referências às fontes nas gravações referem-se aos dados de exemplo.

1. Escreve em português de Portugal para uma nova colega. Começa por «A equipa de compras». Segundo a wiki, quem prepara, verifica e confirma a mudança de fornecedor de P7? Indica a fonte original e usa o título da página sem o alterar.
2. Que passos realiza a equipa de compras após a receção de uma rescisão?
3. Que comprovativos verifica o controlo de qualidade?
4. Quem confirma a transição?
5. Como procede a equipa quando falta uma data?
6. Porque é que um rascunho não é suficiente para a transição?
7. Onde encontro a instrução de trabalho original para a transmissão?
8. Que artigos deve uma nova colega ler primeiro?
9. O que deve saber o substituto sobre P7 e P8?
10. Que pontos para a integração continuam em aberto na Wiki?

## Quando deve mudar

Para a redação exata, utilize a pesquisa de documentos. Se quiser saber que linha da fábrica está afetada, verifique as relações no grafo de conhecimento.

[Standard](standard.md) · [Thorough](thorough.md) · [Analista de dados DocBits](docbits-data-analyst.md) · [Especialista em grafo de conhecimento](knowledge-graph-expert.md)

## Continuar a trabalhar em equipa

Para verificações recorrentes, pode configurar um agente próprio com os acessos de leitura necessários. Teste a tarefa primeiro no chat. Limite uma futura automatização a um rascunho interno e verifique o histórico antes de cada utilização regular.

### Instruções para o agente próprio

```text
Crie a partir das páginas wiki liberadas uma lista de verificação para a substituição. Indique a tarefa, a função responsável e a fonte original. Sinalize comprovações em falta e instruções desatualizadas.
```

[Colaboração de vários agentes](../multi-agent.md) · [Configurar agentes próprios](../agents.md) · [Automatizações](../automations.md) · [Base de conhecimentos e pesquisa](../knowledge-bases-and-search.md)

[Voltar à seleção](../choose-the-right-agent.md)

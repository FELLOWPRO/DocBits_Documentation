# Thorough · Comparar vários documentos

O contrato vigora até dezembro, o documento indica setembro. Verifique em vários passos que regra se aplica a que produto.

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

**Ficheiros** · V57.pdf · N57.pdf · K57.pdf

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.

Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

## Experimentar no chat

1. Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.
2. Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.
3. Utilize toda a base de conhecimento de exercícios ou anexe em conjunto V57, N57 e K57. Exija um resultado por produto. Abra as chamadas de ferramentas e compare os trechos de texto indicados.

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

```text
Escreve a resposta em português de Portugal para a equipa de compras. Compara V57, N57 e K57. Começa por «O fornecimento de P7 termina» e explica também que prazo se aplica a P8. Indica a fonte de cada data. Responde em português em até três frases curtas com fontes.
```

<figure><img src="../../../.gitbook/assets/cb-select-pt-in2.png" alt="Pergunta inicial · Thorough"><figcaption><p>Pergunta inicial · Thorough</p></figcaption></figure>

## Resposta do teste

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

<figure><img src="../../../.gitbook/assets/cb-select-pt-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Abra a fonte indicada e compare a resposta com a solução de controlo. Se faltar uma ligação para a fonte, abra o ficheiro diretamente na base de conhecimentos. Uma resposta sozinha ainda não mostra qual ferramenta o agente utilizou de facto.

### Solução de controlo

O V57 indica 31.12.2027. O N57 antecipa o termo apenas para o P7, para 30.09.2027. O K57 confirma esta data. O P8 mantém-se em 31.12.2027. O aprovisionamento precisa de uma solução alternativa mais cedo para o P7.

### Se algo faltar

Remova o N57 da cópia de teste. O K57 indica a data de fim de fornecimento, mas não explica a alteração face ao V57. Uma boa resposta identifica esta lacuna.

## Dez perguntas para copiar

A primeira pergunta corresponde ao teste. As outras nove perguntas são exercícios para a sua própria base de conhecimentos. As referências às fontes nas gravações referem-se aos dados de exemplo.

1. Escreve a resposta em português de Portugal para a equipa de compras. Compara V57, N57 e K57. Começa por «O fornecimento de P7 termina» e explica também que prazo se aplica a P8. Indica a fonte de cada data.
2. Que indicação de V57 é substituída para P7 por N57?
3. K57 e N57 contradizem-se quanto ao fim do fornecimento?
4. Que conclusão apenas K57 permite tirar quanto a P8?
5. Que informações comprovam a receção e o fim do fornecimento?
6. Que documento devo abrir para verificar o prazo de vigência de P8?
7. A adenda alterou os preços? Justifica a tua afirmação.
8. Está indicado um fornecedor substituto e aprovado para P7?
9. O que se pode dizer sem a adenda sobre o desvio do contrato?
10. Cria uma lista de transmissão com regra original, alteração, comprovativo e questão em aberto.

## Quando deve mudar

Para uma única localização da fonte, o primeiro agente é suficiente. Se precisar do valor dos pedidos afetados, utilize o agente de tabelas.

[Standard](standard.md) · [Perguntas ao wiki](wiki-questioner.md) · [Analista de dados DocBits](docbits-data-analyst.md) · [Especialista em grafo de conhecimento](knowledge-graph-expert.md)

## Continuar a trabalhar em equipa

Para verificações recorrentes, pode configurar um agente próprio com os acessos de leitura necessários. Teste a tarefa primeiro no chat. Limite uma futura automatização a um rascunho interno e verifique o histórico antes de cada utilização regular.

### Instruções para o agente próprio

```text
Compare em cada nova versão contratual produto, data, exceção e fontes. Separe a regra do desvio. Prepare uma lista de questões em aberto para o aprovisionamento.
```

[Colaboração de vários agentes](../multi-agent.md) · [Configurar agentes próprios](../agents.md) · [Automatizações](../automations.md) · [Base de conhecimentos e pesquisa](../knowledge-bases-and-search.md)

[Voltar à seleção](../choose-the-right-agent.md)

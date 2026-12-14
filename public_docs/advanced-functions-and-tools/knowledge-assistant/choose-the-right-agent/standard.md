# Standard · Encontrar uma data

Está a telefonar para a fábrica e precisa da data de fim de fornecimento do P7. Basta uma pergunta precisa sobre um único valor.

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

**Ficheiros** · K57.pdf

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.

Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

## Experimentar no chat

1. Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.
2. Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.
3. Abra o K57.pdf através do clipe ou selecione a base de conhecimento de exercícios. Faça a pergunta indicando a referência do documento. Abra a indicação da fonte junto à data.

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

```text
Em que data termina, segundo K57, o fornecimento de P7? Indica a fonte. Responde em português em até três frases curtas com fontes.
```

<figure><img src="../../../.gitbook/assets/cb-select-pt-in1.png" alt="Pergunta inicial · Standard"><figcaption><p>Pergunta inicial · Standard</p></figcaption></figure>

## Resposta do teste

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

<figure><img src="../../../.gitbook/assets/cb-select-pt-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Abra a fonte indicada e compare a resposta com a solução de controlo. Se faltar uma ligação para a fonte, abra o ficheiro diretamente na base de conhecimentos. Uma resposta sozinha ainda não mostra qual ferramenta o agente utilizou de facto.

### Solução de controlo

O K57 confirma a data de fim de fornecimento do P7 em 30.09.2027. O 15.06.2027 é a data de receção do documento. Esta fonte não diz nada sobre o P8.

### Se algo faltar

Deixe o K57 de fora e pergunte pela data de receção do documento. No contrato consta apenas a regra de documentação. Não confunda a duração do contrato com a receção da rescisão.

## Dez perguntas para copiar

A primeira pergunta corresponde ao teste. As outras nove perguntas são exercícios para a sua própria base de conhecimentos. As referências às fontes nas gravações referem-se aos dados de exemplo.

1. Em que data termina, segundo K57, o fornecimento de P7? Indica a fonte.
2. Quando foi recebido o documento K57?
3. Quem enviou a rescisão?
4. Que bomba é mencionada em K57?
5. Segundo K57, já existe um fornecedor substituto confirmado?
6. Quando termina o prazo de vigência no contrato original V57?
7. Qual é o prazo de pré-aviso em V57?
8. Que produtos são mencionados em V57?
9. Quem documenta, segundo V57, a receção?
10. Como se chama o certificado de ensaio para P7 segundo W57?

## Quando deve mudar

Assim que estiverem dois prazos em causa, compare o contrato original e a adenda com o segundo agente.

[Thorough](thorough.md) · [Perguntas ao wiki](wiki-questioner.md) · [Analista de dados DocBits](docbits-data-analyst.md) · [Especialista em grafo de conhecimento](knowledge-graph-expert.md)

## Continuar a trabalhar em equipa

Para verificações recorrentes, pode configurar um agente próprio com os acessos de leitura necessários. Teste a tarefa primeiro no chat. Limite uma futura automatização a um rascunho interno e verifique o histórico antes de cada utilização regular.

### Instruções para o agente próprio

```text
Registe para cada nova rescisão a data de receção, o produto afetado, a data de fim de fornecimento e a localização da fonte. Marque os dados desconhecidos e encaminhe-os ao aprovisionamento para verificação.
```

[Colaboração de vários agentes](../multi-agent.md) · [Configurar agentes próprios](../agents.md) · [Automatizações](../automations.md) · [Base de conhecimentos e pesquisa](../knowledge-bases-and-search.md)

[Voltar à seleção](../choose-the-right-agent.md)

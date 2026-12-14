# Analista de dados DocBits · Calcular com tabelas

O aprovisionamento precisa de um montante para os pedidos afetados. As linhas do P8 e dos pedidos cancelados distorceriam o total.

## Como preparar o exercício

[Transferir o pacote de exercícios (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/P7-V57-pt.zip)

O ZIP contém seis PDFs fictícios e um ficheiro CSV. Descompacte-o. Para a primeira tentativa, basta o K57.pdf. Para comparar os cinco agentes, necessita de uma base de conhecimentos de exercícios própria.

**Ficheiros** · B57.csv · B57.pdf

1. Abra as bases de conhecimentos no Company Brain. Crie uma base de conhecimentos baseada em documentos e chame-lhe P7 Demo · V57. Utilize um espaço de testes com acesso restrito.
2. Antes de carregar, abra as definições avançadas. Ative a pesquisa RAG para excertos de texto e, para o exercício wiki, ative também a criação automática de páginas wiki. Para relações, siga primeiro as instruções do grafo de conhecimentos.

Guarde a base de conhecimentos. Adicione os sete ficheiros descompactados como documentos e inicie o processamento. Verifique a lista de ficheiros. Um texto pesquisável ainda não significa que o wiki e o grafo estejam prontos.

## Experimentar no chat

1. Abra um novo chat. Sob o campo de introdução, clique no agente atual e selecione o nome da tabela. Escreva @V57 e selecione a base de conhecimentos na lista de resultados. Um único resultado de ficheiro limita a pergunta a esse ficheiro.
2. Antes de enviar, verifique o nome por cima do campo de introdução. Remova fontes estranhas com a cruz. Limite adicionalmente o acesso através das permissões.
3. Selecione a base de conhecimento com B57.csv. Leia a regra de cálculo no B57.pdf. Pergunte por produto, estado, quantidade e preço unitário. Faça indicar as linhas utilizadas e compare o total com a tabela original.

**Analista de dados DocBits** ↔ DocBits Datenanalyst

Se visualizar apenas ficheiros individuais, verifique se está na organização correta e se possui direitos de leitura para a base de conhecimentos. Selecione entre os resultados a coleção com o ícone de pasta.

```text
Escreve em português de Portugal. Começa por «As encomendas confirmadas de P7». Em B57.csv, seleciona apenas as encomendas confirmadas de P7. Exclui os restantes produtos e as encomendas canceladas. Indica os números das encomendas e calcula o valor líquido por fábrica e no total (quantidade × preço unitário). Responde em português em até três frases curtas com fontes.
```

<figure><img src="../../../.gitbook/assets/cb-select-pt-in4.png" alt="Pergunta inicial · Analista de dados DocBits"><figcaption><p>Pergunta inicial · Analista de dados DocBits</p></figcaption></figure>

## Resposta do teste

A captura de ecrã mostra um teste com os originais em alemão dos ficheiros de exercícios. No download encontra a versão no seu idioma. As identificações de ficheiros e os números mantêm-se. A formulação e os pontos de referência podem diferir.

<figure><img src="../../../.gitbook/assets/cb-select-pt-out4.png" alt="Analista de dados DocBits · B57.csv · B57.pdf"><figcaption><p>Analista de dados DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Abra a fonte indicada e compare a resposta com a solução de controlo. Se faltar uma ligação para a fonte, abra o ficheiro diretamente na base de conhecimentos. Uma resposta sozinha ainda não mostra qual ferramenta o agente utilizou de facto.

### Solução de controlo

Para o P7, B01 e B02 na fábrica Norte somam 1900 EUR. B03 na fábrica Sul resulta em 1200 EUR. O valor líquido confirmado é 3100 EUR. B04 está cancelado e B05 pertence ao P8. O montante é um valor de encomenda, não uma previsão de custos adicionais.

O ficheiro CSV não indica a moeda. B57.pdf confirma que os preços unitários estão em euros.

Apenas encomendas confirmadas para a P7 contam para o valor líquido afetado. A coluna quantidade contém números de peças. O preço unitário está indicado em EUR. Linhas canceladas não contam.

| Encomenda | Fábrica | Produto | Estado | Quantidade | Preço unitário (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Norte | P7 | Confirmada | 10 | 120 |
| B02 | Norte | P7 | Confirmada | 5 | 140 |
| B03 | Sul | P7 | Confirmada | 8 | 150 |
| B04 | Norte | P7 | Cancelada | 3 | 120 |
| B05 | Oeste | P8 | Confirmada | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Se algo faltar

Aparece a fábrica Oeste ou o total de 3500? Verifique a linha B05. Essa encomenda de 400 é de P8. Peça os números das linhas usadas e confirme o produto e o estado de cada uma antes de aceitar o valor. Se a tabela não for encontrada, verifique a importação do ficheiro CSV ou Excel e os nomes das colunas. O B57.pdf por si só não contém montantes. Em caso de divergência, controle o estado, o produto e o formato dos números.

## Dez perguntas para copiar

A primeira pergunta corresponde ao teste. As outras nove perguntas são exercícios para a sua própria base de conhecimentos. As referências às fontes nas gravações referem-se aos dados de exemplo.

1. Escreve em português de Portugal. Começa por «As encomendas confirmadas de P7». Em B57.csv, seleciona apenas as encomendas confirmadas de P7. Exclui os restantes produtos e as encomendas canceladas. Indica os números das encomendas e calcula o valor líquido por fábrica e no total (quantidade × preço unitário).
2. Quantas encomendas confirmadas de P7 contém a tabela?
3. Quantas unidades de P7 estão confirmadas por fábrica?
4. Qual é o valor da encomenda cancelada?
5. Que linhas utilizaste para o valor confirmado de P7?
6. Qual é o valor líquido confirmado de P8?
7. Qual é a diferença entre os valores confirmados de P7 e P8?
8. Que percentagem do valor confirmado de P7 corresponde à fábrica Sul?
9. Qual seria o resultado para P7 se a encomenda cancelada fosse incluída incorretamente?
10. As somas das fábricas coincidem com o valor total de todas as encomendas confirmadas?

## Quando deve mudar

Se quiser saber se a encomenda é registada na adenda, mude para a comparação de contratos. Para a relação entre encomenda e linha, precisa adicionalmente de uma comprovação de utilização.

[Standard](standard.md) · [Thorough](thorough.md) · [Perguntas ao wiki](wiki-questioner.md) · [Especialista em grafo de conhecimento](knowledge-graph-expert.md)

## Continuar a trabalhar em equipa

Para verificações recorrentes, pode configurar um agente próprio com os acessos de leitura necessários. Teste a tarefa primeiro no chat. Limite uma futura automatização a um rascunho interno e verifique o histórico antes de cada utilização regular.

### Instruções para o agente próprio

```text
Calcule para cada nova lista de encomendas os valores líquidos confirmados por produto e fábrica. Indique filtros, linhas utilizadas e um total de controlo. Encaminhe as linhas incompletas para verificação.
```

[Colaboração de vários agentes](../multi-agent.md) · [Configurar agentes próprios](../agents.md) · [Automatizações](../automations.md) · [Base de conhecimentos e pesquisa](../knowledge-bases-and-search.md)

[Voltar à seleção](../choose-the-right-agent.md)

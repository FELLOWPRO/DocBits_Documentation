# Configurar uma base de conhecimento

Ao criar uma base de conhecimento, decide como o DocBits lê os seus documentos. Esta página explica cada escolha com um exemplo, para que acerte à primeira. Algumas escolhas não podem ser alteradas depois de a base de conhecimento conter documentos.

{% hint style="info" %}
Na caixa de diálogo **Criar Base de Conhecimento** vê primeiro apenas o nome. Abra a linha **Advanced** para ver o tipo, a indexação, a descrição, a fragmentação e as restantes definições abaixo. As definições de uma base de conhecimento existente abrem-se com o símbolo de roda dentada junto ao separador **Documents**.
{% endhint %}

## Passo 1: escolher o tipo

| Tipo | Escolha-o quando | Exemplo |
| --- | --- | --- |
| **Baseado em documentos** | Tem ficheiros que as pessoas leem: contratos, diretrizes, manuais, guias de remessa. | Uma pasta de contratos com fornecedores. Pergunta «Qual é o prazo de pré-aviso no contrato com o fornecedor X?» e a resposta nomeia o contrato. |
| **Perguntas e Respostas Frequentes** | Já tem uma lista de perguntas com respostas fixas. | A lista da sua equipa de suporte «Como reponho a palavra-passe?» com a resposta aprovada. |

* **Baseado em documentos** lê ficheiros inteiros e divide-os em passagens. É a escolha certa para a maioria das bases de conhecimento.
* **Perguntas e Respostas Frequentes** destina-se a listas estruturadas de perguntas e respostas, não a documentos normais. Uma base de conhecimento de FAQ tem as suas próprias **FAQ Settings** e não oferece as definições de indexação, fragmentação, avançadas e de grafo abaixo.

{% hint style="warning" %}
O tipo não pode ser alterado depois de a base de conhecimento conter conteúdo.
{% endhint %}

## Passo 2: escolher como os documentos são indexados

| Indexação | O que faz | Escolha-a quando |
| --- | --- | --- |
| **Busca RAG** | Corta cada documento em passagens e torna-as pesquisáveis por significado e por palavra-chave. | Quer respostas precisas a partir de passagens concretas: «O que diz a cláusula 7?» |
| **Base de conhecimento Wiki** | Constrói páginas de resumo ligadas a partir dos seus documentos, com a ajuda do modelo de linguagem. | Quer uma visão geral e as ligações entre temas: «Que produtos entrega este fornecedor?» |

Pode ativar as duas.

{% hint style="warning" %}
Só pode alterar a indexação enquanto a base de conhecimento estiver vazia. Se adicionar primeiro documentos, tem de esvaziar a base de conhecimento para a alterar.
{% endhint %}

## Passo 3: descrever a base de conhecimento

A **Descrição da Base de Conhecimento** (até 200 carateres) diz às pessoas e aos agentes o que há lá dentro. Os agentes leem-na para decidir se uma pergunta pertence a esta base de conhecimento, por isso uma boa descrição encaminha as perguntas certas para o sítio certo.

Uma boa descrição nomeia:

* o tema («Contratos com fornecedores 2023 a 2026»),
* o tipo de documentos («contratos e adendas em PDF assinados»),
* para que não serve («sem faturas, essas estão na base de conhecimento Faturas»).

**Descrição gerada por IA:** carregue documentos, espere até os resumos estarem prontos e use **Generate AI description**. O DocBits escreve a descrição a partir dos documentos. Nunca substitui o seu próprio texto; use **Use as description** para a copiar para o campo de descrição (é cortada em 200 carateres) e guarde. O cartão lista também temas e perguntas típicas e mostra quando foi gerada e a partir de quantos documentos.

{% hint style="info" %}
Gerar exige uma suborganização. Se trabalha na organização principal, escolha primeiro uma suborganização. Na organização principal não é possível criar nem carregar nada.
{% endhint %}

## Passo 4: escolher o tipo de documento (fragmentação)

O DocBits corta cada documento em passagens (chunks). Passagens demasiado pequenas perdem contexto; passagens demasiado grandes tornam as respostas vagas. Os botões **Document kind** preenchem valores razoáveis para os casos mais comuns. Pode continuar a alterar cada valor depois.

| Tipo de documento | Como divide | Escolha-o para |
| --- | --- | --- |
| **Standard** | Escolhe uma estratégia por documento. As passagens pequenas devolvem a secção que as rodeia. | Documentos mistos. Comece aqui em caso de dúvida. |
| **Scans** | Divide por frases com mais sobreposição, porque o texto lido de digitalizações não tem títulos. | Cartas digitalizadas, faxes, páginas fotografadas. |
| **Long reports** | Divide nos títulos em passagens maiores e devolve a secção que as rodeia. | Relatórios anuais, relatórios de auditoria, manuais com capítulos. |
| **Tables / Excel** | Mantém as tabelas juntas, sem sobreposição. Os resumos nomeiam a folha e cada coluna. | Listas de preços, listas de stock, folhas de cálculo. |
| **Contracts** | Divide nas cláusulas e nos títulos, com sobreposição, para que uma cláusula mantenha o seu contexto. Alemão e inglês. | Contratos, condições gerais, contratos-quadro. |
| **Custom** | Aparece automaticamente quando os seus valores não correspondem a nenhuma predefinição. O DocBits indica a predefinição mais próxima. | Tudo o que ajustou manualmente. |

Em **Chunking Settings** pode também definir o tamanho das passagens, a sobreposição entre elas, a fragmentação pai-filho e indicações de idioma. **Preview chunking** permite colar um texto de exemplo e ver como seria dividido, sem carregar um documento.

{% hint style="warning" %}
Verifique os seus valores depois de guardar as definições de fragmentação. Em testes anteriores, guardar o tamanho das secções nem sempre teve efeito.
{% endhint %}

## Passo 5: definições avançadas

Todas são opcionais. Alteram o tempo que um documento demora a ser processado.

| Definição | O que faz | Exemplo |
| --- | --- | --- |
| **AI Question Generation** | Escreve perguntas relacionadas para cada passagem enquanto o documento é lido. Ajuda a pesquisa a encontrar uma passagem quando alguém pergunta com outras palavras. O processamento demora mais. Pode definir o modelo, o número de perguntas (1 a 10) e instruções. | Instrução: «Escreva as perguntas como as faria um comprador do departamento de compras.» |
| **Automatic Tagging** | Depois da leitura, escolhe etiquetas adequadas entre as que já criou. Nunca cria nem elimina etiquetas e custa uma chamada adicional ao modelo. Pode limitar as etiquetas por documento e ignorar documentos que já tenham etiquetas. | As etiquetas «Contrato», «Fatura», «Proposta» são atribuídas automaticamente. |
| **Auto-generate knowledge base description** | Mantém a descrição atualizada depois de documentos serem adicionados, removidos ou resumidos de novo. | Uma base de conhecimento que cresce todas as semanas. |
| **Table Metadata Instructions** | Acrescenta contexto de negócio aos resumos de ficheiros CSV e Excel. | «Esta é uma lista de preços. Os montantes estão em EUR e por 100 unidades.» |

## Passo 6: grafo de conhecimento

O **Knowledge Graph** é uma definição à parte. Aparece em **Indexing & Parsing** apenas quando o seu administrador ativou a função **Knowledge graph** para a organização e trabalha numa suborganização. Ative **Enable Entity-Relationship Extraction** e o DocBits lê o texto e encontra as coisas que nele constam (entidades, como empresas, pessoas ou produtos) e como estão ligadas (relações).

Exemplo: da frase «A Müller GmbH entrega a bomba P-200 à fábrica de Hamburgo», o grafo guarda *Müller GmbH*, *bomba P-200* e *Hamburgo* como entidades, com as relações «entrega» e «localizado em».

Pode introduzir os tipos de relação a procurar, acrescentar instruções como «concentre-se nas partes do contrato, nos montantes e nas datas» e testar a extração com um texto de exemplo antes de a usar.

{% hint style="info" %}
Isto não é o mesmo que o grafo de ligações dentro de um Wiki. O grafo do Wiki mostra referências entre páginas do Wiki. O Knowledge Graph mostra entidades e relações extraídas do seu texto. O resultado é apresentado no [Explorador de Gráficos de Conhecimento](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-pt.png" alt="Separador Base de conhecimento com o botão Criar Base de Conhecimento, um aviso sobre bases de conhecimento de toda a organização e cartões de bases de conhecimento com a contagem de documentos"><figcaption><p>O separador Base de conhecimento.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-pt.png" alt="Caixa de diálogo Criar Base de Conhecimento, Informações básicas, com nome, tipo Baseado em documentos ou Perguntas e Respostas Frequentes, estratégia de indexação Busca RAG ou Base de conhecimento Wiki e descrição"><figcaption><p>A caixa de diálogo «Criar Base de Conhecimento».</p></figcaption></figure>

## Próximos passos

* [O que é a base de conhecimento do DocBits?](what-is-the-knowledge-base.md)
* [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md)
* [Escolher o agente certo](choose-the-right-agent.md)

# Modelos, limites e glossário

Esta página explica o que o Knowledge Assistant utiliza para ler, pesquisar e responder, o que o grafo de conhecimento não consegue fazer e os termos usados nesta secção.

## O que utiliza

O Knowledge Assistant trabalha com modelos de diferentes funções. A plataforma disponibiliza-os.

| Função | O que faz |
| --- | --- |
| **Modelo de embeddings** | Transforma texto em números para que possam ser encontradas passagens semelhantes. É usado ao ler os documentos e quando faz uma pergunta |
| **Modelo de reranking** | Ordena as passagens encontradas consoante a forma como respondem à pergunta |
| **Modelo de chat** | Escreve a resposta. Lê também documentos para propor os tipos de ligação do grafo de conhecimento |
| **Modelo de visão** | Lê fotos e imagens nos documentos |

As perguntas sobre o local de processamento, o modelo de linguagem utilizado e os contratos de subcontratação de tratamento de dados são respondidas para o seu ambiente, de forma vinculativa, na sua proposta. Esta documentação não faz qualquer afirmação a esse respeito.

## Onde fica guardado o grafo de conhecimento

As ligações do grafo de conhecimento são guardadas no mesmo sistema de pesquisa que os seus documentos (OpenSearch). A revisão dos tipos de ligação ([Rever os tipos de ligação](review-connection-types.md)) e as fontes ([Escolher de onde vem uma ligação](set-connection-source.md)) trabalham com este armazenamento. Se uma base de conhecimento usar outro armazenamento de grafos, a revisão não é disponibilizada.

## Limites

* **Ocultos até à aprovação.** Com **Find new connection types automatically** ativado, os novos tipos de ligação só aparecem na pesquisa e no chat quando alguém os aprova.
* **Apenas documentos novos.** Ativar a definição e guardar uma regra de fonte aplicam-se aos documentos lidos depois. As ligações existentes não mudam.
* **Uma fonte por documento.** Um documento conta como documento, documento DocBits, tabela ou página wiki, nunca como dois em simultâneo.
* **As propostas dependem do modelo.** Os tipos de ligação que são propostos dependem do modelo de linguagem e dos seus documentos. Os nomes podem variar de documento para documento («emite», «emitiu»). Use **It is the same as …** para os fundir.
* **As regras por tipo de elemento** dependem do tipo que o modelo indica. São menos exatas do que as regras sobre tipos de ligação.
* **Tamanho.** A revisão lista no máximo os 100 tipos mais frequentes por lista. A lista de tipos aprovados comporta no máximo 50 tipos.
* **Quem pode decidir.** Só as pessoas que podem editar a base de conhecimento podem rever e decidir.

## Glossário

| Termo | Significado |
| --- | --- |
| **Base de conhecimento** | Uma coleção de documentos sobre os quais pode fazer perguntas |
| **Grafo de conhecimento** | As coisas encontradas nos documentos (elementos) e as ligações entre elas |
| **Elemento** | Uma coisa no grafo, por exemplo uma empresa, uma fatura ou uma encomenda |
| **Tipo de elemento** | O que é um elemento, por exemplo «Encomenda» ou «Fornecedor». Pode ser usado numa regra de fonte |
| **Ligação** | Uma relação entre dois elementos, por exemplo «A Mueller GmbH emite a fatura RE-2291» |
| **Tipo de ligação** | O género de uma ligação, por exemplo «emite» |
| **Aprovado, rejeitado** | A sua decisão sobre um tipo de ligação proposto. Os tipos rejeitados ficam ocultos e não voltam a ser propostos |
| **Fonte** | Onde uma ligação foi encontrada: documento, documento DocBits, tabela ou wiki |
| **Suborganização** | Uma parte da sua organização no DocBits. As bases de conhecimento e os documentos pertencem a suborganizações. Veja [O que pode e não pode fazer](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | A vista sobre todas as suborganizações. É só de leitura e os chats continuam privados. Para criar uma base de conhecimento ou carregar documentos, escolha primeiro uma suborganização |

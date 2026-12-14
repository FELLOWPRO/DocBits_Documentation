# Grafo de conhecimento: o que faz e quando ativá-lo

[Ativar o grafo de conhecimentos](choose-the-right-agent/knowledge-graph-expert.md)

Um **grafo de conhecimento** é um mapa das coisas que constam dos seus documentos e de como estão ligadas. Enquanto lê um documento, o Company Brain pode identificar **entidades** (empresas, pessoas, contratos, encomendas, produtos) e as **ligações** entre elas, por exemplo «o fornecedor emite a fatura» ou «a empresa é fiadora do contrato». Quando faz uma pergunta, o assistente pode seguir estas ligações para encontrar passagens relacionadas noutros documentos que uma simples pesquisa de texto não alcançaria.

O interruptor chama-se **Enable Entity-Relationship Extraction** nas definições de uma base de conhecimento. Esta página explica o que faz, o que custa e como usar o resultado.

{% hint style="info" %}
Todos os exemplos nesta página utilizam **dados de demonstração inventados**: empresas, números de contratos e pessoas fictícios. Não são dados de clientes.
{% endhint %}

## Quando ajuda

Vale a pena ativar o grafo quando as suas perguntas são sobre **relações entre documentos**:

* Que contratos tem uma parte e quem é fiador deles?
* Que filiais estão envolvidas num acordo?
* Que relatórios se referem a esta guia de remessa?

Pouco adianta para perguntas que pedem um valor num documento («Qual é o prazo de pré-aviso do contrato LV-2607-9239?»). A pesquisa normal responde a estas sem grafo, mais depressa e com menos esforço. Também não é um relatório: totais e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») continuam a provir do dashboard do DocBits.

{% hint style="warning" %}
**O grafo custa tempo e capacidade do modelo.** Quando ativado, o Company Brain faz uma chamada adicional ao modelo por cada passagem de texto que lê. A importação de documentos demora mais e consome mais da sua quota de modelo. Ative-o nas bases de conhecimento em que as ligações importam, não em todas.
{% endhint %}

## Dois interruptores, duas pessoas

Duas definições têm de estar ativadas para uma base de conhecimento construir um grafo:

| Definição | Quem | Onde |
| --- | --- | --- |
| **Knowledge graph** (função para toda a organização) | Administrador | **Company Brain** → **Settings** → **Organisation** → **Functions**. Desativada por predefinição. Consulte [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md#ativar-o-company-brain-administrador). |
| **Enable Entity-Relationship Extraction** (por base de conhecimento) | Quem puder editar a base de conhecimento | Base de conhecimento > **settings** (símbolo de roda dentada) > **Knowledge Graph** |

Se a secção **Knowledge Graph** não existir nas definições de uma base de conhecimento, a função está desativada para a sua organização ou não há armazenamento de grafos disponível. Fale com o seu administrador.

## Ativar numa base de conhecimento

1. Abra a base de conhecimento e escolha as suas **settings** (símbolo de roda dentada junto aos separadores **Documents** e **Graph**).
2. Abra **Knowledge Graph**.
3. Ative **Enable Entity-Relationship Extraction**.
4. Guarde.

Depois de ativado, surgem mais definições:

| Definição | O que faz |
| --- | --- |
| **Find new connection types automatically** | O assistente propõe também tipos de ligação que ninguém listou de antemão. As propostas ficam ocultas até as aprovar. Consulte [Rever os tipos de ligação](review-connection-types.md). |
| **Additional Extraction Instructions** | Diga ao assistente o que procurar, com as suas próprias palavras, até 4000 carateres. Por exemplo: «Concentre-se nas partes do contrato, montantes, datas de execução e responsabilidades.» O assistente devolve na mesma o resultado no formato fixo, pelo que o seu texto não pode estragar a extração. |
| **Relationship Types** | Os tipos de ligação a procurar, por exemplo `works_at` ou `issues`. Introduza-os manualmente ou deixe o assistente sugerir alguns. |
| **Sample Text** | Um texto curto seu para experimentar as definições. **Start Extraction** mostra as entidades e as ligações que o assistente encontra nele. Use-o para verificar as suas instruções antes de ler muitos documentos. |

Desativar a extração **apaga** o texto de exemplo e a lista de tipos de relação. As suas instruções adicionais são mantidas para a próxima vez.

## O que acontece aos documentos que já lá estão

A definição aplica-se aos documentos lidos **a partir de agora**. Quando a altera numa base de conhecimento que já contém documentos, o DocBits pergunta se deve **reconstruir o índice**: lê de novo todos os documentos existentes com a nova definição. Escolha **Confirm** para iniciar ou **Cancel** para deixar os documentos como estão. Se cancelar, pode iniciar a reconstrução mais tarde em **Data Sources**.

Uma reconstrução lê cada documento de novo. Com muitos documentos demora algum tempo e usa capacidade do modelo da mesma forma que a primeira importação.

{% hint style="info" %}
A **Indexing Strategy**, com as opções **RAG Search** e **Wiki Knowledge Base**, não pode ser alterada depois de uma base de conhecimento conter documentos, porque seria preciso indexar todos os documentos de novo. O grafo de conhecimento é uma definição à parte e oferece a reconstrução acima descrita.
{% endhint %}

## Usar o resultado

* **Separador Graph.** Abra o separador **Graph** da base de conhecimento para ver as entidades e as suas ligações numa imagem.
* **Chat.** A pesquisa segue as ligações automaticamente. Para perguntas sobre relações, escolha o agente **Especialista em grafo de conhecimento**. Ele procura a entidade no grafo e depois verifica cada nome, número e data nas passagens originais. Consulte [Escolher o agente certo](choose-the-right-agent.md).
* **Revisão.** Verifique os tipos de ligação propostos e as fontes das ligações como descrito em [Rever os tipos de ligação](review-connection-types.md) e [Escolher de onde vem uma ligação](set-connection-source.md).

## Não o confunda com o grafo do Wiki

O **Wiki** de uma base de conhecimento tem a sua própria imagem, que mostra que páginas do Wiki se referem umas às outras. É um mapa de ligações entre páginas. O grafo de conhecimento desta página mostra entidades e ligações que o assistente **encontrou nos seus documentos**. Os dois não dependem um do outro.

## Limites

* O grafo vale o que valer a extração. O assistente pode deixar escapar uma ligação ou nomear uma entidade de forma diferente em dois documentos. Verifique sempre a passagem de origem antes de confiar numa ligação.
* Sem grafo, o **Especialista em grafo de conhecimento** recorre a uma pesquisa de texto e di-lo.
* O grafo não dá aconselhamento jurídico nem toma decisões de aprovação, pagamento ou conformidade.

## Perguntas típicas

| Pergunta | Resposta |
| --- | --- |
| Não vejo **Knowledge Graph** nas definições. | A função **Knowledge graph** está desativada para a sua organização ou não há armazenamento de grafos disponível. Fale com o seu administrador. |
| Ativei-o, mas o separador Graph está vazio. | A definição aplica-se aos documentos lidos a partir de agora. Carregue documentos novos ou aceite a reconstrução dos existentes. Espere até o estado dos documentos ser **Completed**. |
| Porque é que a importação está agora mais lenta? | O assistente faz uma chamada adicional ao modelo por cada passagem de texto. Desative a extração nas bases de conhecimento em que não precisa de ligações. |
| Posso alterar **RAG Search** ou **Wiki Knowledge Base** mais tarde? | Não depois de a base de conhecimento conter documentos. Crie uma nova base de conhecimento ou esvazie primeiro a existente. |
| O grafo substitui o dashboard? | Não. Totais e filtros sobre muitos documentos provêm do dashboard do DocBits. |

Consulte também [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [Modelos, limites e glossário](models-limits-glossary.md).

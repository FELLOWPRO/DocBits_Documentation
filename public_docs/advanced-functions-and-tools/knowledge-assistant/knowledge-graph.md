# Grafo de conhecimento: o que faz e quando o ativar

Um **grafo de conhecimento** é um mapa das coisas que existem nos seus documentos e de como estão ligadas. Enquanto lê um documento, o Company Brain pode identificar **elementos** (empresas, pessoas, contratos, encomendas, produtos) e as **ligações** entre eles, por exemplo «o fornecedor emite a fatura» ou «a empresa é fiadora do contrato». Quando faz uma pergunta, o assistente pode seguir estas ligações para encontrar passagens relacionadas noutros documentos que uma pesquisa de texto simples não alcançaria.

O interruptor chama-se **Habilitar a extração de entidades e relacionamentos** (Enable Entity-Relationship Extraction) e encontra-se nas definições de uma base de conhecimento. Esta página explica o que faz, o que custa e como utilizar o resultado.

{% hint style="info" %}
Todos os exemplos desta página usam **dados de demonstração inventados**: empresas, números de contrato e pessoas fictícios. Não são dados de clientes.
{% endhint %}

## Quando ajuda

Vale a pena ativar o grafo quando as suas perguntas dizem respeito a **relações entre documentos**:

* Que contratos tem uma parte e quem é fiador deles?
* Que filiais estão envolvidas num acordo?
* Que relatórios se referem a esta guia de remessa?

Ajuda pouco em perguntas que pedem um valor num único documento («Qual é o prazo de pré-aviso no contrato LV-2607-9239?»). A pesquisa normal responde a estas sem grafo, mais depressa e com menos esforço. Também não é um relatório: totais e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») continuam a provir do dashboard do DocBits.

{% hint style="warning" %}
**O grafo custa tempo e capacidade do modelo.** Quando ativado, o Company Brain faz uma chamada adicional ao modelo por cada passagem de texto que lê. A importação de documentos demora mais e consome mais da sua quota de modelo. Ative-o nas bases de conhecimento em que as ligações são importantes, não em todas.
{% endhint %}

## Dois interruptores, duas pessoas

Têm de estar ativadas duas definições para que uma base de conhecimento construa um grafo:

| Definição | Quem | Onde |
| --- | --- | --- |
| **Knowledge graph** (função para toda a organização) | Administrador | **Settings** → **Module** → **Document Integration**, cartão **Company Brain**, **Functions**. Desativada por predefinição. Veja [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md#ativar-o-company-brain-administrador). |
| **Habilitar a extração de entidades e relacionamentos** (por base de conhecimento) | Quem pode editar a base de conhecimento | Base de conhecimento > **definições** (símbolo de engrenagem) > **Knowledge Graph** |

Se a secção **Knowledge Graph** não existir nas definições de uma base de conhecimento, a função está desativada para a sua organização ou não há armazenamento de grafos disponível. Fale com o seu administrador.

## Ativar numa base de conhecimento

1. Abra a base de conhecimento e escolha as suas **definições** (o símbolo de engrenagem junto aos separadores **Documents** e **Graph**).
2. Abra **Knowledge Graph**.
3. Ative **Habilitar a extração de entidades e relacionamentos**.
4. Guarde.

Depois de ativado, aparecem mais definições:

| Definição | O que faz |
| --- | --- |
| **Find new connection types automatically** | O assistente propõe também tipos de ligação que ninguém tinha indicado previamente. As propostas permanecem ocultas até as aprovar. Veja [Rever os tipos de ligação](review-connection-types.md). |
| **Instruções adicionais de extração** | Diga ao assistente, por palavras suas, o que procurar, até 4000 carateres. Por exemplo: «Concentre-se nas partes contratantes, nos valores, nas datas de execução e nas responsabilidades.» O assistente continua a devolver o resultado no formato fixo, pelo que o seu texto não pode quebrar a extração. |
| **Tipos de relacionamento** | Os géneros de ligações a procurar, por exemplo `works_at` ou `issues`. Introduza-os você mesmo ou deixe o assistente sugerir alguns. |
| **Texto de exemplo** | Um texto curto seu para experimentar as definições. **Iniciar extração** mostra os elementos e as ligações que o assistente encontra nele. Use-o para verificar as suas instruções antes de ler muitos documentos. |

Ao **desativar** a extração, o texto de exemplo e a lista de tipos de relacionamento são apagados. As suas instruções adicionais são mantidas para a próxima vez.

## O que acontece aos documentos que já existem

A definição aplica-se aos documentos lidos **a partir de agora**. Quando a altera numa base de conhecimento que já contém documentos, o DocBits pergunta se deve **reconstruir o índice** (**Reconstruir índice**): lê novamente todos os documentos existentes com a nova definição. Escolha **Confirmar** para iniciar ou **Cancelar** para manter os documentos como estão. Se cancelar, pode iniciar a reconstrução mais tarde a partir de **Fontes de Dados**.

Uma reconstrução lê novamente todos os documentos. Com muitos documentos demora algum tempo e consome capacidade do modelo da mesma forma que a primeira importação.

{% hint style="info" %}
A **Estratégia de indexação** com as suas opções **Busca RAG** e **Base de conhecimento Wiki** não pode ser alterada depois de uma base de conhecimento conter documentos, porque todos os documentos teriam de ser indexados novamente. O grafo de conhecimento é uma definição separada e oferece a reconstrução indicada acima.
{% endhint %}

## Utilizar o resultado

* **Separador Graph.** Abra o separador **Graph** da base de conhecimento para ver os elementos e as suas ligações numa imagem.
* **Chat.** A pesquisa segue as ligações automaticamente. Para perguntas sobre relações, escolha o agente **Knowledge Graph Expert**. Procura o elemento no grafo e depois verifica cada nome, número e data nas passagens de origem. Veja [Escolher o agente certo](choose-the-right-agent.md).
* **Revisão.** Verifique os tipos de ligação propostos e as origens das ligações como descrito em [Rever os tipos de ligação](review-connection-types.md) e [Escolher de onde vem uma ligação](set-connection-source.md).

## Não confundir com o grafo da Wiki

A **Wiki** de uma base de conhecimento tem a sua própria imagem, que mostra que páginas da Wiki se referem umas às outras. Isso é um mapa de ligações entre páginas. O grafo de conhecimento desta página mostra elementos e ligações que o assistente **encontrou nos seus documentos**. Os dois não dependem um do outro.

## Limites

* O grafo é tão bom quanto a extração. O assistente pode não detetar uma ligação ou designar um elemento de forma diferente em dois documentos. Verifique sempre a passagem de origem antes de confiar numa ligação.
* Sem grafo, o **Knowledge Graph Expert** recorre a uma pesquisa de texto e di-lo.
* O grafo não dá aconselhamento jurídico e não toma decisões de aprovação, pagamento ou conformidade.

## Perguntas típicas

| Pergunta | Resposta |
| --- | --- |
| Não vejo **Knowledge Graph** nas definições. | A função **Knowledge graph** está desativada para a sua organização ou não há armazenamento de grafos disponível. Fale com o seu administrador. |
| Ativei-o, mas o separador Graph está vazio. | A definição aplica-se aos documentos lidos a partir de agora. Carregue documentos novos ou aceite a reconstrução dos existentes. Aguarde até o estado dos documentos ser **Completed**. |
| Porque é que a importação está agora mais lenta? | O assistente faz uma chamada adicional ao modelo por cada passagem de texto. Desative a extração nas bases de conhecimento em que não precisa de ligações. |
| Posso alterar **Busca RAG** ou **Base de conhecimento Wiki** mais tarde? | Não, depois de a base de conhecimento conter documentos. Crie uma nova base de conhecimento ou esvazie primeiro a existente. |
| O grafo substitui o dashboard? | Não. Totais e filtros sobre muitos documentos provêm do dashboard do DocBits. |

Veja também [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [Modelos, limites e glossário](models-limits-glossary.md).

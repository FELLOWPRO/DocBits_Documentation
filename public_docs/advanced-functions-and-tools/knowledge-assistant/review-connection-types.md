# Rever os tipos de ligação

Quando o Knowledge Assistant lê os seus documentos, pode construir um **grafo de conhecimento**: os elementos que encontra (empresas, faturas, encomendas, contratos) e as **ligações** entre eles, por exemplo «o fornecedor emite a fatura». O género de uma ligação, aqui «emite», chama-se **tipo de ligação**.

Com **Find new connection types automatically** ativado, o assistente propõe também tipos de ligação que ninguém tinha indicado previamente. Uma proposta não altera nada até decidir: as suas ligações permanecem **ocultas** e não são usadas na pesquisa nem no chat. Aprova, altera ou rejeita cada tipo e pode anular as suas decisões.

{% hint style="info" %}
Todos os exemplos desta página usam **dados de demonstração inventados**: empresas, números de documentos e encomendas fictícios. Não são dados de clientes.
{% endhint %}

## Ativar

1. Abra a base de conhecimento e escolha as suas **definições** (o símbolo de engrenagem junto aos separadores **Documents** e **Graph**).
2. Abra **Knowledge Graph** e ative **Find new connection types automatically**.

A definição aplica-se aos documentos lidos **a partir de agora**. Quando está desativada, as ligações são aceites sem revisão, como até aqui. As ligações que já existem não são alteradas pela ativação.

## Abrir a revisão

Precisa do direito de **editar** a base de conhecimento. Abra o separador **Graph**. Junto à linha «Showing all … entities», um botão mostra **N suggestions to review**. Se não houver nada pendente, mostra **Manage connection types**, de modo que ainda pode consultar os tipos aprovados e rejeitados.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Separador Graph de uma base de conhecimento com o painel Review connection types à direita: separadores To review, Approved e Rejected, e uma lista de tipos de ligação propostos com o número de ligações e um exemplo de cada"><figcaption><p>O painel Review connection types junto ao grafo. Cada tipo mostra quantas ligações tem e um exemplo. A captura de ecrã mostra a interface em inglês.</p></figcaption></figure>

## Três listas

| Lista | O que contém | O que significa para a pesquisa e o chat |
| --- | --- | --- |
| **To review** | Tipos que o assistente encontrou e sobre os quais ninguém decidiu ainda | As suas ligações permanecem ocultas até decidir |
| **Approved** | Tipos que aprovou e os tipos já indicados nas definições da base de conhecimento | Visíveis em todo o lado |
| **Rejected** | Tipos que rejeitou | Ocultos. Não são propostos novamente até os restaurar |

Cada separador mostra o seu número. Com muitos tipos aparece uma caixa de pesquisa. Cada lista mostra no máximo os 100 tipos mais frequentes.

## Decidir sobre um tipo proposto

Clique num tipo em **To review**. Vê ligações de exemplo, cada uma com a passagem do documento em que foi encontrada e o nome do documento. Escolha um dos três botões:

* **Approve.** O tipo passa para os aprovados. As suas ligações tornam-se visíveis na pesquisa e no chat.
* **Change …** Abre um pequeno formulário com duas possibilidades:
  * **Give it another name.** Aprova o tipo com um nome à sua escolha. As descobertas futuras com o nome antigo ficam automaticamente com o novo.
  * **It is the same as …** Indica que o tipo significa o mesmo que um tipo aprovado que já existe (o assistente preseleciona um semelhante quando o encontra). As ligações passam para esse tipo e as descobertas futuras também ficam lá.
* **Reject.** As ligações permanecem ocultas e o tipo não volta a ser proposto.

Depois de uma decisão, a revisão avança para o tipo seguinte, de modo que pode percorrer a lista com um clique por tipo.

Se houver muitos tipos pendentes, **Approve all found more than once** aprova de uma só vez todos os tipos que têm pelo menos duas ligações. O botão mostra quantos tipos abrange antes de clicar.

## Anular

Depois de uma decisão, uma linha verde indica o que aconteceu e oferece **Undo**. Também pode mudar de ideias mais tarde a partir de outra lista:

* Em **Approved**, escolha **Change …** para mudar o nome de um tipo ou fundi-lo com outro tipo aprovado, ou escolha **Take approval back**. O tipo volta para **To review** e as suas ligações voltam a ficar ocultas.
* Em **Rejected**, escolha **Restore**. O tipo volta para **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Painel Review connection types com a mensagem de que um tipo foi aprovado e já é visível na pesquisa e no chat, com a ligação Undo"><figcaption><p>Depois de uma decisão, o painel indica o que mudou e oferece Undo. A captura de ecrã mostra a interface em inglês.</p></figcaption></figure>

{% hint style="warning" %}
**Uma fusão não se anula com um só clique.** Depois de **It is the same as …**, as ligações são movidas para o outro tipo. Em caso de dúvida, use **Give it another name** ou **Reject**; ambos podem ser revertidos.
{% endhint %}

## Eliminar definitivamente

Um tipo rejeitado mantém as suas ligações ocultas para que o possa restaurar. **Delete for good** na lista **Rejected** elimina essas ligações de forma definitiva, depois de uma confirmação que indica quantas ligações são eliminadas. O tipo continua rejeitado até o restaurar. Este é o único passo que não pode ser anulado.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="O separador Rejected com um tipo rejeitado, a sua ligação de exemplo e os botões Restore e Delete for good"><figcaption><p>Um tipo rejeitado com Restore e Delete for good. A captura de ecrã mostra a interface em inglês.</p></figcaption></figure>

## O que significa «oculta»

As ligações ocultas não são usadas quando o assistente pesquisa no grafo de conhecimento e não fazem parte das respostas às suas perguntas. Na imagem do grafo, as ligações do tipo que está a ver são desenhadas como **linhas tracejadas**, para ver por onde passam. As ligações ocultas são mantidas; ficam apenas de fora até as aprovar.

## Perguntas frequentes

| Pergunta | Resposta |
| --- | --- |
| Ativei a opção, mas não vejo sugestões. | A definição aplica-se aos documentos lidos a partir de agora. Carregue novos documentos ou processe novamente os existentes. As sugestões aparecem quando o assistente encontra um tipo de ligação que ainda não está na sua lista. |
| Dois tipos significam o mesmo («emite» e «emitiu»). | Abra um deles, escolha **Change …** e depois **It is the same as …**. |
| Aprovei um tipo por engano. | Escolha **Undo** na linha verde ou **Take approval back** na lista **Approved**. |
| Alguém sem direito de edição pode ver a revisão? | Não. A revisão destina-se às pessoas que podem editar a base de conhecimento. |
| O que acontece a um tipo rejeitado quando chegam novos documentos? | As novas ligações desse tipo não são guardadas e o tipo não volta a ser proposto até o restaurar. |

Veja também [Escolher de onde vem uma ligação](set-connection-source.md) para permitir um tipo de ligação apenas a partir de determinadas fontes, e [Modelos, limites e glossário](models-limits-glossary.md).

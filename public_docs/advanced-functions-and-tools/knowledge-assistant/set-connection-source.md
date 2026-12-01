# Escolher de onde vem uma ligação

Um grafo de conhecimento pode obter as suas ligações de diferentes tipos de fontes. Por vezes, um tipo deve ser a única verdade. Exemplo: as **encomendas** devem vir apenas da tabela de encomendas que o seu departamento de compras exporta, não de uma frase num e-mail nem de uma fatura que menciona um número de encomenda. Pode indicá-lo ao assistente por tipo de ligação ou por tipo de elemento.

{% hint style="info" %}
Todos os exemplos desta página usam **dados de demonstração inventados**. Não são dados de clientes nem uma promessa de resultados com os seus documentos.
{% endhint %}

## As quatro fontes

| Fonte | O que é |
| --- | --- |
| **Documents** | Ficheiros que carregou: PDF, Word, texto, Markdown, fotos lidas como texto |
| **DocBits documents** | Documentos que foram copiados para a base de conhecimento a partir do DocBits (importação ou importação automática) |
| **Tables** | Ficheiros Excel e CSV (xlsx, xls, csv) |
| **Wiki** | Páginas de uma base de conhecimento wiki |

## Definir uma regra para um tipo de ligação

1. Abra o separador **Graph** e depois a revisão (**N suggestions to review** ou **Manage connection types**).
2. Clique num tipo de ligação em **To review** ou **Approved**.
3. Em **Where may this connection come from?**, clique nas fontes de onde este tipo pode ser obtido. Uma fonte escolhida fica realçada.
4. Clique em **Save source**.

Se as quatro fontes estiverem escolhidas, o tipo **não tem restrição**. Para guardar é necessária pelo menos uma fonte. Uma linha por baixo do nome do tipo, por exemplo **Only Tables**, mostra que existe uma regra definida. Depois de guardar, uma linha verde indica o tipo e oferece **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Um tipo de ligação com a indicação Only Tables e ligações de exemplo, cada uma com um distintivo Document ou Table e o nome do ficheiro"><figcaption><p>Cada ligação de exemplo mostra onde foi encontrada: um distintivo Document ou Table e o nome do ficheiro. O tipo tem a indicação Only Tables. A captura de ecrã mostra a interface em inglês.</p></figcaption></figure>

## A regra aplica-se às novas ligações

{% hint style="warning" %}
Uma regra aplica-se às ligações encontradas **depois** de a guardar. As ligações que já existem ficam como estão. Na captura de ecrã, o primeiro exemplo, encontrado num documento, é anterior à regra. Para aplicar uma regra aos documentos existentes, processe-os novamente.
{% endhint %}

As ligações encontradas numa fonte que a regra não permite **não são guardadas**. Os elementos que só eram usados por uma ligação desse tipo também ficam de fora. Uma regra é mantida quando altera as definições da base de conhecimento e acompanha o tipo se lhe mudar o nome.

## Uma regra para um tipo de elemento

Por vezes é mais fácil dizê-lo para todo um **tipo de elemento**, por exemplo «Encomenda», do que para cada tipo de ligação.

1. Na revisão, abra a secção **Source by kind of entry** (botão **Show**).
2. Escreva o tipo, por exemplo **Encomenda**.
3. Escolha as fontes e clique em **Save rule**.

A partir daí, pede-se ao assistente que indique o tipo de cada elemento que encontra. Os elementos desse tipo que vêm de uma fonte que a regra não permite, e as ligações que lhes dizem respeito, são descartados. Para alterar uma regra, clique no seu nome na lista, altere as fontes e guarde novamente. **Remove** elimina a regra. Podem ser guardadas até 30 regras por tipo de elemento.

{% hint style="warning" %}
O tipo é indicado pelo modelo de linguagem. Pode omitir um tipo ou indicá-lo de outra forma, pelo que a regra não apanha todos os elementos. Verifique o resultado depois de lidos novos documentos. Uma regra sobre um tipo de ligação é mais fiável do que uma regra sobre um tipo de elemento.
{% endhint %}

## Exemplo prático: encomendas apenas da tabela

As compras exportam **Orders.csv** com as colunas número da encomenda, fornecedor, artigo e quantidade. As faturas e os e-mails mencionam encomendas em frases como «A encomenda PO-7781 é feita à Mueller GmbH».

1. Abra a revisão e o tipo de ligação **placed with**. Num documento em alemão, o assistente pode chamar-lhe «bestellt bei».
2. Escolha apenas **Tables** e clique em **Save source**.
3. Leia os documentos (novos, ou processe novamente os existentes).

No nosso teste com dados inventados, as três ligações deste tipo encontradas depois vinham todas da tabela **Orders.csv**. A mesma frase nas faturas e nos e-mails não produziu nenhuma ligação deste tipo. Cada ligação de exemplo mostra o distintivo **Table** e o nome do ficheiro, para o poder verificar.

## Perguntas frequentes

| Pergunta | Resposta |
| --- | --- |
| Guardei uma regra, mas as ligações antigas continuam lá. | Uma regra aplica-se às novas ligações. Processe novamente os documentos para a aplicar. |
| Quero remover uma restrição. | Escolha todas as fontes e guarde. |
| Onde vejo de onde vem uma ligação? | Na revisão. Cada ligação de exemplo mostra a sua fonte como um distintivo, com o nome do ficheiro. |
| Depois de uma regra, faltam elementos na imagem do grafo? | Os elementos que só foram encontrados através de ligações que a regra descartou não são guardados. Todos os outros mantêm-se. |

Veja também [Rever os tipos de ligação](review-connection-types.md).

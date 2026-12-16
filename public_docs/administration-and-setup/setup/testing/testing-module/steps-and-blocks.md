# Etapas e blocos prontos

Esta página explica como criar um template no editor ([Templates](templates.md)): os grupos de etapas, as
configurações **Advanced** de uma etapa, os blocos prontos e como um teste passa valores de uma etapa para a próxima.

## Adicionar uma etapa

No editor de template, selecione **+ Add step**. O menu **What should happen next?** lista as etapas. As cinco
etapas básicas são **Open page**, **Click**, **Enter something**, **Wait until something is visible** e **Check**.
Quatro **grupos** reúnem as etapas mais especializadas. Selecione um grupo para ver suas etapas:

| Grupo | Etapas |
|---|---|
| **Table** | **Check table row**, **Click table row**, **Check count**. Para listas como a lista de documentos no Dashboard. |
| **Page** | **Check page address**, **Reload page** (veja [Reload and Resume](reload-and-resume.md)), **Hover over element**. |
| **Document** | **Wait for document status**: aguarda até que um documento alcance um status, por exemplo *Ready for validation*. |
| **Values** | **Remember value**: guarda um texto da página para etapas posteriores. |

Os **Ready-made blocks** adicionam várias etapas de uma vez (veja abaixo). **More …** oferece outras etapas: selecionar uma opção, enviar um arquivo, pressionar uma tecla,
alternar um toggle e tirar um screenshot (etapas de screenshot são ignoradas pelo runner no navegador).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups.png" alt="Add step menu with the groups Table, Page, Document and Values; the group Page is open"><figcaption><p>Menu de adicionar etapa com os grupos Table, Page, Document e Values; o grupo Page está aberto</p></figcaption></figure>

Para apontar uma etapa para um elemento da página, selecione-o na lista ou use **Pick in app**
([Pick an Element in the App](pick-in-app.md)).

## Configurações avançadas de uma etapa

Toda etapa tem uma linha **Advanced**. Selecione-a para abrir as configurações dessa etapa. A linha recolhida mostra o que você
alterou, por exemplo *Advanced · 120 s* ou *Advanced · Cleanup*.

| Configuração | Significado |
|---|---|
| **Time limit (seconds)** | Quanto tempo a etapa pode levar, até 120 segundos. Deixe em branco para o padrão de 30 segundos. Etapas que aguardam um documento têm seu próprio limite, mais longo. |
| **Retries** | Quantas vezes o DocBits repete a etapa se ela falhar (0 a 3). |
| **Optional step (failure does not fail the test)** | Se a etapa falhar, o log a mostra como ignorada, com o respectivo erro, e o teste continua. |
| **Continue on failure** | Somente em etapas **Check**: o teste continua após uma verificação falha e falha no final. Diferente de uma etapa opcional, a falha permanece visível como um desvio da execução. |
| **Section** | **Prepare**, **Check** ou **Cleanup**. **Check** é o padrão. |

As etapas **Prepare** preparam o teste. As etapas **Check** são o próprio teste. As etapas **Cleanup** removem o que o teste deixou
para trás, por exemplo um documento que ele enviou. **As etapas de limpeza são executadas mesmo quando o teste falhou** ou atingiu o tempo limite, e
uma etapa de limpeza que falha nunca altera o resultado do teste. Elas devem ser as últimas etapas do template; o editor informa um erro se uma
etapa normal vier depois de uma etapa de limpeza. Elas não são executadas se você interromper o teste ou fechar a aba.
Um template com etapas de limpeza é salvo como schema 1.3 (veja [For Developers](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step.png" alt="Advanced settings of a step: time limit, retries, optional step and section, with Cleanup selected"><figcaption><p>Configurações avançadas de uma etapa: limite de tempo, tentativas, etapa opcional e seção, com Cleanup selecionado</p></figcaption></figure>

**Continue on failure** é oferecido somente em etapas **Check**, por exemplo **Check field**. Com ele, uma verificação
falha não interrompe nem o teste nem o próximo arquivo de um template de regressão: o log registra o valor que falhou e
o teste termina como falho. Deixe-o desativado quando uma verificação falha deve interromper o teste naquela etapa.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Advanced settings of a Wait for document status step: time limit 600 seconds, Optional step and Continue on failure, Section Check"><figcaption><p>Configurações avançadas de uma etapa <strong>Wait for document status</strong> com <strong>Continue on failure</strong>.</p></figcaption></figure>

## Blocos prontos

Selecione **+ Add step** e depois **Ready-made blocks**. Um bloco adiciona as etapas de uma sequência comum junto com os
parâmetros de que precisa. Você pode alterar cada etapa depois.

| Bloco | O que adiciona |
|---|---|
| **Upload a document** | Abre o Dashboard, abre o diálogo de upload, seleciona o arquivo de teste e confirma. |
| **Check a document field** | Abre um documento e compara um campo com um valor esperado. |
| **Check export status** | Abre um documento e compara seu status. |
| **Upload document and wait until processed** | Envia o arquivo de teste, memoriza o novo documento e aguarda seu status. |
| **Find row in table** | Verifica se existe uma linha da lista do Dashboard com um determinado número de fatura e a abre. |
| **Remember value** | Memoriza um texto da página para etapas posteriores. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks.png" alt="Ready-made blocks in the Add step menu"><figcaption><p>Blocos prontos no menu de adicionar etapa</p></figcaption></figure>

### Enviar documento e aguardar até que seja processado

Use este bloco quando uma etapa posterior precisar do documento que o teste acabou de enviar. Ele reconhece o novo documento
por conta própria, não pela primeira linha da lista, então um documento mais antigo nunca é escolhido por engano. Em seguida, lê
`document_id` de **Field value → Validation header**, memoriza-o para a verificação de status e aguarda até que o
documento alcance o status esperado (padrão *Ready for validation*, até 10 minutos; ele para imediatamente se o
documento receber o status *Error*).
Ele adiciona os valores de entrada **fixture** (o arquivo de teste) e **expected_status**, e eleva o tempo de todo o teste para pelo menos 15 minutos.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="Steps of the block Upload document and wait until processed, with document_id read from the validation header"><figcaption><p>Etapas do bloco Upload document and wait until processed, com document_id lido do cabeçalho de validação</p></figcaption></figure>

{% hint style="info" %}
**Para onde vão os uploads:** se a sua organização tem sub-organizações e o Dashboard mostra todas elas, o
diálogo de upload normalmente pergunta a qual sub-organização o documento pertence. Um teste não consegue responder a essa pergunta. Enquanto um
teste é executado na aba, o upload vai para a **primeira sub-organização que o diálogo oferece**, sem perguntar.
Fora de um teste nada muda. Para enviar para uma sub-organização específica, inicie o teste a partir da visão dessa
sub-organização.
{% endhint %}

### Localizar linha em uma tabela

O bloco verifica se a lista do Dashboard tem uma linha com o número de fatura informado (o valor de entrada **row_value**)
e a abre. Para pesquisar por outra coluna, altere a coluna e o valor na etapa. Ambas as etapas pertencem ao
grupo **Table**; **Check count** conta linhas ou qualquer outro elemento.

## Memorizar um valor e usá-lo depois

Um teste frequentemente precisa de um valor que existe apenas durante sua execução, por exemplo o ID de um documento que ele acabou de enviar.

1. Adicione **Remember value** (grupo **Values**). Escolha de onde vem o valor: um texto da página, o endereço
   da página (uma parte do caminho ou um parâmetro de consulta) ou uma célula de uma linha de tabela. Informe um nome em **Remember as**,
   por exemplo `document_id`. Ative **Treat as secret (never shown)** para valores que não devem aparecer em lugar nenhum.
2. Em uma etapa posterior, escolha o valor memorizado em vez de digitar um. A etapa mostra um chip como
   *document_id · remembered*. No JSON do template ele é escrito como `{{vars.document_id}}`.

Dois tipos de valores podem ser usados em uma etapa:

| Tipo | Escrito como | Vem de | Exemplo |
|---|---|---|---|
| **Input** | `{{params.name}}` | A [entrada](inputs.md) salva: é a mesma para cada execução dessa entrada. Crie-a com o botão de parâmetro ao lado de um valor. | *fixture · changes per run* |
| **Remembered value** | `{{vars.name}}` | Uma etapa **Remember value** anterior da mesma execução. | *document_id · remembered* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait.png" alt="Remember value stores the document ID; the next step waits for that document"><figcaption><p>Remember value armazena o ID do documento; a próxima etapa aguarda esse documento</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value.png" alt="A step that uses the input value fixture"><figcaption><p>Uma etapa que usa o valor de entrada fixture</p></figcaption></figure>

Um valor memorizado existe apenas para a execução atual e nunca é salvo no template ou no log. Valores memorizados
sobrevivem a um [recarregamento de página](reload-and-resume.md) dentro do teste, a menos que estejam marcados como secretos.

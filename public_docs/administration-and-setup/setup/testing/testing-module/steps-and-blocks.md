# Etapas e blocos prontos

Esta página explica como criar um template no editor ([Templates](templates.md)): os grupos de etapas, as
configurações avançadas de uma etapa, os blocos prontos e como um teste passa valores de uma etapa para a próxima.

## Adicionar uma etapa

No editor de template, selecione **+ Adicionar etapa**. O menu **O que deve acontecer a seguir?** lista as etapas. As cinco
etapas básicas são **Abrir página**, **Clique**, **Digite algo**, **Aguarde até que algo fique visível** e **Verificar**.
Quatro **grupos** reúnem as etapas mais especializadas. Selecione um grupo para ver suas etapas:

| Grupo | Etapas |
|---|---|
| **Tabela** | **Verificar linha da tabela**, **Clicar na linha da tabela**, **Verificar quantidade**. Para listas como a lista de documentos no Dashboard. |
| **Página** | **Verificar endereço da página**, **Recarregar página** (veja [Reload and Resume](reload-and-resume.md)), **Passar o mouse sobre o elemento**. |
| **Documento** | **Aguardar status do documento**: aguarda até que um documento alcance um status, por exemplo *Pronto para validação*. |
| **Valores** | **Memorizar valor**: guarda um texto da página para etapas posteriores. |

Os **Blocos prontos** adicionam várias etapas de uma vez (veja abaixo). **Mais …** oferece outras etapas: selecionar uma opção, enviar um arquivo, pressionar uma tecla,
alternar um toggle e tirar um screenshot (etapas de screenshot são ignoradas pelo runner no navegador).

<figure><img src="../../../../.gitbook/assets/testing-22-step-groups-pt.png" alt="Menu Adicionar etapa com o grupo Página aberto"><figcaption><p>No grupo Página, você pode verificar o endereço da página, recarregá-la ou passar o mouse sobre um elemento.</p></figcaption></figure>

Para apontar uma etapa para um elemento da página, selecione-o na lista ou use **Pick in app**
([Pick an Element in the App](pick-in-app.md)).

## Configurações avançadas de uma etapa

Toda etapa tem uma linha **Avançado**. Selecione-a para abrir as configurações dessa etapa. A linha recolhida mostra o que você
alterou, por exemplo *Avançado · 120 s* ou *Avançado · Limpeza*.

| Configuração | Significado |
|---|---|
| **Limite de tempo (segundos)** | Quanto tempo a etapa pode levar, até 120 segundos. Deixe em branco para o padrão de 30 segundos. Etapas que aguardam um documento têm seu próprio limite, mais longo. |
| **Novas tentativas** | Quantas vezes o DocBits repete a etapa se ela falhar (0 a 3). |
| **Etapa opcional (uma falha não reprova o teste)** | Se a etapa falhar, o log a mostra como ignorada, com o respectivo erro, e o teste continua. |
| **Continue on failure** | Somente em etapas **Verificação**: o teste continua após uma verificação falha e falha no final. Diferente de uma etapa opcional, a falha permanece visível como um desvio da execução. |
| **Seção** | **Preparação**, **Verificação** ou **Limpeza**. **Verificação** é o padrão. |

As etapas **Preparação** preparam o teste. As etapas **Verificação** são o próprio teste. As etapas **Limpeza** removem o que o teste deixou
para trás, por exemplo um documento que ele enviou. **As etapas de limpeza são executadas mesmo quando o teste falhou** ou atingiu o tempo limite, e
uma etapa de limpeza que falha nunca altera o resultado do teste. Elas devem ser as últimas etapas do template; o editor informa um erro se uma
etapa normal vier depois de uma etapa de limpeza. Elas não são executadas se você interromper o teste ou fechar a aba.
Um template com etapas de limpeza é salvo como schema 1.3 (veja [For Developers](for-developers.md)).

<figure><img src="../../../../.gitbook/assets/testing-27-advanced-step-pt.png" alt="Configurações avançadas de uma etapa na seção Limpeza"><figcaption><p>O DocBits executa as etapas de limpeza mesmo quando o teste falha.</p></figcaption></figure>

**Continue on failure** é oferecido somente em etapas **Verificação**, por exemplo **Check field**. Com ele, uma verificação
falha não interrompe nem o teste nem o próximo arquivo de um template de regressão: o log registra o valor que falhou e
o teste termina como falho. Deixe-o desativado quando uma verificação falha deve interromper o teste naquela etapa.

<figure><img src="../../../../.gitbook/assets/testing-37-advanced-continue.png" alt="Configurações de espera pelo status do documento com limite de 600 segundos"><figcaption><p>A tela em inglês mostra a opção <strong>Continue on failure</strong> para continuar o teste após uma falha.</p></figcaption></figure>

## Blocos prontos

Selecione **+ Adicionar etapa** e depois **Blocos prontos**. Um bloco adiciona as etapas de uma sequência comum junto com os
parâmetros de que precisa. Você pode alterar cada etapa depois.

| Bloco | O que adiciona |
|---|---|
| **Carregar um documento** | Abre o Dashboard, abre o diálogo de upload, seleciona o arquivo de teste e confirma. |
| **Verifique um campo do documento** | Abre um documento e compara um campo com um valor esperado. |
| **Verificar status da exportação** | Abre um documento e compara seu status. |
| **Enviar documento e aguardar o processamento** | Envia o arquivo de teste, memoriza o novo documento e aguarda seu status. |
| **Encontrar linha na tabela** | Verifica se existe uma linha da lista do Dashboard com um determinado número de fatura e a abre. |
| **Memorizar valor** | Memoriza um texto da página para etapas posteriores. |

<figure><img src="../../../../.gitbook/assets/testing-23-ready-made-blocks-pt.png" alt="Lista de blocos prontos no menu Adicionar etapa"><figcaption><p>Um bloco adiciona várias etapas de uma vez. Por exemplo, é possível enviar um documento e aguardar o processamento.</p></figcaption></figure>

### Enviar documento e aguardar o processamento <a id="upload-document-and-wait-until-processed"></a>

Use este bloco quando uma etapa posterior precisar do documento que o teste acabou de enviar. Ele reconhece o novo documento
por conta própria, não pela primeira linha da lista, então um documento mais antigo nunca é escolhido por engano. Em seguida, lê
`document_id` de **Field value → Validation header**, memoriza-o para a verificação de status e aguarda até que o
documento alcance o status esperado (padrão *Pronto para validação*, até 10 minutos; ele para imediatamente se o
documento receber o status *Erro*).
Ele adiciona os valores de entrada **fixture** (o arquivo de teste) e **expected_status**, e eleva o tempo de todo o teste para pelo menos 15 minutos.

<figure><img src="../../../../.gitbook/assets/testing-upload-and-wait-validation-header-20261106.png" alt="O bloco de envio lê document_id no cabeçalho da tela de validação"><figcaption><p>A tela em inglês mostra as etapas de envio do documento e de espera pelo processamento.</p></figcaption></figure>

{% hint style="info" %}
**Para onde vão os uploads:** se a sua organização tem sub-organizações e o Dashboard mostra todas elas, o
diálogo de upload normalmente pergunta a qual sub-organização o documento pertence. Um teste não consegue responder a essa pergunta. Enquanto um
teste é executado na aba, o upload vai para a **primeira sub-organização que o diálogo oferece**, sem perguntar.
Fora de um teste nada muda. Para enviar para uma sub-organização específica, inicie o teste a partir da visão dessa
sub-organização.
{% endhint %}

### Encontrar linha na tabela <a id="find-row-in-table"></a>

O bloco verifica se a lista do Dashboard tem uma linha com o número de fatura informado (o valor de entrada **row_value**)
e a abre. Para pesquisar por outra coluna, altere a coluna e o valor na etapa. Ambas as etapas pertencem ao
grupo **Tabela**; **Verificar quantidade** conta linhas ou qualquer outro elemento.

## Memorizar um valor e usá-lo depois

Um teste frequentemente precisa de um valor que existe apenas durante sua execução, por exemplo o ID de um documento que ele acabou de enviar.

1. Adicione **Memorizar valor** (grupo **Valores**). Escolha de onde vem o valor: um texto da página, o endereço
   da página (uma parte do caminho ou um parâmetro de consulta) ou uma célula de uma linha de tabela. Informe um nome em **Memorizar como**,
   por exemplo `document_id`. Ative **Tratar como segredo (nunca exibido)** para valores que não devem aparecer em lugar nenhum.
2. Em uma etapa posterior, escolha o valor memorizado em vez de digitar um. A etapa mostra um chip como
   *document_id · memorizado*. No JSON do template ele é escrito como `{{vars.document_id}}`.

Dois tipos de valores podem ser usados em uma etapa:

| Tipo | Escrito como | Vem de | Exemplo |
|---|---|---|---|
| **Entrada** | `{{params.name}}` | A [entrada](inputs.md) salva: é a mesma para cada execução dessa entrada. Crie-a com o botão de parâmetro ao lado de um valor. | *fixture · muda a cada execução* |
| **Valor memorizado** | `{{vars.name}}` | Uma etapa **Memorizar valor** anterior da mesma execução. | *document_id · memorizado* |

<figure><img src="../../../../.gitbook/assets/testing-25-remember-and-wait-pt.png" alt="Duas etapas para memorizar o identificador do documento e verificar o status"><figcaption><p>A primeira etapa guarda o identificador em document_id. A seguinte aguarda até que o mesmo documento esteja pronto para validação.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/testing-26-input-value-pt.png" alt="Envio de um arquivo de teste com o parâmetro fixture"><figcaption><p>Com o parâmetro fixture, você pode mudar o arquivo a cada execução sem editar a etapa.</p></figcaption></figure>

Um valor memorizado existe apenas para a execução atual e nunca é salvo no template ou no log. Valores memorizados
sobrevivem a um [recarregamento de página](reload-and-resume.md) dentro do teste, a menos que estejam marcados como secretos.

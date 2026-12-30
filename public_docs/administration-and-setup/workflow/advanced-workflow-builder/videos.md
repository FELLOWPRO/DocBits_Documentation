---
description: "Cinco capítulos narrados em português sobre Advanced Workflows e Workflow Logs, com ficheiros de legendas e transcrições."
---

# Vídeos do Advanced Workflow

Aprenda a criar, testar e diagnosticar um Advanced Workflow. Todos os capítulos têm narração em português; as durações estão indicadas abaixo.

O primeiro capítulo apresenta o João e mostra depois as suas ações no verdadeiro designer do DocBits. Os dois capítulos seguintes também utilizam rascunhos de demonstração genuínos do DocBits. A pré-visualização da pesquisa de execuções mostra o processamento real de documentos e os controlos dos registos com resultados vazios. O capítulo de diagnóstico continua a utilizar diagramas didáticos identificados. Para descrições completas dos controlos, consulte o [guia Advanced Workflows](README.md), [Barra de ferramentas e canvas](toolbar-and-canvas.md), [Nós](nodes.md), [Variáveis](variables.md) e [Validação e testes](validation-and-testing.md).

Os ficheiros de legendas estão disponíveis em formato WebVTT abaixo de cada vídeo. Abra a transcrição expansível para ler a explicação sem reproduzir o vídeo.

| Capítulo | Duração |
| --- | --- |
| [1. Construtor e canvas](#builder-and-canvas) | 3:14 |
| [2. Nós e percursos](#nodes-and-routes) | 2:00 |
| [3. Variáveis, testes e ativação](#variables-tests-and-activation) | 1:56 |
| [4. Encontrar a execução relevante](#find-the-relevant-execution) | 1:52 |
| [5. Seguir nós e diagnosticar](#trace-nodes-and-diagnose) | 1:55 |

## Construtor e canvas {#builder-and-canvas}

Conheça o João e acompanhe a sua explicação diretamente na interface real do DocBits em português. Siga o Workflow Dashboard, o Workflow List e o License antes de ele abrir uma pré-visualização não guardada no designer. Veja-o dar um nome a um rascunho, configurar uma verificação do montante de uma fatura e duas ações, organizar os cartões, ligar ambos os percursos e inspecionar as opções de teste com documento e Custom Data. A conta de demonstração bloqueia a validação porque não tem uma subscrição Advanced Workflow; o workflow permanece não guardado e inativo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.vtt) · [Transcrição (texto)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.txt) · 3:14

| Neste vídeo | Início |
| --- | --- |
| Conheça o administrador | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=0) |
| Verificar o acesso | [0:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=4) |
| Dar um nome ao workflow | [0:27](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=27) |
| Configurar a condição de montante | [0:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=41) |
| Adicionar a ação Approval | [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=65) |
| Adicionar a ação Standard | [1:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=84) |
| Organizar os cartões | [1:44](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=104) |
| Ligar os percursos | [1:58](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=118) |
| Preparar os testes | [2:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=143) |
| Validar, guardar e ativar | [2:47](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4#t=167) |

<details>
<summary>Transcrição</summary>

**Conheça o administrador**

Cuido do DocBits aqui. Deixe-me mostrar-lhe como crio uma verificação de faturas e ligo os seus dois percursos.

**Verificar o acesso**

Começo no Workflow Dashboard e abro o Workflow List. Depois verifico o License. Workflow e Advanced Workflow precisam ambos de acesso ativo. Com esses acessos ativos, New Workflow oferece Advanced Workflow. Esta conta de documentação não tem uma subscrição de workflow ativa, por isso este vídeo continua com uma pré-visualização não guardada no designer.

**Dar um nome ao workflow**

Estou a trabalhar no verdadeiro designer do DocBits. Primeiro, dou um nome claro a este rascunho. Vamos verificar o montante de uma fatura e depois usar duas ações simples para mostrar os percursos possíveis. Esta demonstração permanece não guardada.

**Configurar a condição de montante**

Abro Add e escolho And. Em Document Field, seleciono a condição Docfield. Defino o campo como total amount. Depois escolho Greater Than. E introduzo mil. Utilize a chave do seu próprio campo de documento. Exatamente mil não passa esta comparação.

**Adicionar a ação Approval**

Agora adiciono um cartão Then a partir de Document Field. A ação define um campo do documento. Uso a chave de demonstração approval route e introduzo Approval. Isto identifica o percurso. Um processo de aprovação real precisa das suas próprias ações de negócio.

**Adicionar a ação Standard**

Adiciono um segundo cartão Then com a mesma ação. A ação define um campo do documento. Uso a chave de demonstração approval route. Desta vez, o campo de demonstração recebe o valor Standard. Ambos os cartões estão configurados. Ainda precisam de ligações para definir qual a ação executada.

**Organizar os cartões**

Arrasto os cartões para uma disposição legível. As duas ações ficam à direita. A condição fica ao centro e Start à esquerda. Mover os cartões altera a posição. Não cria uma ligação.

**Ligar os percursos**

Arrasto da saída de Start para a entrada da condição. O percurso de sucesso segue uma ligação azul até Approval. O percurso laranja de condição não satisfeita segue para Standard. A saída vermelha de erro é uma saída separada para falhas de avaliação. Aqui permanece sem ligação. Num workflow de produção, decida como tratar essas falhas.

**Preparar os testes**

O botão de teste da barra de ferramentas abre Select Test Document. Posso selecionar um documento de demonstração ou preparar Custom Data completo. Teste montantes acima, abaixo e exatamente em mil. Verifique também um montante em falta. Esta conta não tem uma subscrição Advanced Workflow. Mostro a preparação do teste, não um resultado executado.

**Validar, guardar e ativar**

Localizo Validate para verificar ligações e configurações dos cartões. Esta conta bloqueia a validação porque a subscrição não está disponível. Numa conta com acesso, guardaria explicitamente no servidor. Depois verificaria a ativação em separado. O interruptor está desativado antes da primeira gravação. O indicador de rascunho automático refere-se a uma cópia local no navegador. Não significa que este workflow esteja guardado ou ativado.

</details>

## Nós e percursos {#nodes-and-routes}

Acompanhe um rascunho de demonstração ligado no verdadeiro designer do DocBits. Veja os percursos de sucesso, condição falsa e erro e depois ligue dois nós de origem a Wait ALL, Wait ANY e OR. As ações de exemplo escrevem valores de demonstração para identificar os percursos.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pt.vtt) · 2:00

<details>
<summary>Transcrição</summary>

Start é a entrada manual. When define um acionador de evento. Nenhum deles aceita ligações de entrada. And verifica uma condição. Then executa uma ação. Ambos os construtores partilham o catálogo de cartões. As notas explicam o desenho sem executar.

Arraste uma saída para a entrada seguinte. No designer, azul significa sucesso, laranja condição falsa e vermelho erro. And tem três resultados. Then tem sucesso e erro. As vistas de execução mostram o sucesso a verde.

Verifique se uma fatura ultrapassa um limiar. Ligue azul à aprovação, laranja ao processamento normal e vermelho ao tratamento de erros. Uma condição falsa pode continuar pelo percurso ligado. Não interrompe todos os ramos.

Wait ALL reúne ramos. Cada origem tem de ter seguido um percurso ligado à junção. Ligue ambas as verificações necessárias e a ação seguinte. Um percurso não selecionado não pode fornecer um resultado obrigatório.

Wait ANY e OR reúnem ramos quando pelo menos uma origem seguiu um percurso ligado. OR exige dois nós de origem diferentes. Estas junções não criam escolhas exclusivas nem cancelam outras ações. Teste o grafo completo.

Mantenha os nós de processamento acessíveis a partir de uma entrada. Evite ciclos e ligações de entrada para nós de entrada. Inclua uma ação Then. Valide os percursos alterados. Nós Delay importados precisam de uma duração positiva. O menu Add atual não oferece Delay.

</details>

## Variáveis, testes e ativação {#variables-tests-and-activation}

Acompanhe o workflow de faturas ligado no verdadeiro designer do DocBits. Abra Variables, compare os tipos e o formulário de referência de documento, localize Validate, prepare testes com documento ou Custom Data e identifique Save e a ativação. As cenas de teste mostram a configuração de exemplo dos dados; não mostram um resultado executado.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pt.vtt) · 1:56

<details>
<summary>Transcrição</summary>

Abra Variables com o ícone de chavetas. Escolha texto, número, sim ou não, ou documento. A pesquisa encontra nomes de variáveis. Uma variável Document guarda uma referência definida por uma ação de workflow dedicada. Este formulário não aceita valores de documento.

Escolha um nome único, um tipo e um valor inicial. Criar, editar e eliminar variáveis fica imediatamente guardado para a organização. Outros workflows podem partilhar estes valores. Guardar ou descartar o canvas não pode anular alterações às variáveis.

Selecione Validate. Reveja erros e avisos acima do canvas. Clique numa mensagem para focar o respetivo nó. Verifique ações, ligações de entrada, saídas, ciclos e junções. A validação estrutural não prova que os dados de execução estão corretos.

O botão de reprodução da barra de ferramentas abre Select Test Document. Escolha um documento, Custom Data ou Test Without Document para cartões independentes. Start inicia diretamente a reprodução. Os testes usam o canvas atual, incluindo alterações não guardadas, e simulam ações destrutivas.

Prepare testes separados acima, abaixo e exatamente em mil, além de dados em falta. Após a execução, verifique as mensagens dos nós e as durações: verde sucesso, laranja falso, vermelho erro, cinzento ignorado. Volte a testar as correções; use o Test Manager para cenários repetíveis.

A gravação automática conserva um rascunho local no navegador cerca de trinta segundos após as alterações. Guarde explicitamente no servidor. O interruptor de ativação não está disponível antes da primeira gravação. Verifique o estado ativado no Workflow List antes de esperar execução automática.

</details>

## Encontrar a execução relevante {#find-the-relevant-execution}

{% hint style="info" %}
Pré-visualização para teste: ações reais de documentos do DocBits, Document Flow, tempos dos passos, Workflow Logs vazios e filtros de estado e data. O documento de demonstração não tem uma execução Advanced Workflow guardada. As linhas de execução, a paginação e o diagnóstico dos nós não estão incluídos nesta pré-visualização.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pt.vtt) · 1:52

<details>
<summary>Transcrição</summary>

**Começar pelo documento**

No Dashboard do documento, abra o menu de ações e escolha Document flow. O histórico real de processamento mostra a importação e o OCR. Abra um passo para inspecionar o tempo de espera e o tempo de processamento. Estes passos de processamento são distintos dos nós de Advanced Workflow.

**Ler os contadores reais**

Aqui estão os Workflow Logs do mesmo documento. Azul é o total, vermelho os erros, amarelo as condições não cumpridas e verde os sucessos. Este documento de demonstração não tem execuções de workflow registadas. Por isso, os quatro contadores mostram zero.

**Verificar as colunas de execução**

A tabela tem colunas para o nome do workflow, a hora de criação, a duração e o resultado. Use o carimbo temporal para distinguir execuções repetidas. Esta pré-visualização não tem nenhuma linha de execução para abrir. Uma lista vazia não prova, por si só, um erro de execução.

**Abrir os filtros de estado**

O ícone de afinação abre o menu de filtros real. Escolha a ordenação por nome ou por hora de criação e selecione a ordem ascendente ou descendente. O estado oferece sucesso, condição não cumprida e erro. A interface mostrada aqui é o ecrã real do DocBits.

**Escolher datas e limpar filtros**

Escolha um período com os campos de início e fim ou com o calendário. As datas usam ano, mês e dia. Aplicar pede os resultados. Limpar filtros repõe as seleções. Limpe a pesquisa em separado. O calendário mostra os nomes dos meses em português nesta versão.

**Pré-visualização: falta uma execução guardada**

Esta pré-visualização permite verificar a navegação pelos documentos, os detalhes do processamento e os controlos dos registos. Uma execução Advanced Workflow guardada continua a ser necessária para demonstrar linhas reais, paginação, percursos e mensagens dos nós. Esses resultados não são simulados neste vídeo.

</details>

## Seguir nós e diagnosticar {#trace-nodes-and-diagnose}

Expanda uma execução avançada, selecione nós, distinga condições falsas, erros e nós ignorados, inspecione os resultados das junções e depois corrija, teste e verifique o workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pt.vtt) · 1:55

<details>
<summary>Transcrição</summary>

Expanda a linha do workflow. Uma execução avançada mostra o grafo à esquerda e as mensagens à direita. Os workflows Standard mostram uma sequência de cartões. Os dados de execução disponíveis descrevem essa execução, que pode diferir do designer atual.

Desloque ou amplie o grafo e depois clique num nó. Card Logs mostra as suas mensagens. Os nós de controlo, incluindo Wait ALL e Wait ANY, podem mostrar mensagens ao nível do nó. Leia a mensagem juntamente com o nó selecionado e o carimbo temporal da execução.

Verde significa sucesso, laranja condição falsa, vermelho erro e cinzento ignorado. Um nó ignorado não foi executado. Verifique se foi selecionado outro ramo ou se faltava uma entrada obrigatória na junção antes de alterar esse nó.

Siga o percurso real desde a entrada. Numa verificação de montante falsa, inspecione o laranja. Num erro, leia a mensagem e inspecione o vermelho. Um tratamento de erros pode ter sucesso enquanto a execução global continua a reportar o erro original.

Em Wait ALL, verifique cada origem e cada resultado ligado. Em ANY ou OR, procure uma origem correspondente. Duas saídas da mesma origem não são aprovações independentes. Um resultado laranja de condição pode ser intencional.

Registe o nome do workflow, a referência do documento, o carimbo temporal, o nó e a mensagem exata. Corrija a configuração ou os dados e teste um cenário repetível. Guarde e verifique a ativação. Compare uma nova execução com a execução anterior. Os registos anteriores continuam a descrever o comportamento anterior.

</details>

Continue com o [guia Advanced Workflows](README.md) ou os [Workflow Logs](../workflow-logs.md).

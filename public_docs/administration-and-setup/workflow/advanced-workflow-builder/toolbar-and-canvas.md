# Barra de ferramentas e Tela

## Vídeo: Construtor e canvas

Conheça o João e acompanhe a sua explicação na interface real do DocBits em português. Verifica o painel, a lista de workflows e a licença antes de abrir um rascunho não guardado no designer. Passo a passo, dá um nome ao workflow, configura a verificação do montante e duas ações, organiza os cartões e liga os dois percursos. Depois mostra como preparar testes com um documento ou dados personalizados. A conta de demonstração não tem uma subscrição Advanced Workflow e bloqueia a validação; o rascunho permanece não guardado e inativo.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4" %}

[Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.vtt) · [Transcrição (texto)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pt.txt) · 3:15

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

Administro o DocBits. Criamos uma verificação de faturas.

**Verificar o acesso**

Começo no painel de workflows e abro a lista. Depois verifico a licença. Workflow e Advanced Workflow precisam ambos de acesso ativo. Com os dois acessos ativos, Novo workflow apresenta Advanced Workflow. Esta conta de documentação não tem uma licença de workflow ativa. Por isso, continuo com uma pré-visualização não guardada no editor.

**Dar um nome ao workflow**

Estou no verdadeiro editor do DocBits. Primeiro, dou um nome claro ao rascunho. Vamos verificar o montante de uma fatura e usar duas ações simples para mostrar os percursos possíveis. Esta demonstração fica por guardar.

**Configurar a condição de montante**

Abro o menu para adicionar e escolho um cartão de condição. Na categoria Campo do documento, seleciono a condição Docfield. Introduzo o campo total_amount. Depois escolho a comparação maior que. E introduzo mil. Utilize a chave do seu próprio campo de documento. Um montante exatamente igual a mil não satisfaz esta comparação.

**Adicionar a ação Approval**

Agora adiciono um cartão de ação da categoria Campo do documento. A ação define um campo do documento. Uso a chave de demonstração approval_route. E introduzo o valor Approval. Isto identifica o percurso. Um processo de aprovação real precisa das suas próprias ações de negócio.

**Adicionar a ação Standard**

Adiciono um segundo cartão com a mesma ação. A ação define um campo do documento. Uso a chave de demonstração approval_route. Desta vez, o campo de demonstração recebe o valor Standard. Os dois cartões estão configurados. Ainda precisam de ligações para determinar qual a ação executada.

**Organizar os cartões**

Arrasto os cartões para uma disposição legível. As duas ações ficam à direita. A condição fica ao centro e Start à esquerda. Mover um cartão altera a posição. Não cria uma ligação.

**Ligar os percursos**

Arrasto da saída de Start para a entrada da condição. O percurso de sucesso segue uma ligação azul até Approval. O percurso laranja de condição não satisfeita segue para Standard. A saída vermelha de erro é distinta e destina-se a erros de avaliação. Aqui fica sem ligação. Num workflow de produção, defina como tratar estes erros.

**Preparar os testes**

O botão de teste na barra de ferramentas abre a seleção do documento de teste. Posso escolher um documento de demonstração ou preparar dados personalizados completos. Teste montantes superiores, inferiores e iguais a mil. Verifique também um montante em falta. Esta conta não tem licença Advanced Workflow. Mostro a preparação do teste, não um resultado executado.

**Validar, guardar e ativar**

A validação verifica ligações e configurações dos cartões. Nesta conta, a falta de licença impede a validação. Com uma conta autorizada, guardaria explicitamente no servidor. Depois verificaria a ativação em separado. Antes de guardar pela primeira vez, o interruptor está desativado. O indicador de rascunho automático refere-se a uma cópia local no navegador. Não significa que o workflow esteja guardado ou ativado.

</details>

[Ver os cinco capítulos](videos.md)

A barra de ferramentas do Advanced Workflow percorre a parte inferior da tela e dá-lhe tudo o que precisa para construir, navegar e gerir o fluxo.

## Controlos da barra de ferramentas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4" %}

**Vídeo:** Designer de Advanced Workflow: cartões e caminhos · 2:10 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Começar um novo Workflow** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=0.25)

Abra o Painel de fluxo de trabalho e selecione Novo fluxo de trabalho.

**Escolher Fluxo de trabalho avançado** · [0:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=5.816)

Escolha Fluxo de trabalho avançado. O designer abre com um nó de início, onde todo Workflow começa.

**Quando, E e Então** · [0:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=13.05)

Adicione cartões pelo menu Adicionar ou com um clique direito na tela. As três categorias de cartões são Quando, E e Então.

**Quando: a condição de disparo** · [0:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=25.283)

O cartão Quando é a condição de disparo. Ele decide quando o Workflow começa, por exemplo para um certo tipo de documento.

**E: mais uma condição** · [0:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=38.716)

Os cartões E adicionam mais condições. Eles verificam o documento, por exemplo o status. O resultado é sucesso ou uma condição não atendida.

**Então: o cartão de ação** · [0:52](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=52.116)

Os cartões Então são os cartões de ação. Eles alteram o documento, por exemplo preenchem um campo ou aprovam o documento.

**Arrastar para conectar** · [1:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=60.483)

Para conectar dois cartões, arraste de um ponto à direita de um cartão até a entrada à esquerda do próximo cartão.

**Azul: sucesso** · [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=68.116)

Azul é o caminho de sucesso. Todo cartão tem. O Workflow segue por ele quando o cartão termina.

**Laranja: condição não atendida** · [1:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=75.116)

Laranja é o caminho da condição não atendida. Só os cartões E têm. O Workflow segue por ele quando a condição não é atendida.

**Vermelho: erro** · [1:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=83.716)

Vermelho é o caminho de erro. Os cartões E e Então têm. O Workflow segue por ele quando um cartão falha com um erro.

**Se-senão com captura de erros** · [1:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=91.883)

Juntos, esses caminhos formam um se-senão com captura de erros. O sucesso executa uma ação, uma condição não atendida outra, e um erro uma alternativa, por exemplo uma tarefa para uma pessoa.

**Um caminho por status** · [1:44](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=104.083)

Para vários casos, encadeie cartões de Status do documento pelos caminhos de condição não atendida. Cada cartão verifica um status, então cada status ganha seu próprio caminho.

**O caminho até um cartão e a partir dele** · [1:54](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pt.mp4#t=114.283)

Clique em um cartão para destacar o caminho de execução dele: os cartões pelos quais um documento passa até chegar a ele e os que podem vir depois. O resto fica esmaecido. Aqui a tarefa só é alcançada a partir do cartão Quando, pelo caminho de erro vermelho do cartão de status.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4" %}

**Vídeo:** Descrições e notas do Workflow · 1:05 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**Explique o seu Workflow** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=0.25)

Um Workflow com vários ramos é mais fácil de manter quando se explica sozinho. O designer tem duas ferramentas para isso: uma descrição do Workflow inteiro e observações na tela.

**Descrever o Workflow inteiro** · [0:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=11.083)

Selecione Editar descrição na barra de ferramentas e diga em uma ou duas frases para que serve o Workflow. A descrição é salva quando você salva o Workflow.

**Adicionar uma observação** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=20.716)

Para explicar um único passo, clique com o botão direito na tela, abra o menu de adicionar e escolha Observação. A observação aparece onde você clicou.

**Clique duplo para escrever** · [0:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=30.75)

Clique duas vezes na observação para escrever nela, até quinhentos caracteres. Clique ao lado quando terminar.

**Mover e redimensionar** · [0:37](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=37.85)

Arraste a observação para perto dos cartões que ela explica e puxe o canto inferior direito para aumentá-la.

**Dar cor às observações** · [0:44](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=44.95)

Clique com o botão direito em uma observação para mudar a cor dela. As cores ajudam a agrupar observações, por exemplo azul para explicações e vermelho para perguntas em aberto.

**Observações nunca são executadas** · [0:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pt.mp4#t=55.25)

Observações são só para pessoas. Não estão ligadas a nenhum cartão e nunca são executadas, então não mudam o que o Workflow faz.

</details>

- **+ Adicionar** — abre o menu de nós para adicionar um nó (consulte [Nós](nodes.md)).
- **Undo / Redo** — recue ou avance pelas suas alterações.
- **Zoom in / Zoom out** — altere o nível de zoom da tela.
- **Nome do fluxo de trabalho** — nomeie o fluxo de trabalho diretamente.
- **Edit description** — adicione uma descrição para o fluxo de trabalho.
- **Variables** — abra o painel [Variables](variables.md).
- **Atalhos de teclado e ajuda** — prima **?** para consultar as combinações disponíveis.
- **Validate / Test** — verifique e execute o fluxo (consulte [Validação e Testes](validation-and-testing.md)).
- **Snap to grid** — ative/desative o alinhamento dos nós à grelha para esquemas organizados.
- **Mini-map** — ative/desative um pequeno mapa de visão geral para navegar em grafos grandes.
- **Save** — guarde o fluxo de trabalho. Um indicador de **auto-save** mostra quando o fluxo foi guardado automaticamente pela última vez.

## Atalhos de teclado

Apagou um cartão por engano? Prima **⌘ + Z** no Mac ou **Ctrl + Z** no Windows e no Linux para anular a última ação. Se estiver a escrever num campo, clique primeiro numa zona vazia do editor para que o atalho se aplique ao fluxo de trabalho.

Prima **?** para abrir **Atalhos de teclado e ajuda**. A janela mostra as combinações do seu sistema. Prima **Esc** para voltar ao editor.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-help-pt-20261231.png" alt="Atalhos de teclado e ajuda no Mac, com a tecla de comando representada por ⌘." width="560"><figcaption><p>No Mac, mantenha a tecla ⌘ premida ao copiar, colar ou duplicar um cartão.</p></figcaption></figure>

| Ação | Mac | Windows e Linux |
|---|---|---|
| Anular | ⌘ + Z | Ctrl + Z |
| Refazer | ⌘ + Shift + Z | Ctrl + Shift + Z |
| Copiar a seleção | ⌘ + C | Ctrl + C |
| Colar | ⌘ + V | Ctrl + V |
| Duplicar a seleção | ⌘ + D | Ctrl + D |
| Selecionar todos os cartões | ⌘ + A | Ctrl + A |
| Adicionar ou retirar um cartão da seleção | ⌘ + clique | Ctrl + clique |
| Selecionar uma área | Shift + arrastar | Shift + arrastar |
| Eliminar a seleção | Retrocesso ou Del | Del |
| Validar a estrutura | ⌘ + Shift + V | Ctrl + Shift + V |
| Abrir a janela de teste | ⌘ + Shift + T | Ctrl + Shift + T |
| Guardar | ⌘ + S | Ctrl + S |

Para adicionar um cartão, clique com o botão direito numa zona vazia do editor e escolha **Adicionar**. Para limpar a seleção, basta clicar numa zona vazia com o botão esquerdo.

**O que confirma a validação?** No exemplo, a condição verifica se o documento é uma fatura e a ação aprova o documento. Ao validar, o editor confirma que a estrutura é válida.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-validate-pt-20261231.png" alt="Mensagem verde com o texto O fluxo de trabalho é válido." width="356"><figcaption><p>A validação verifica a estrutura. Abra a janela de teste para escolher o documento e verificar o resultado.</p></figcaption></figure>

Mesmo com uma estrutura válida, o editor pode recusar a gravação. Se aparecer o aviso abaixo, preencha **Nome do fluxo de trabalho** com pelo menos três caracteres e volte a guardar.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-save-pt-20261231.png" alt="Aviso de que o nome do fluxo de trabalho é obrigatório e deve ter pelo menos três caracteres." width="356"><figcaption><p>Neste exemplo, o rascunho ficou por guardar porque faltava o nome.</p></figcaption></figure>

## Próximos passos

- Construa o fluxo com [Nós](nodes.md) e [Variáveis](variables.md).

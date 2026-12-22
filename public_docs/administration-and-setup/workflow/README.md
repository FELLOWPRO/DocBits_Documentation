---
description: Motor de Workflow do DocBits
---

# Workflow

<figure><img src="../../.gitbook/assets/docbits_workflow_3.png" alt="DocBits Fluxo de trabalho 3 - Construtor de workflow vazio com um campo Workflow name, espaços Add Card em When, And e Then e um botão Save"><figcaption></figcaption></figure>

## Motor de Workflow DocBits: Simplificando a Automação de Processos

### Compreender e preparar workflows <a href="#workflow-orientation" id="workflow-orientation"></a>

Conheça a conta de teste real do DocBits: oito execuções de workflow no Dashboard, dois workflows guardados com ordem de execução 100/200 e três cenários de teste aprovados. O tutorial também explica os workflows Standard e Advanced, as licenças, os modelos e o Card SDK.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4" %}

[Ver com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.html) · [Abrir vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4) · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.vtt) · [Transcrição](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.txt) · 3:07

<details>

<summary>Capítulos e transcrição</summary>

| Capítulo | Início |
| --- | --- |
| Conhecer o administrador | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=0.000) |
| Organização e acesso | [0:01](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=1.625) |
| Dashboard e filtros | [0:14](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=14.750) |
| Workflow List | [0:54](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=54.208) |
| Ordem de execução | [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=68.458) |
| Standard Workflow | [1:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=86.417) |
| Advanced Workflow | [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=98.917) |
| Licenças | [1:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=115.083) |
| Modelos | [2:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=130.750) |
| Test Manager | [2:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=143.333) |
| Card SDK | [2:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=158.500) |
| Verificar a preparação | [2:52](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-orientation-admin/v1/pt.mp4#t=172.542) |

**Conhecer o administrador**

Administro o DocBits.

**Organização e acesso**

Bem, começo por verificar a organização indicada no topo. Estas definições de workflow pertencem à organização selecionada. Nesta demonstração utilizo a nossa conta de teste da documentação.

**Dashboard e filtros**

O Workflow Dashboard dá-me a visão geral. Para esta vista, executei manualmente dois workflows de formação oito vezes com uma fatura de exemplo. Aqui vejo oito execuções no total e seis execuções bem-sucedidas. Em duas execuções, a condição do montante não foi cumprida. A taxa de sucesso também inclui estas verificações concluídas corretamente. Filtro pelo nome do workflow e verifico o período. Os contadores e o gráfico acompanham essa seleção. À direita, alterno entre workflows guardados e cenários de teste. As execuções do Test Manager são contadas separadamente.

**Workflow List**

Na Workflow List faço a gestão de cada workflow. Verifico o nome, o tipo Standard ou Advanced, a ordem de execução, o evento inicial e as ações disponíveis. Procuro um workflow existente antes de criar outro.

**Ordem de execução**

A ordem de execução importa quando vários workflows processam o mesmo documento. Verifico qual deve correr primeiro e de que dados precisa o seguinte. Aqui, a revisão da fatura tem a ordem cem e a verificação seguinte duzentos. Os valores mais baixos são executados primeiro.

**Standard Workflow**

Para uma regra linear escolho Standard Workflow. **When** define o evento inicial, **And** acrescenta condições, e **Then** executa as ações. A biblioteca de cartões disponibiliza os elementos disponíveis.

**Advanced Workflow**

Para percursos alternativos utilizo Advanced Workflow. Esta pré-visualização do designer mostra Start e ligações explícitas. Sucesso, uma condição falsa e um erro podem seguir percursos diferentes. A posição dos cartões não define a ordem de execução.

**Licenças**

Em License verifico separadamente o módulo base Workflow e o Advanced Workflow. Aqui ambos estão inativos. A janela do plano mostra as subscrições disponíveis. Fecho esta consulta sem alterar a subscrição. Uma pré-visualização do designer não é um motor de Workflow ativo.

**Modelos**

Os modelos permitem reutilizar um ponto de partida. Abro a biblioteca de modelos e a opção de modelo predefinido. Verifico sempre os campos, destinatários e ações antes de utilizar um modelo para o meu próprio processo.

**Test Manager**

O Test Manager guarda cenários de teste para workflows Standard e Advanced. Depois de configurar um workflow, acrescento dados representativos e resultados esperados. Run All Tests ajuda-me a verificar as alterações nesses cenários.

**Card SDK**

O Card SDK serve para extensões próprias. Os programadores podem utilizar um modelo, carregar um pacote ou importar do GitHub. Na administração habitual de workflows começo pela biblioteca de cartões existente.

**Verificar a preparação**

Antes de construir confirmo a organização, o acesso, a licença necessária, os campos do documento e o resultado pretendido. Decido se uma regra linear é suficiente. A próxima lição mostra como construir um Standard Workflow passo a passo.

</details>

### Introdução

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4" %}

**Vídeo:** Termos de Workflow: o que é o quê · 1:24 · [Legendas (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.vtt)

<details>

<summary>Transcrição</summary>

**As palavras dos vídeos** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=0.25)

Os vídeos usam algumas palavras várias vezes. Veja o que cada uma significa.

**Standard e Advanced** · [0:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=5.65)

Um Workflow é um conjunto de regras para documentos. Existem dois tipos.

**Standard: uma lista fixa** · [0:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=11.383)

Um Standard Workflow é uma lista fixa: cartões When, And e Then, de cima para baixo.

**Advanced: uma tela** · [0:18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=18.616)

Um Advanced Workflow é uma tela onde você posiciona cartões livremente e os liga.

**When, And, Then** · [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=26.016)

Os cartões fazem o trabalho. Um cartão When decide para quais documentos é o Workflow. Os cartões And verificam condições. Os cartões Then agem: atribuem ou exportam.

**Todo cartão é um nó, mas nem todo nó é um cartão** · [0:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=38.216)

Tudo na tela é um nó. Todo cartão é um nó, mas nem todo nó é um cartão: OR, Wait ANY e Wait ALL unem caminhos, e as observações só contêm texto.

**Uma entrada, três saídas** · [0:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=50.35)

Um cartão tem uma entrada e até três saídas: sucesso, condição não atendida em laranja e erro em vermelho.

**As ligações formam o caminho** · [0:58](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=58.283)

Uma ligação vai de uma saída à entrada do próximo nó. As ligações que um documento segue formam o seu caminho.

**Variáveis** · [1:05](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=65.116)

Variáveis são os valores nos campos de um cartão. Variáveis de Workflow guardam valores para os cartões seguintes.

**Execução e teste** · [1:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-terms/v1/pt.mp4#t=72.616)

Uma execução é o Workflow a trabalhar num documento real; o seu registo mostra o caminho. Um teste executa a tela num documento que você escolhe, e as ações são apenas simuladas.

</details>

No campo da automação de processos, o Motor de Workflow DocBits destaca-se pela sua abordagem direta e intuitiva. Este motor simplifica a criação e a gestão de workflows através de uma estrutura clara e simples baseada em regras. O princípio fundamental do seu design é a regra "Easy When-And-Then", que divide o processo de automação em três componentes fundamentais: Gatilho, Condição e Ação. Este guia explica como cada componente funciona dentro do sistema e como trabalham juntos para facilitar uma automação sem falhas.

### A Regra "Easy When-And-Then" Explicada

O Motor de Workflow DocBits opera segundo um princípio básico, mas poderoso, que torna a automação de workflows acessível a utilizadores de todos os níveis de competência. Este princípio está resumido na regra "Easy When-And-Then", que pode ser analisada da seguinte forma:

#### [When](.#when-trigger) (Gatilho)

* **Definição**: O componente "When" representa o _Gatilho_ do workflow. É o evento ou condição que inicia a execução do workflow. Os gatilhos podem ser uma variedade de ocorrências, como a chegada de um novo e-mail, uma data e hora específicas ou a criação de um novo documento.
* **Exemplo**: "Quando um novo formulário de cliente é enviado..."

#### [And](.#and-condition) (Condição)

* **Definição**: O componente "And" introduz a _Condição_ que tem de ser cumprida para que a ação prossiga. As condições funcionam como filtros ou critérios que refinam o gatilho, garantindo que o workflow só é executado em determinadas circunstâncias.
* **Exemplo**: "...e o cliente é do segmento 'Enterprise'..."

#### [Then](.#then-action) (Ação)

* **Definição**: Finalmente, a parte "Then" especifica a _Ação_ a executar quando o gatilho ocorre e a condição é satisfeita. As ações são as tarefas ou operações executadas pelo workflow, como enviar um e-mail, atualizar uma base de dados ou criar uma tarefa numa ferramenta de gestão de projetos.
* **Exemplo**: "...então atribuir o lead à equipa de vendas empresariais e enviar um e-mail de boas-vindas."

### Combinando Componentes para Automações Poderosas

Ao reunir estes três componentes — Gatilho, Condição e Ação —, o Motor de Workflow DocBits permite aos utilizadores criar workflows altamente personalizados e eficientes. Esta abordagem modular não só simplifica o processo de configuração de automações, como também oferece a flexibilidade para criar workflows complexos capazes de lidar com uma ampla gama de tarefas e processos.

## Percurso de principiante a especialista

[Percurso de principiante a especialista](workflow-learning-path/README.md). Percorra os níveis por ordem. Ler não basta: cada nível termina com configuração própria, expectativa verificável e provas. P0 evita erros fundamentais de execução; P1 aprofunda dados, decisões de negócio e integrações.

**Quando começa o workflow?** · [Aprovação e workflow](../../practice/50-cases.md#set-5) · [Validar um Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/4a66f115ff05dbc3/index.html?v=short-workflow-validate)

# Tarefas e onde encontrá-las

Tudo começa no cliente DocBits, em **Company Brain**. Os separadores no topo mostram **Chat**, **Base de conhecimento**, **Agentes**, **Automações**, **Ferramentas**, **Espaço Compartilhado** e **Configurações**. Faz perguntas no **Chat**, gere documentos na **Base de conhecimento** e um administrador ativa os modelos setoriais em **Configurações**. **Ferramentas** e **Espaço Compartilhado** não são abordados nesta documentação.

Os ecrãs seguem o idioma do seu utilizador DocBits. Alguns comandos são apresentados em inglês e podem ter nomes diferentes na sua versão do DocBits. Os nomes das bases de conhecimento e dos agentes de um modelo setorial são criados no idioma da pessoa que ativa o modelo (alemão ou inglês) e mantêm-se nesse idioma depois.

<figure><img src="../../.gitbook/assets/cb-chat-start-pt.png" alt="Menu Company Brain com Chat, Base de conhecimento, Agentes, Automações, Ferramentas, Espaço Compartilhado e Configurações, e o chat vazio com o campo de introdução e a seleção de agente Standard"><figcaption><p>O menu Company Brain e um chat vazio.</p></figcaption></figure>

Coluna de estado: **Disponível** funciona nos nossos testes. **Limitado** funciona com a limitação indicada. **Não disponível** está deliberadamente desativado ou não é oferecido.

## Tarefa e caminho de cliques

| Tarefa | Caminho de cliques | O que acontece | Estado |
| --- | --- | --- | --- |
| Ativar o Company Brain | Configurações → Módulo → Integração De Documentos → cartão **Company Brain** (administrador) | A entrada **Company Brain** aparece no menu à esquerda. | Disponível |
| Ativar a pesquisa web (opcional) | Company Brain → Configurações → **Organisation** → **Functions** → **Web search** (administrador) | O assistente pode pesquisar na internet pública; por predefinição, cada texto de pesquisa exige a sua confirmação. Consulte [Ativar e controlar a pesquisa web](web-search-admin.md). | Limitado: melhor esforço |
| Usar a pesquisa web numa pergunta | Company Brain → Chat → agente **Thorough** → fazer uma pergunta que exija informação pública | O assistente propõe um texto de pesquisa; confirma-o com **Send**, a não ser que o seu administrador tenha desativado a confirmação. Consulte [Utilizar a pesquisa web no assistente](web-search-use.md). | Limitado: melhor esforço |
| Ativar um modelo setorial | Company Brain → Configurações → **Organisation** → **Industry templates** (administrador) | São criadas três bases de conhecimento e três assistentes. | Disponível |
| Ativar a reconciliação de unidades de medida (opcional) | Company Brain → Configurações → **Organisation** → **Functions** → **Unit of measure reconcile** (administrador) | O assistente pode explicar diferenças de unidade, tamanho da embalagem, quantidade e preço de uma única fatura em relação à encomenda, à receção de mercadorias e ao conhecimento de embarque. Consulte [Configurar a reconciliação de unidades de medida](uom-reconcile-setup.md). | Limitado: uma fatura por pergunta, só leitura |
| Ativar os tempos de processamento de faturas (opcional) | Company Brain → Configurações → **Organisation** → **Functions** → **Invoice processing times** (administrador) | O assistente pode explicar passo a passo o tempo de processamento de uma única fatura. Consulte [Configurar os tempos de processamento de faturas](invoice-processing-times-setup.md). | Limitado: uma fatura por pergunta |
| Perguntar por que motivo uma fatura foi paga com atraso | Company Brain → Chat → agente **Thorough** → perguntar com o número da fatura ou o ID do documento | Obtém os dias por etapa. Consulte [Pedir no chat a explicação dos tempos de processamento de faturas](invoice-processing-times.md). | Limitado: sem montantes, sem avaliação de muitas faturas |
| Perguntar por que motivo as quantidades ou unidades de uma fatura não coincidem | Company Brain → Chat → agente **Thorough** → perguntar com o número da fatura, o nome do ficheiro ou o ID do documento | Obtém os documentos por linha, o fator de conversão com a sua fonte e a tolerância. Consulte [Pedir no chat a explicação de diferenças nas unidades de medida](uom-reconcile.md). | Limitado: uma fatura por pergunta, sem alterações aos fatores |
| Fazer uma pergunta | Company Brain → Chat → escolher um agente por baixo do campo de introdução → escrever a pergunta | Obtém uma resposta com uma referência de fonte. | Disponível |
| Abrir uma fonte | Chat → clicar na referência de fonte por baixo da resposta | O documento abre-se à direita, na página onde a resposta foi encontrada. | Disponível; limitado para Excel e imagens |
| Iniciar uma nova conversa | **New chat** (o botão **+** junto à lista de chats) | Uma conversa vazia, sem o histórico anterior. | Disponível |
| Criar uma base de conhecimento | Base de conhecimento → **Create Knowledge Base** | Escolhe o tipo e a indexação e introduz um nome. | Disponível |
| Carregar documentos | Base de conhecimento → abrir uma base de conhecimento → **Adicionar documento** → **Carregar documento** | Os ficheiros são lidos e tornados pesquisáveis. | Disponível; fotografias não reverificadas |
| Carregar uma pasta inteira | **Adicionar documento** → **Pasta de upload** | A estrutura de pastas é mantida. | Limitado: a estrutura foi testada, a caixa de seleção não |
| Escrever texto diretamente | **Adicionar documento** → **Edição online** | Escreve um documento Markdown e liberta-o com **Publish**. | Disponível |
| Adicionar documentos do DocBits | Abrir uma base de conhecimento → **From DocBits** | Seleciona documentos do DocBits e adiciona-os à base de conhecimento. | Limitado: ver abaixo |
| Ler o estado de processamento | Base de conhecimento → lista de documentos, coluna **Status** | Completed, Failed ou May be stuck; um clique no documento mostra os respetivos detalhes e o pipeline de processamento. | Disponível |
| Processar um documento novamente | Selecionar um documento → **Recriar documento** | O documento é lido novamente. | Disponível |
| Pastas e etiquetas | Base de conhecimento → árvore de pastas à esquerda; **Add tags** na linha do documento | Os documentos podem ser ordenados e filtrados. | Disponível |
| Mover documentos entre pastas | Selecionar documentos → **Mover para a pasta** | O documento muda de pasta sem ser lido novamente. | Disponível |
| Descarregar vários documentos | Selecionar documentos → **Baixar selecionado** | Obtém um ficheiro ZIP com os originais. | Disponível |
| Editar secções de texto | Abrir um documento → **View Chunks** → lápis na secção | O texto alterado é usado de imediato nas respostas. | Disponível |
| Manter metadados | Abrir um documento → **Custom metadata** → lápis | Até 20 campos personalizados por documento. | Disponível |
| Rastrear alterações | Base de conhecimento → símbolo de engrenagem → **Management & Audit** → **Activity** | Uma lista de criação, carregamento e alterações, com hora e pessoa. | Disponível |
| Ver imagens de documentos | Base de conhecimento → separador **Gallery** | Mostra imagens incorporadas em documentos. | Limitado |
| Resumo semanal | Company Brain → **Automações** | Um assistente compila um resumo dos documentos prestes a caducar. | Limitado |
| Copiar uma base de conhecimento | Função **Copy** da base de conhecimento | A cópia é criada em segundo plano, incluindo as pastas. | Limitado: o caminho no ecrã não foi verificado separadamente |
| Mover documentos entre bases de conhecimento | – | Não é oferecido na seleção múltipla. | Não disponível |
| Obter um documento por endereço web | – | A importação por endereço web está desativada. | Não disponível |

## Ativar o Company Brain (administrador)

1. Abra **Configurações** → **Módulo** → **Integração De Documentos**.
2. Ative **Company Brain**. A opção aparece no menu à esquerda.

<figure><img src="../../.gitbook/assets/ka-module-card-pt-1231.png" alt="Interruptor do Company Brain antes da ativação"><figcaption><p>Ative o Company Brain com o interruptor à direita.</p></figcaption></figure>

{% hint style="info" %}
Se a entrada **Company Brain** não existir no menu à esquerda, o módulo não está ativado para a sua organização. Fale com o seu administrador.
{% endhint %}

## Ativar um modelo setorial (administrador)

Abra **Company Brain** → **Configurações** → **Organisation** → **Industry templates**. Existem modelos para Construction, Chemicals, Electrical, Trade, Food, Life sciences, Mechanical engineering, Legal and contracts e Transport. Consulte [Modelos setoriais](industry-templates/README.md) para saber o que cada um oferece.

<figure><img src="../../.gitbook/assets/cb-templates-pt.png" alt="Company Brain Settings, secção Modelos da indústria: nove cartões, cada um com 3 agentes e 3 bases de conhecimento e um botão Ligar"><figcaption><p>A secção Modelos da indústria com os nove modelos.</p></figcaption></figure>

1. Abra o cartão do seu setor e ative-o. O cartão passa a mostrar «On» e «3 agents · 3 knowledge bases».
2. Carregue documentos para as bases de conhecimento.
3. Para o desativar, escolha **Switch off**. Os assistentes desaparecem; as bases de conhecimento e os documentos mantêm-se. Voltar a ativá-lo não cria duplicados.

Apenas os administradores veem o separador **Organisation** com **Industry templates**. Os membros sem direitos de administrador utilizam o Chat e os assistentes existentes. **Configurações** contém também os separadores **Assistant**, **Chat history**, **Memory** e **Models**; não são abordados aqui.

## Fazer uma pergunta e abrir a fonte

Abra o **Chat**. Por baixo do campo de introdução, o botão mostra o agente selecionado; **Standard** é o predefinido. Escolha um agente em **Custom Agents** para usar um assistente de um modelo setorial. As bases de conhecimento desse assistente aparecem então como chips acima do campo de introdução. Escreva a sua pergunta e envie-a. [Escolher o agente certo](choose-the-right-agent.md) explica como os agentes integrados diferem.

<figure><img src="../../.gitbook/assets/cb-agent-picker-pt.png" alt="A seleção de agente por baixo da introdução do chat, com o título Selecionar agente, os agentes integrados e os agentes personalizados"><figcaption><p>Escolha um agente: primeiro os agentes integrados, depois os agentes personalizados dos seus modelos.</p></figcaption></figure>

Cada resposta com um local de origem mostra uma referência de fonte por baixo do texto. Um clique abre a pré-visualização à direita. Mostra o documento, a sua base de conhecimento e a página onde a resposta foi encontrada. PDF, PDF digitalizado, Word, Markdown e texto mostraram nos nossos testes o local onde a resposta foi encontrada.

<figure><img src="../../.gitbook/assets/cb-chat-answer-pt.png" alt="Resposta no chat a uma pergunta sobre uma remessa, com uma referência de fonte por baixo do texto"><figcaption><p>Uma resposta com a respetiva referência de fonte.</p></figcaption></figure>

* **Excel:** o ficheiro abre-se, mas a linha não é realçada. A pré-visualização indica «Could not pinpoint the cited passage; the original is open».
* **Imagens e fotografias:** a pré-visualização mostra a imagem. O texto no seu interior não é confirmado («exact text not confirmed»).
* As referências de fonte podem também aparecer junto de «não consta dos documentos». Listam documentos que o assistente verificou; não são prova de um valor.
* **Seja preciso**, por exemplo usando o número do documento. Se perguntar por um número que não existe, o assistente responde «não consta dos documentos» em vez de dar o valor de um número semelhante.

## Carregar documentos e ler o estado

A base de conhecimento mostra os seus documentos numa lista com nome, etiquetas e estado. **Adicionar documento** abre um menu com **Carregar documento**, **Pasta de upload** e **Edição online**.

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-pt.png" alt="Lista de bases de conhecimento com uma descrição e uma contagem de documentos em cada cartão"><figcaption><p>As bases de conhecimento da sua organização.</p></figcaption></figure>

Na vista **CROSS**, selecione **Adicionar documento** e mude para a suborganização à qual pertence a base de conhecimento. Selecione novamente **Adicionar documento** para abrir o menu. Para carregar uma pasta do computador, escolha **Pasta de upload**.

<figure><img src="../../.gitbook/assets/ka-add-document-menu-pt-1231.png" alt="Menu para carregar um ficheiro ou uma pasta e escrever um documento online"><figcaption><p>Escolha um ficheiro ou uma pasta ou escreva um documento online.</p></figcaption></figure>

1. Base de conhecimento → abrir uma base de conhecimento → **Adicionar documento** → **Carregar documento**.
2. Escolha os ficheiros. Na página de confirmação pode definir etiquetas e opções, por exemplo se é criado um resumo. Depois escolha **Upload and parse**.
3. O painel de carregamento mostra contadores («Parsing 0 of 7») e estados intermédios («Waiting to parse», «Generating summary...», «Searchable, still optimizing», «Done»). Pode sair da página; o processamento continua.

Notas sobre ficheiros:

* O ecrã indica um máximo de **50 MB por ficheiro** para PDF, formatos de escritório, texto e Markdown. Não testámos ficheiros desse tamanho.
* Nos nossos testes foram lidos PDF, PDF digitalizado, Word, Excel, Markdown, texto e fotografias. Os ficheiros de e-mail (.eml) e os ficheiros XML são rejeitados, tal como os ficheiros vazios.
* Carregar novamente o mesmo ficheiro é rejeitado; o existente mantém-se inalterado.
* **Fotografias:** a leitura de uma fotografia como texto funcionou nos nossos testes. O carregamento de uma fotografia no ecrã estava bloqueado em versões de teste anteriores até o processamento de imagens («Multimodal») ser ativado e um modelo ser escolhido. Não reverificámos isto na versão atual.

### Estado

| Indicação | Significado | O que fazer |
| --- | --- | --- |
| Concluído | Lido e pesquisável. | Nada. |
| Failed | O processamento falhou; a mensagem é mostrada no cartão. | Selecione o documento → **Recriar documento**. Se falhar novamente, consulte [Resolução de problemas](troubleshooting.md). |
| May be stuck | Sem progresso há algum tempo. | Abra o pipeline de processamento, escolha **Stop parsing** e depois **Recriar documento**. Sem ação, o documento é definido automaticamente como Failed ao fim de algum tempo. |

Clique num documento para ver os seus detalhes: **Basic info**, **Custom metadata**, **Summary** e **File Content** com **Preview** e **View Chunks**. Na parte superior dos detalhes do documento, selecione o ícone do gráfico (**Ver rastreamento**). A cronologia indica quanto tempo demorou cada etapa. Passe o ponteiro sobre o ícone de informação para ver as opções utilizadas neste processamento.

<figure><img src="../../.gitbook/assets/ka-processing-pipeline-pt-1231.png" alt="Cronologia do processamento e opções de análise do documento"><figcaption><p>Neste exemplo, a criação do resumo está ativada.</p></figcaption></figure>

Quando é detetada uma paragem, aparece um aviso: «No progress for N minutes; this may be stuck». Quando uma paragem termina automaticamente, a mensagem de erro indica «task stuck in processing…». Utilize **Recriar documento** para tentar novamente. Vimos estas mensagens em versões de teste anteriores.

## Adicionar documentos do DocBits

Utilize **From DocBits**, junto a **Adicionar documento**, para adicionar documentos que o DocBits já contém, como faturas, sem os carregar novamente. O painel «Add documents from DocBits» lista os seus documentos do DocBits com um campo de pesquisa, um contador («0 of 20 selected») e o botão **Add N documents**. Por baixo, «Copies from DocBits in this knowledge base» lista o que adicionou anteriormente.

{% hint style="warning" %}
Todas as pessoas que podem abrir esta base de conhecimento podem ler o conteúdo dos documentos que adicionar, mesmo que não os possam abrir no DocBits. Adicione apenas documentos que todos os leitores da base de conhecimento possam ver.
{% endhint %}

Estado: verificámos a transferência de documentos do DocBits através da interface para programadores (API) e vimos o painel de seleção no ecrã. Nas nossas verificações, não adicionámos documentos através do painel.

## Criar uma base de conhecimento

Base de conhecimento → **Create Knowledge Base**. Escolhe:

* **Tipo de conteúdo:** Documents ou FAQ.
* **Indexação (Indexing Strategy):** «RAG Search» para pesquisar documentos, «Wiki» para páginas wiki ligadas. O grafo de conhecimento é uma definição separada (**Knowledge Graph**).
* **Imagens:** **Image Processing** controla como as imagens dentro dos documentos são processadas.

Para abrir as definições de uma base de conhecimento existente, utilize o símbolo de engrenagem junto aos separadores **Documents** e **Gallery**. As definições estão agrupadas em **Basic Information**, **Indexing & Parsing** (Parser Engine, Chunking Settings, Image Processing, Knowledge Graph, Advanced Settings), **Publishing** (Sharing) e **Management & Audit** (Activity).

Os modelos para embedding, resumo e processamento de imagens estão predefinidos; não escolhe um modelo de embedding. Pode alterar a indexação enquanto a base de conhecimento estiver vazia, mas não depois («The indexing strategy cannot be changed once the knowledge base contains content»).

{% hint style="warning" %}
**Guardar o tamanho das secções:** nos nossos testes, guardar o tamanho das secções (**Chunking Settings**) com **Save and Close** não funcionou de forma fiável: a alteração não teve efeito e as definições existentes podiam ser repostas. Não reverificámos isto na versão atual. Verifique os valores depois de guardar e não os altere sem necessidade.
{% endhint %}

## Pastas e etiquetas

* A **árvore de pastas** está à esquerda na base de conhecimento. Mova documentos com **Mover para a pasta**; não são lidos novamente.
* Mover uma pasta para uma das suas próprias subpastas é rejeitado. Testámos a mudança de nome, a movimentação e a fusão de pastas através da interface para programadores (API), não separadamente no ecrã.
* **Etiquetas:** utilize **Add tags** na linha do documento ou selecione vários documentos e escolha **Etiqueta de lote**. Atenção: **Batch Tag substitui as etiquetas existentes** dos documentos selecionados.
* Filtrar por várias etiquetas mostra os documentos que têm qualquer uma das etiquetas (OU).
* As etiquetas automáticas (Auto-Tag, no máximo 3 por documento) são opcionais, estão desativadas por predefinição e afetam apenas os documentos processados depois de as ativar.

## Selecionar vários documentos

Selecione documentos com as caixas de seleção. Uma barra na parte inferior mostra quantos estão selecionados e as ações **Baixar selecionado**, **Recriar documento**, **Etiqueta de lote**, **Mover para a pasta** e **Excluir selecionados**.

<figure><img src="../../.gitbook/assets/ka-multi-select-pt-1231.png" alt="Barra de ações com dois documentos selecionados"><figcaption><p>Verifique quantos documentos selecionou antes de aplicar uma ação a todos.</p></figcaption></figure>

{% hint style="warning" %}
**Excluir selecionados** remove os documentos selecionados. Verifique a seleção antes de confirmar.
{% endhint %}

## Editar secções de texto

Num documento, **View Chunks** mostra as secções de texto. Cada secção tem um lápis, o histórico e um interruptor. Depois de guardar, a secção é indexada novamente e as respostas usam o novo texto. As versões anteriores ficam no histórico e podem ser restauradas. Se duas pessoas editarem a mesma secção ao mesmo tempo, a segunda pessoa recebe uma mensagem de conflito («Chunk was modified by another user») e tem de recarregar. Após uma alteração, pode regenerar o resumo do documento ou introduzi-lo manualmente.

## Metadados

Cada documento pode ter até 20 campos personalizados (apresentados como «20/20»). Um 21.º campo é rejeitado.

## Copiar, mover e descarregar

* **Copiar uma base de conhecimento** decorre em segundo plano e inclui documentos e pastas. A cópia tem o mesmo nome do original; mude-lhe o nome para as distinguir.
* **Descarga em massa:** apenas as funções com direitos de edição (Contributor e superiores) podem descarregar; os Viewers não. O ficheiro ZIP mantém os nomes de ficheiro originais.
* Não testámos a descarga de mais de 200 documentos nem de volumes muito grandes.

## Wiki, grafo de conhecimento e galeria

* **Gallery** (separador junto a **Documents**): mostra imagens **incorporadas em documentos** (por exemplo em PDF ou Word), desde que o processamento de imagens esteja ativado. As fotografias carregadas isoladamente não aparecem aí; são lidas por reconhecimento de texto e ficam disponíveis para perguntas. As descrições das imagens estavam vazias nos nossos testes («No caption»).
* **Grafo de conhecimento:** ative-o por base de conhecimento em **settings** → **Knowledge Graph** (**Enable Entity-Relationship Extraction**), depois de um administrador ter ativado a função **Knowledge graph**. O que faz e o que custa: [Grafo de conhecimento](knowledge-graph.md).
* **Wiki e grafo de conhecimento:** o agente **Especialista em grafo de conhecimento** indica os documentos relacionados com as fontes, por exemplo que relatórios se referem a uma guia de remessa. O modelo setorial Legal and contracts constrói um grafo para a sua base de conhecimento **Contracts and amendments**. Consulte [Grafo de conhecimento](knowledge-graph.md).

## Resumo semanal (Automations)

**Automações** lista um calendário semanal por modelo setorial («Every Mon at 07:00»). Cada calendário começa como **Paused**. O assistente por detrás compila o que está prestes a caducar de acordo com os seus documentos, com o local de origem e uma nota quando falta uma data. Nos nossos testes, o resumo foi executado com sucesso no arranque manual em oito dos nove setores.

<figure><img src="../../.gitbook/assets/cb-automations-pt.png" alt="Lista de automações com calendários semanais, cada um Todo seg. em 07:00 e marcado Em pausa"><figcaption><p>Os calendários semanais dos modelos setoriais, todos em pausa.</p></figcaption></figure>

Limitações: o resultado aparece no histórico do assistente; não há envio por e-mail. Não testámos separadamente o arranque a partir do ecrã **Automações**. Verificámos o resultado quanto ao êxito e à forma, não cada linha quanto à correção.

## Funções

* **Administrator:** ativa e desativa o módulo e os modelos setoriais.
* **Contributor (função predefinida dos membros):** carrega, edita e elimina as suas próprias bases de conhecimento e cria novas.
* **Viewer:** lê e faz perguntas. Carregar, editar, eliminar, criar e descarregar estão bloqueados para os Viewers e não são oferecidos no ecrã.

Estas regras de funções resultam dos nossos testes numa instalação de teste separada; não as voltámos a testar no ambiente de desenvolvimento atual.

Consulte também: [Resolução de problemas](troubleshooting.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

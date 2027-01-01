# Company Brain

[Instalar o Company Brain no macOS e no Windows](install-company-brain.md)

[12 casos práticos com vários agentes](multi-agent-use-cases.md)

[Como trabalhar com vários agentes](multi-agent.md)

**Quando a colega mais experiente se vai**

Na sexta-feira a chefe de serviço reforma-se. Na segunda-feira, um cliente pergunta quando pode esperar uma resposta sobre a «Sete Azul». A nova colega não conhece nem o apelido nem a cláusula de exceção no contrato de serviço.

[Percurso de aprendizagem · Transmitir conhecimento](knowledge-transfer.md) · [Escritório de advogados e verificação de contratos](industry-templates/legal-and-contracts.md)

{% file src="../../.gitbook/assets/Company-Brain-12-pt.zip" %}
Descarregar pacote de exercícios · doze PDFs fictícios em quatro pastas
{% endfile %}

**Vamos ter os dois certificados para a bomba P7 em maio?**

As compras encontram um certificado que expira a 30 de abril. Procurar apenas por datas de validade deixaria escapar um segundo requisito. A ficha do produto indica também um certificado de material, e esse certificado não tem data de fim. O comprador tem de **pedir uma renovação e esclarecer uma data em falta**.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/knowledge-assistant/certificate-review/12dc6bc447c3/pt.mp4" %}

[Ver o vídeo em português na videoteca](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/dc279e8de8417503/index.html?v=company-brain-certificate-review) · [Explorar os nove vídeos setoriais](industry-templates/README.md)

## Experimente com três documentos

Use **1 de abril de 2027** como data de teste. Descarregue estes documentos fictícios e coloque os três na mesma base de conhecimento.

* [Ficha do produto P7](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/P7.pdf) indica a Demo Nord como fornecedor e enumera os dois certificados exigidos.
* [Certificado de inspeção Z17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z17.pdf) inclui uma data de validade.
* [Certificado de material Z18](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/certificate-review/v1/en/Z18.pdf) indica o material e não apresenta data de validade.

### Como a base de conhecimento o ajuda a responder à pergunta

Em **Knowledge Base**, [crie uma base de conhecimento baseada em documentos](set-up-a-knowledge-base.md) chamada «Suppliers». Em **Advanced**, escolha **RAG Search** e **Wiki** em conjunto enquanto a base de conhecimento ainda está vazia. Para este exemplo, ative também o [grafo de conhecimento](knowledge-graph.md) para a sua organização e a extração de relações para esta base de conhecimento. Carregue os ficheiros e aguarde pelo processamento.

| Pergunta da equipa | Como o Company Brain ajuda | O que verificar |
| --- | --- | --- |
| «Quando expira o Z17?» | **RAG** significa *retrieval-augmented generation*. A pesquisa obtém passagens relevantes e entrega-as ao modelo de linguagem para responder à sua pergunta no [chat](chat-with-sources.md). | Abra o Z17 na página 1 e leia «Valid through». |
| «O que fornece a Demo Nord?» | O **wiki** cria páginas de tópicos ligadas entre si. Um novo colega pode ficar a conhecer o fornecedor e o produto e seguir as ligações para os documentos. | Confirme os detalhes nas fontes originais. |
| «O que mais precisamos para esta bomba?» | O **graph** pode ligar a Demo Nord ao P7 e o P7 ao Z17 e ao Z18. Pode descobrir o segundo certificado mesmo que só conhecesse o Z17. | Compare as ligações com a ficha do produto. O grafo pode falhar uma ligação. |

### Guarde a verificação para que toda a equipa a possa repetir

O Chat trata de uma única pergunta. Para garantir que todos verificam as datas em falta na próxima bomba, selecione **Agents → Create Agent**. Dê ao [agente](agents.md) o nome «Certificate reviewer», selecione a base de conhecimento Suppliers e guarde esta instrução em **Prompts**.

> Utilize apenas a base de conhecimento Suppliers. Encontre todos os certificados que a ficha do produto exige para o produto pedido. Verifique cada certificado à data indicada. Indique separadamente as datas de validade nos próximos 30 dias e as datas em falta. Inclua o produto, o ID do certificado, a conclusão, o ficheiro de origem e a página. Assinale os documentos em falta. Nunca invente uma data.

Escolha **Certificate reviewer** no chat e pergunte «Verifique o P7 em 1 de abril de 2027». Compare a resposta com esta **lista de verificação esperada**.

| Constatação | Prova | Próximo passo |
| --- | --- | --- |
| O Z17 expira dentro de 30 dias | Z17.pdf, página 1, válido até 30 de abril de 2027 | Pedir uma renovação para maio |
| O Z18 não tem data de fim | Z18.pdf, página 1, sem período de validade | Confirmar a validade com o fornecedor. Uma data em falta não estabelece a expiração. |

### Execute a mesma revisão todas as segundas-feiras

Selecione **Automations → New automation**. Introduza «Todas as segundas-feiras às 7 horas, peça ao Certificate reviewer para verificar o P7 na data de execução. Mostre os problemas pendentes com as fontes.» Escolha o fuso horário da equipa e **Read only**. Use **Run now** para testar e rever o resultado no histórico antes de ativar a [agenda](automations.md).

As compras podem começar cada semana com os problemas pendentes. Quando chega um novo certificado, a equipa atualiza a base de conhecimento. O agente mantém as mesmas regras de revisão. A equipa decide quem contacta o fornecedor e se a bomba pode ser aprovada.

## Mais vídeos introdutórios

**Como transformar uma pergunta numa verificação semanal?**

Faça a pergunta no chat e confirme a resposta no documento citado da base de conhecimento. Consulte a wiki para perceber o contexto e o grafo para ver as relações entre documentos. Teste a mesma verificação com um agente personalizado antes de a agendar.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pt.mp4" %}

_Company Brain · Português · 2:17_

[Ver o vídeo em português na videoteca](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/dc279e8de8417503/index.html?v=company-brain-overview) · [Descarregar o vídeo Company Brain](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-xiaohei/v1/pt.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4" %}

_Demonstração com dados inventados · Inglês · 1:23 min · Full HD_

[Vídeo em inglês com legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.html) · [Descarregar o vídeo em inglês](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/rag/overview/v2/en.mp4)

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4" %}

_O DocBits Company Brain em 78 segundos: de documentos dispersos a respostas com fontes · Demonstração com dados inventados · Inglês · 1:18 min · Full HD_

[Descarregar o vídeo](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/knowledge-assistant/company-brain-swiss/v1/en.mp4)

<figure><img src="../../.gitbook/assets/cb-chat-start-pt.png" alt="Company Brain with the tabs Chat, Knowledge Base, Agents, Automations, Toolbox, Shared Space and Settings, and an empty chat with the input field"><figcaption><p>O Company Brain no cliente DocBits: os separadores no topo, um chat vazio por baixo.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/ka-source-preview-pt.png" alt="Chat answer about a change order with the source preview on the right showing the scanned document and the note Found on page 1"><figcaption><p>Uma resposta com a respetiva fonte: o documento abre-se ao lado do chat.</p></figcaption></figure>

{% hint style="info" %}
Todos os exemplos nesta secção utilizam **dados de demonstração inventados**: empresas fictícias, números de documentos, montantes e valores. Servem apenas para mostrar como o assistente funciona. Não são dados de clientes nem uma promessa de resultados com os seus documentos.
{% endhint %}

## Os blocos de construção

| Bloco | O que é | Onde o encontra |
| --- | --- | --- |
| **Knowledge base** | Uma prateleira para os seus documentos. O DocBits lê-os, também digitalizações e fotografias, e torna-os pesquisáveis. | Separador **Knowledge Base**, consulte [Configurar uma base de conhecimento](set-up-a-knowledge-base.md) |
| **Chat** | A conversa. Pergunta, o agente procura e mostra a fonte de cada resposta. | Separador **Chat**, consulte [Chat com fontes](chat-with-sources.md) |
| **Agent** | Um especialista com instruções fixas e bases de conhecimento fixas. Existem agentes integrados e pode criar os seus, até a partir de uma frase. | Separador **Agents**, consulte [Agentes](agents.md) |
| **Automation** | Uma tarefa que volta por si, por exemplo um relatório todas as segundas-feiras às 07:00. | Separador **Automations**, consulte [Automações](automations.md) |
| **Approval** | O assistente pergunta antes de alterar seja o que for. Escolhe até onde ele pode agir. | **Settings** → **Assistant**, consulte [Aprovações e níveis de acesso](approvals.md) |
| **Knowledge graph** | Um mapa das partes, contratos e datas que se relacionam entre documentos. Opcional. | Separador **Graph** de uma base de conhecimento, consulte [Grafo de conhecimento](knowledge-graph.md) |
| **Industry template** | Três bases de conhecimento e três agentes prontos para o seu setor. Estão disponíveis nove setores. | **Settings** → **Organisation**, consulte [Modelos setoriais](industry-templates/README.md) |

## O que pode fazer

* **Fazer perguntas em frases completas.** Por exemplo: «Que prazo de pagamento e que período de pré-aviso se aplicam ao contrato de fornecimento LV-2607-9239?» Recebe o valor e o documento do qual foi lido.
* **Trabalhar com a versão válida.** Se um documento existir em duas versões, o assistente fornece o valor da mais recente e indica qual a versão substituída. Se dois documentos se contradisserem, apresenta ambos os valores com as respetivas fontes em vez de escolher um.
* **Receber «não está nos documentos» em vez de um número inventado.** Se a informação não estiver nos documentos carregados, o assistente indica-o. É uma resposta útil: o documento está em falta.
* **Ler digitalizações e fotografias de documentos.** Os PDF digitalizados são lidos por reconhecimento de texto e podem depois ser pesquisados e consultados.
* **Perguntar no seu idioma.** Nos nossos testes, a resposta seguiu o idioma da pergunta (testado em alemão, inglês e francês), mesmo quando o documento estava escrito noutro idioma.
* **Descrever um agente numa frase.** O Company Brain propõe as bases de conhecimento e as instruções. Consulte [Agentes](agents.md).
* **Deixar uma pergunta correr segundo um calendário.** Consulte [Automações](automations.md).
* **Começar com um modelo setorial.** Um administrador ativa um modelo para um de nove setores e obtém bases de conhecimento e agentes prontos a usar. Consulte [Modelos setoriais](industry-templates/README.md).

## Como funciona em quatro passos

1. **Um administrador ativa o Company Brain** para a sua organização e, se pretendido, um modelo setorial. Consulte [Administração](administration.md).
2. **Carrega documentos** numa base de conhecimento (PDF, PDF digitalizados, Word, Excel, Markdown, texto, fotografias).
3. **Faz uma pergunta no chat** e escolhe um agente. Consulte [Chat com fontes](chat-with-sources.md).
4. **Abre a fonte** por baixo da resposta e confirma o valor no documento.

Quando uma pergunta merece ser repetida, crie um agente para ela e uma automação que a execute segundo um calendário.

## O que não é

O Company Brain é uma **ferramenta de investigação com fontes**. Não substitui a verificação do original nem decide por si.

* Não fornece **aconselhamento jurídico** nem toma decisões de aprovação, pagamento ou conformidade.
* Não é **um arquivo**. O seu arquivo ou sistema de gestão documental continua a ser o local dos originais.
* Não **substitui relatórios e dashboards do DocBits**. Totais, listas e filtros sobre muitos documentos («todas as faturas em aberto acima de 10 000 EUR») provêm do dashboard do DocBits e dos campos extraídos.
* Não é **um sistema validado**. Em áreas regulamentadas, por exemplo nas ciências da vida, utilize-o apenas como ferramenta de consulta.

Leia [O que pode e não pode fazer](what-it-can-and-cannot-do.md) antes de confiar nele para decisões importantes.

## Nesta secção

| Página | Para que serve |
| --- | --- |
| [O que é a base de conhecimento do DocBits?](what-is-the-knowledge-base.md) | Compreender a base de conhecimento como uma prateleira para os seus documentos |
| [Configurar uma base de conhecimento](set-up-a-knowledge-base.md) | Escolher tipo, indexação, descrição e tipo de documento ao criar uma base de conhecimento |
| [Chat com fontes](chat-with-sources.md) | Fazer uma pergunta, escolher um agente, abrir a fonte e ler o que cada resposta mostra |
| [Agentes](agents.md) | Escolher um agente integrado, descrever um novo agente numa frase ou deixar vários agentes partilhar uma tarefa |
| [Automações](automations.md) | Executar uma pergunta segundo um calendário e ler o resultado |
| [Aprovações e níveis de acesso](approvals.md) | Decidir até onde o assistente pode agir e aprovar ou rejeitar as suas alterações |
| [Grafo de conhecimento](knowledge-graph.md) | Ativar o mapa de partes, contratos e datas e fazer perguntas entre documentos |
| [Modelos setoriais](industry-templates/README.md) | Ver o que o modelo do seu setor oferece, com exemplos de perguntas |
| [Créditos e faturação](credits-and-billing.md) | Ver como a importação de documentos consome créditos |
| [Administração](administration.md) | Administradores: ativar o Company Brain, modelos, funções e suborganizações |
| [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) | Saber onde clicar para cada tarefa |
| [Escolher o agente certo](choose-the-right-agent.md) | Compreender os agentes integrados e escolher o mais adequado para a sua pergunta |
| [Rever os tipos de ligação](review-connection-types.md) | Aprovar, alterar ou rejeitar os tipos de ligação que o assistente propõe para o grafo de conhecimento e anular cada decisão |
| [Escolher de onde vem uma ligação](set-connection-source.md) | Permitir um tipo de ligação ou um tipo de elemento apenas a partir de determinadas fontes |
| [Pedir no chat a explicação de diferenças nas unidades de medida](uom-reconcile.md) | Perguntar por que motivo a quantidade, unidade ou preço de uma fatura difere da encomenda, receção e conhecimento de embarque |
| [Pedir no chat a explicação dos tempos de processamento de faturas](invoice-processing-times.md) | Perguntar por que motivo uma fatura foi paga com atraso e ler a resposta com os dias por etapa |
| [Configurar os tempos de processamento de faturas](invoice-processing-times-setup.md) | Administradores: ativar a função por organização e verificá-la |
| [Configurar a reconciliação de unidades de medida](uom-reconcile-setup.md) | Administradores: ativar a função por organização e verificar os dados mestres e as tolerâncias |
| [Bases de conhecimento: o que é lido e como perguntar](knowledge-bases-and-search.md) | Saber o que o DocBits lê de um documento e como pedir um número exato |
| [Resolução de problemas](troubleshooting.md) | Procurar um sintoma e a ação que ajuda a resolvê-lo |
| [O que pode e não pode fazer](what-it-can-and-cannot-do.md) | Compreender os limites e o que foi testado |
| [Modelos, limites e glossário](models-limits-glossary.md) | Ver que tipos de modelos são usados, onde fica guardado o grafo de conhecimento, os seus limites e os termos usados |
| [Utilizar a pesquisa web no assistente](web-search-use.md) | Utilizadores: fazer perguntas que exijam informação pública e conhecer os limites |
| [Ativar e controlar a pesquisa web](web-search-admin.md) | Administradores: ativar a pesquisa web opcional e compreender a proteção de dados e os limites |

{% hint style="warning" %}
Os documentos de demonstração utilizados nos nossos testes são curtos e limpos. Apenas um projeto-piloto com os seus próprios documentos poderá mostrar como o assistente funciona, por exemplo com contratos longos, escrita manual ou cópias de fraca qualidade.
{% endhint %}

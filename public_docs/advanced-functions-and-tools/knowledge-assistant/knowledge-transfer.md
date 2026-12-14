# Percurso de aprendizagem · Transmitir conhecimento

[12 casos práticos com vários agentes](multi-agent-use-cases.md)

[Como trabalhar com vários agentes](multi-agent.md)

## Quando a colega mais experiente se vai

Na sexta-feira a chefe de serviço reforma-se. Na segunda-feira, um cliente pergunta quando pode esperar uma resposta sobre a «Sete Azul». A nova colega não conhece nem o apelido nem a cláusula de exceção no contrato de serviço.

O DocBits consegue ler a referência e o preço numa fatura. Este cliente quer saber quando vai receber uma resposta. É preciso identificar a máquina pela alcunha, encontrar a adenda certa e verificar que dado falta na comunicação.

A experiência que existe apenas na cabeça de uma pessoa não é pesquisável. Registe antes da transição um caso de exceção real. Pergunte: Como detetou o problema? Que regra não se aplica aqui? A quem perguntou? Onde está a prova? Peça ao especialista para verificar o registo antes do arquivamento.

[Descarregar pacote de exercícios · doze PDFs fictícios em quatro pastas](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/Company-Brain-12-pt.zip)

Abra a pasta de transferências. No Windows, faça cliques com o botão direito no ficheiro ZIP e escolha «Extrair tudo»; no Mac, faça dois cliques sobre ele. Para a primeira tentativa bastam os três PDFs da pasta 01. Não utilize processos reais de clientes no exercício.

As capturas de ecrã seguintes mostram o ambiente de teste. Os documentos e nomes são fictícios. Verifique sempre as informações no original.

## A sua primeira resposta em cinco passos

1. Abra o Company Brain e depois o chat. Inicie uma nova conversa.
2. Clique no clipe de papel. Selecione H1, H2 e H3 da pasta 01. Verifique os três nomes de ficheiro.
3. Copie a pergunta abaixo para o campo de entrada e clique na seta para enviar.

> A 8 de dezembro de 2026, o cliente comunica uma avaria da «Sete Azul» sem número de série. Que produto está em causa? Que prazo de resposta indicam o contrato e o aditamento? O que devo esclarecer antes de fazer uma promessa? Comprove cada afirmação com o nome do ficheiro.

<figure><img src="../../.gitbook/assets/cb-course-first-pt.png" alt="Abra a pergunta com os respetivos ficheiros de exemplo e verifique as localizações dos resultados."><figcaption><p>Abra a pergunta com os respetivos ficheiros de exemplo e verifique as localizações dos resultados.</p></figcaption></figure>

**4.** Abra os originais. H1 associa «Sete Azul» ao produto P7. H2 indica cinco dias úteis. H3 reduz, a partir de 1 de novembro de 2026, o prazo de resposta para o P7 a dois dias úteis, se o número de série tiver sido enviado.

**5.** A comunicação não contém número de série. Peça-o primeiro. Não prometa nenhuma data de reparação. O aditamento indica apenas o prazo até à resposta. Sem H3, a exceção não pode ser comprovada.

O teste de transferência é bem-sucedido se um substituto, sem ajuda, conseguir indicar o produto, o comprovativo, a exceção e o próximo passo. Registe o tempo necessário e as questões em aberto. Complete o registo nos pontos em que o substituto ainda teve de adivinhar.

## Do chat individual ao conhecimento de várias equipas

Uma base de conhecimento é uma coleção selecionada de documentos. Defina os limites de acordo com direitos de leitura e responsabilidades. No exemplo, os serviços e os compras precisam de acesso a documentos diferentes. Só quem pode consultar ambos realiza a verificação conjunta.

1. Crie em Bases de conhecimento uma coleção baseada em documentos «Serviço P7» para H1. Indique na descrição os termos P7 e SV-41. A responsabilidade é da chefia de serviços.
2. Crie uma segunda coleção «SV-41» para H2 e H3. Mantenha o original e o aditamento separados. Adicione por ficheiro o número de contrato, a versão e a aprovação. Os compras verificam as novas versões.
3. Só depois de escolher a indexação carregue os ficheiros na coleção respetiva. Aguarde a conclusão do processamento. Abra um novo chat. Selecione através de @ apenas Serviço P7 e faça novamente a pergunta. Falta ainda um prazo contratual comprovado.
4. Abra outro chat e selecione através de @ as duas coleções. Compare as localizações encontradas em H1, H2 e H3. Se faltar uma fonte, verifique a seleção, os direitos de leitura, o processamento e a grafia de P7. Um âmbito de pesquisa comum não funde automaticamente as coleções num único grafo.
5. Depois da mudança de pessoal, a nova chefia de serviços assume a manutenção. A cada aditamento, os compras verificam novamente a mesma pergunta-padrão. Identifique as versões substituídas e registe a partir de que data a nova regra se aplica.

## Configurar a primeira base de conhecimento

**Knowledge Base Type**

Escolha o tipo baseado em documentos para contratos, relatórios e fichas técnicas. Para pares de perguntas e respostas mantidos editorialmente, por exemplo perguntas frequentes sobre onboarding, adequa-se o tipo FAQ. O tipo define o que armazena. A estratégia de pesquisa determina como trabalhar com ela mais tarde.

**RAG Search**

O RAG procura trechos de texto relevantes para a pergunta e transmite-os ao modelo de linguagem. Utilize-o para números e formulação literal. Pergunte, por exemplo, que condição o Aditamento 2 menciona. Leia a cláusula completa com a exceção no original.

**Wiki Search**

A wiki gera páginas temáticas interligadas. Quem ainda não conhece o P7 pode passar do produto ao fornecedor e às certificações. Uma página de wiki reúne conhecimento. Para fazer uma promessa, abra a fonte ligada.

Em Avançado pode escolher ambos os métodos numa nova coleção baseada em documentos. Ative também a criação automática de páginas se os novos documentos devem completar a wiki. Faça a escolha antes do primeiro carregamento. Em coleções já preenchidas, a estratégia de indexação fica bloqueada.

<figure><img src="../../.gitbook/assets/cb-course-index-pt.png" alt="Selecionar documentos como fonte para a pesquisa e o Wiki"><figcaption><p>Selecionar documentos como fonte para a pesquisa e o Wiki</p></figcaption></figure>

**Extraction Granularity**

Comece com Padrão. Focado mantém a wiki compacta e dá prioridade aos temas principais. Uma extração abrangente inclui mais termos secundários. Experimente-a numa lista de peças com muitas variantes. Compare com base em três perguntas se as novas páginas ajudam ou trazem apenas resultados adicionais.

**Knowledge Base Description**

Descreva o conteúdo, o público-alvo, o período e os limites da coleção. A descrição ajuda na seleção. Não atribui direitos de acesso.

> P7: ficha técnica e certificados da Demo Nord. Para questões sobre obrigações de comprovativos e dados em falta.

**Wiki Extraction Focus**

Defina por que termos técnicos se deve pesquisar. Indique objetos concretos e as suas identificações.

> Fornecedores, números de produto, comprovativos, datas de validade, funções responsáveis e exceções.

**Wiki Content Instructions**

Descreva aqui a estrutura da página gerada. As regras para factos e fontes mantêm-se.

> Uma página por produto com resumo, pontos em aberto e comprovativos. Separe dados técnicos, compromissos contratuais e experiências.

<figure><img src="../../.gitbook/assets/cb-course-focus-pt.png" alt="Três campos separados para estrutura da página, foco de extração e descrição"><figcaption><p>Três campos separados para estrutura da página, foco de extração e descrição</p></figcaption></figure>

## Para que uma exceção seja encontrada em conjunto com a sua regra

**Document kind**

O tipo de documento é uma predefinição para a divisão do texto. Não cria um novo tipo de comprovativo DocBits nem campos de exportação. Comece com Padrão em documentos mistos. Para cartas digitalizadas, verifique primeiro o texto reconhecido. Para manuais, teste relatórios longos; para listas de preços, tabelas; e para cláusulas, contratos. Valores individuais podem ser ajustados.

**Chunking Strategy**

Automático escolhe uma divisão por documento. Em capítulos de contrato numerados, teste os títulos; em relatórios claramente estruturados, a estrutura; e em texto corrido sem secções, o comprimento. Abra a pré-visualização. Pesquise «dois dias úteis». A condição relativa ao número de série ainda está visível?

<figure><img src="../../.gitbook/assets/cb-course-chunks-pt.png" alt="Tipo de documento, divisão e sobreposição no editor"><figcaption><p>Tipo de documento, divisão e sobreposição no editor</p></figcaption></figure>

Se faltar o fim da frase, aumente a título de tentativa a sobreposição ou teste secções de nível superior e inferior. Secções pequenas ajudam a encontrar; a secção circundante mais ampla fornece o contexto. Altere sempre apenas um valor e compare a mesma pergunta antes e depois do processamento.

## Quando compensam as definições avançadas?

<figure><img src="../../.gitbook/assets/cb-course-advanced-pt.png" alt="Opções para perguntas, etiquetas e a descrição"><figcaption><p>Opções para perguntas, etiquetas e a descrição</p></figcaption></figure>

**AI Question Generation**

O modelo gera possíveis perguntas para cada secção. Teste isso quando os clientes usam palavras diferentes do manual. O processamento demora mais. Verifique com e sem esta opção se a pergunta «Quando se manifesta o serviço?» encontra a cláusula sobre o prazo de resposta.

**Automatic Tagging**

Crie primeiro etiquetas como Contrato, Aditamento e Serviço. Após o processamento, o modelo seleciona etiquetas existentes adequadas. Não são criadas nem eliminadas etiquetas. Ocorre uma chamada adicional ao modelo. Verifique amostras.

**Auto-generate knowledge base description**

Para stocks que mudam com frequência, a descrição a partir de perfis de documentos pode ser atualizada quando os ficheiros são adicionados, removidos ou re-sumarizados. A agregação não requer modelo. Só há uma pequena chamada ao modelo se o resultado global se alterar.

**Table Metadata Instructions**

Em ficheiros CSV ou Excel, descreva o significado das colunas, das unidades e das células vazias. Estas informações ajudam na sumarização e na pesquisa. Exemplo de uma visão geral de serviço:

> Uma linha corresponde a uma comunicação. ID é o número do processo, SN o número de série. O prazo de resposta está indicado em dias úteis. Uma data de conclusão vazia significa em aberto. Números com zeros à esquerda são identificações.

## Extrair informações e ligações próprias

Comece pelo resultado desejado. Para SV-41 precisa de produto, versão do contrato, prazo de resposta, condição e fonte. Para uma lista pontual, utilize a pergunta seguinte. Uma resposta no chat não cria campos permanentes no processamento de faturas.

> Cria a partir de H2 e H3 uma linha por regra com produto, data de validade, prazo de resposta, condição e ficheiro. Distingue a regra geral e a exceção. Escreva «em aberto» quando faltarem dados. Não deduzas nenhum prazo de reparação.

Para perguntas recorrentes sobre relações, a administração tem de ativar o grafo de conhecimento para a organização. Depois abra as definições da base de conhecimento de exercício, amplie as opções e abra o grafo de conhecimento. Ative a extração de entidades e relações apenas para a coleção escolhida.

Introduza como instrução de extração os objetos necessários. No exemplo, são fornecedor, produto e certificado com identificação. Introduza separadamente os tipos de relação «fornece» e «requer» e selecione cada sugestão. Insira este texto de teste e inicie a extração.

> A bomba P7 da Demo Nord exige dois comprovativos: o certificado de ensaio Z17 e o comprovativo de material Z18.

Compare a lista de relações com o texto. Corretas são três linhas: Demo Nord fornece P7. P7 requer Z17. P7 requer Z18. Verifique a direção. O teste mostra a extração a partir do texto de exemplo. Para documentos existentes, planeie com a pessoa responsável uma reconstrução oferecida do índice. Verifique antes o esforço e o âmbito.

O separador Grafo, ao lado da wiki, mostra referências entre páginas de wiki. A lista de relações do grafo de conhecimento contém afirmações de negócio extraídas de textos. Uma ligação entre duas páginas ainda não prova nenhuma obrigação de fornecimento.

## Da ficha técnica à lista de verificação semanal

A compradora conhece de cor os comprovativos do P7. A sua substituta deve conseguir efetuar a mesma verificação na segunda-feira. Neste exercício, três documentos dão origem primeiro a uma resposta fundamentada e depois a uma lista de verificação reutilizável.

Abra a pasta 02 do pacote de exercícios. Anexe o P7, o Z17 e o Z18 a uma nova conversa. Faça esta pergunta e leia depois os dois comprovativos originais.

> Que comprovativos são necessários para a P7 em maio de 2027? Use apenas os três PDF. Indique em duas linhas, para cada um, a fonte, a data de validade ou a sua ausência e a próxima questão a colocar.

O Z17 ainda é válido em 1 de abril de 2027. Para maio é necessário um comprovativo renovado. O Z18 não indica qualquer período. Faça confirmar a validade. A ausência de um valor não prova a expiração.

Crie uma nova base de conhecimento baseada em documentos para a repetição do P7. Selecione RAG e Wiki em conjunto. Ative a criação automática de páginas. Guarde a coleção. Adicione os três PDFs através do botão para adicionar documentos e confirme o processamento.

Aguarde até que os documentos sejam processados. O Wiki pode ainda estar em curso, embora a conversa já encontre resultados. Abra o Wiki, procure P7 e abra a página com os comprovativos necessários. Verifique a ficha técnica nas fontes. As designações e o idioma das páginas geradas podem diferir do seu exemplo.

<figure><img src="../../.gitbook/assets/cb-course-wiki-pt.png" alt="Da página temática para a ficha técnica do P7"><figcaption><p>Da página temática para a ficha técnica do P7</p></figcaption></figure>

Mude para o grafo ao lado do Wiki. Passe o rato sobre Demo Nord. Que páginas estão ligadas? Abra a página do P7 e verifique a fonte associada antes de tirar uma conclusão.

<figure><img src="../../.gitbook/assets/cb-course-map-pt.png" alt="Ligações entre as páginas do Wiki de exercícios"><figcaption><p>Ligações entre as páginas do Wiki de exercícios</p></figcaption></figure>

## Transferir a verificação para um agente

Abra Agentes e crie um agente próprio. Selecione o modo de pesquisa aprofundada e o tipo híbrido com Wiki e RAG. Chame-lhe P7 Check. Complete as instruções fornecidas com esta tarefa de verificação.

> Verifique na base de conhecimento escolhida que comprovativos a ficha técnica P7 exige. Indique por comprovativo a fonte, a validade e o próximo passo. Distinga dados em falta de comprovativos caducados. Apenas leitura.

No agente, mude para a base de conhecimento. Selecione exclusivamente a coleção de exercícios do P7. Verifique as ferramentas de leitura e guarde. Para esta verificação não precisa de acesso de escrita nem de serviços externos.

<figure><img src="../../.gitbook/assets/cb-course-agent-pt.png" alt="Apenas a base de conhecimento de exercícios está selecionada"><figcaption><p>Apenas a base de conhecimento de exercícios está selecionada</p></figcaption></figure>

Abra uma nova conversa. Selecione P7 Check através do botão sob o campo de entrada. Faça a pergunta do exercício sem anexos. Verifique o Z17 e o Z18 com base nas fontes. Se faltar um comprovativo, verifique primeiro o acesso do agente e o estado do processamento.

## Testar uma tarefa recorrente

Abra Automatizações, crie uma nova tarefa e selecione a configuração manual. Indique um nome. Nomeie o agente diretamente no texto da tarefa. Para o exercício, o mês permanece fixo, para que possa comparar os resultados.

> Crie uma lista de pontos em aberto para maio de 2027. Encarregue o P7 Check. Leia P7, Z17 e Z18. Indique por comprovativo fonte, data e questão a colocar. Marque como em aberto uma data em falta. Sem decisão de autorização, sem alterações, sem envio.

<figure><img src="../../.gitbook/assets/cb-course-task-pt.png" alt="Testar uma tarefa recorrente"><figcaption><p>Testar uma tarefa recorrente</p></figcaption></figure>

Selecione no calendário semanal, segunda-feira, 09:00, e o fuso horário da equipa. Verifique a pré-visualização. Em execução, selecione apenas acesso de leitura e uma nova conversa por execução.

<figure><img src="../../.gitbook/assets/cb-course-plan-pt.png" alt="Calendário semanal com pré-visualização das próximas execuções"><figcaption><p>Calendário semanal com pré-visualização das próximas execuções</p></figcaption></figure>

Guarde a tarefa. Um novo calendário pode ficar ativo de imediato. Abra a tarefa e suspenda o calendário para o teste. Utilize o botão para execução imediata e confirme a execução manual. Depois abra a entrada no histórico e leia a conversa.

No primeiro teste, o assistente deveria avaliar a validade na conclusão. Esta execução falhou devido à data em falta do Z18. No segundo teste, a tarefa consistia em criar uma lista de questões em aberto. A execução foi bem-sucedida. Assim, a lista está criada e a validade do Z18 permanece em aberto.

Antes da utilização em produção, substitua o mês do exercício por um período móvel, por exemplo os próximos 30 dias. Verifique os direitos de leitura, as notificações e a responsabilidade por esclarecimentos. Ative o calendário apenas depois de controlar o resultado da execução manual.

## Comparar fatura e encomenda

Inicie uma nova conversa. Anexe os três PDFs da pasta 03. Compare primeiro a quantidade e depois o preço por unidade.

> Compare os três PDF. Que desvio existe entre contrato, encomenda e fatura para a D7? Indique quantidade, preço e total líquido numa tabela curta com a fonte.

<figure><img src="../../.gitbook/assets/cb-course-bill-pt.png" alt="Abra a pergunta com os respetivos ficheiros de exemplo e verifique as localizações dos resultados."><figcaption><p>Abra a pergunta com os respetivos ficheiros de exemplo e verifique as localizações dos resultados.</p></figcaption></figure>

20 unidades a 48 euros custam 960 euros. A fatura indica 52 euros por unidade e, portanto, 1 040 euros. Verifique antes da aprovação se foi autorizada uma alteração de preço de quatro euros por unidade. Nenhum dos três ficheiros comprova uma alteração.

## Onde o primeiro exercício compensa fora da contabilidade

* Recursos humanos e substituições · Assegure registos de transferência, descrições de funções e casos de exceção anonimizados. Peça ao substituto que resolva um caso raro e comprove o interlocutor responsável. Os processos de pessoal confidenciais permanecem separados.

* Manutenção · Ligue registos de avarias, relatórios de serviço e listas de peças sob o número de série. Que peça foi realmente utilizada na última avaria comparável? Verifique a variante do modelo antes da encomenda.

* Vendas · Compare a proposta, a ata de reunião, a descrição dos serviços e o aditamento assinado. Que prestação especial foi apenas discutida? Marque as promessas em aberto antes da conversa com o cliente.

* Construção e gestão de projetos · Compare o diário de obra, a revisão do plano, a ordem de alteração e a ata de receção. Que alteração afeta a peça B7? Registe lado a lado a ordem e a versão executada.

* Qualidade · Ligue relatórios de inspeção, reclamações, registos de medidas e comprovativos de fornecedores por artigo e lote. Que medida foi acordada e onde falta a comprovação da sua eficácia?

* TI e suporte · Reúna relatórios de avarias aprovados, notas de versão e manuais de operação. Pergunte pela última solução documentada para a mesma versão. Remova dados de acesso antes do arquivamento.

* Gabinete de advogados · Separe os processos por mandato e por autorização. Compare a peça processual, a proposta da parte contrária e a nota interna. O que é que efetivamente chegou, o que foi apenas discutido internamente?

Estes são fluxos de trabalho possíveis. Verifique antes do carregamento o formato, a legibilidade, a aprovação e o acesso. Uma conversa só se torna uma fonte utilizável através de um registo verificado. Para planos e fotografias precisa de uma descrição legível, se a informação decisiva não estiver em texto.

[Escritório de advogados e verificação de contratos](industry-templates/legal-and-contracts.md)

As quatro pastas contêm cada uma três ficheiros PDF. O exercício com o contrato de serviços é uma sugestão para reproduzir. As duas execuções de automatização foram iniciadas manualmente com os originais em alemão.

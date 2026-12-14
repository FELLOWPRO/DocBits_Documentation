# Atendimento ao cliente · Renovação de contrato

**Que compromissos da última conversa estão ainda em aberto?**

**Responsável** · Responsáveis de cliente

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Registo da conversa, contrato, adenda, relatório de prestação

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Identificação do cliente e prestação

**Como deteta se o novo método de trabalho é útil?** · Compromissos com estado não esclarecido

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-flow.png" alt="Decorrer · Atendimento ao cliente · Renovação de contrato"><figcaption><p>Decorrer · Atendimento ao cliente · Renovação de contrato</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB12-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB12-01.pdf | Registo de conversa K1 |
| CB12-02.pdf | Adenda K2 |
| CB12-03.pdf | Comprovativo de prestação K3 |
| CB12-04.xlsx | Registo de clientes |
| CB12-05.docx | Contrato-quadro |
| CB12-06.csv | Descrição do serviço |
| CB12-07.pdf | Lista de envio |
| CB12-08.png | Preparação de conversa |
| CB12-09.md | Alteração interna |
| CB12-10.docx | Nota de transmissão |
| CB12-11.pdf | Rascunho comercial não verificado |
| CB12-12.pdf | Pedido pendente |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que compromissos da última conversa estão ainda em aberto? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-files.png" alt="Início rápido no chat · Que compromissos da última conversa estão ainda em aberto?"><figcaption><p>Início rápido no chat · Que compromissos da última conversa estão ainda em aberto?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB12 · Atendimento ao cliente** · Ficheiros 01 a 10

**CB12 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-kb.png" alt="CB12 · Atendimento ao cliente"><figcaption><p>CB12 · Atendimento ao cliente</p></figcaption></figure>

Antes do primeiro carregamento, selecione RAG Search e Wiki Search. Ative a criação automática de páginas, se disponível. Aplique os seguintes definições. Guarde ambas as coleções e carregue os ficheiros separadamente. Aguarde até a conclusão do processamento.

## 5. Pesquisa e divisão

| Pesquisa e divisão | Regra de verificação |
| --- | --- |
| Knowledge Base Type, RAG Search e Wiki Search | Utilize documentos como fonte. O RAG pesquisa excertos de texto para a sua pergunta. O Wiki resume temas em páginas interligadas. Verifique no original que afirmação se aplica. |
| Extraction Granularity e Document kind | Comece com Standard para os documentos mistos. Teste uma extração Wiki mais abrangente se faltarem variantes. Verifique nas tabelas as colunas e nas digitalizações o texto reconhecido. |
| Chunking Strategy | Comece com a divisão automática. Verifique no pré-visualizar se a identificação e a condição estão juntas. Se faltar a ligação, teste uma divisão por títulos e mais sobreposição. |
| AI Question Generation | Comece sem esta opção. Teste-a com termos de pesquisa divergentes e as mesmas perguntas. Ela prolonga o processamento. |
| Automatic Tagging | Crie primeiro as etiquetas necessárias. A automática seleciona entre etiquetas existentes e requer mais uma chamada ao modelo. Verifique a seleção num rascunho. |
| Auto-generate knowledge base description | Deixe a opção desativada para o teste. A descrição própria define os limites da coleção. Durante alterações em curso, pode comparar a descrição automática com os perfis dos documentos. |
| Table Metadata Instructions | Uma linha designa um processo. As identificações são texto. Valores vazios são desconhecidos. Comparar apenas em caso de referência idêntica e mesma unidade. |

**Knowledge Base Description** · CB12 · Atendimento ao cliente · Renovação de contrato. Que compromissos da última conversa estão ainda em aberto? Identificação do caso · Identificação do cliente e prestação.

**Wiki Extraction Focus** · Que compromissos da última conversa estão ainda em aberto? Separe pedido do cliente, compromisso assinado e entrega efetiva. Que relatórios faltam como comprovativo?

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-wiki.png" alt="Wiki Extraction Focus · Identificação do cliente e prestação"><figcaption><p>Wiki Extraction Focus · Identificação do cliente e prestação</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que compromissos da última conversa estão ainda em aberto?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**K4 → recebe segundo aditivo → relatórios semanais**

```text
O cliente K4 deseja suporte diário. O gestor de conta aceitou o pedido para verificação.
Para K4 foram confirmados por escrito relatórios semanais. Quanto ao suporte diário, esta adenda não contém qualquer compromisso.
Do mês anterior está disponível um relatório mensal. Relatórios semanais individuais não estão anexados.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Identificação do cliente e prestação.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-extract.png" alt="Extrair informações próprias · Identificação do cliente e prestação"><figcaption><p>Extrair informações próprias · Identificação do cliente e prestação</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB12 A · Fonte de dados

```text
CB12 A · Renovação de contrato
Distinga pedido do cliente, afirmação verbal e compromisso confirmado por escrito.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB12 · Atendimento ao cliente
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-A.png" alt="CB12 A · Fonte de dados · Atendimento ao cliente"><figcaption><p>CB12 A · Fonte de dados · Atendimento ao cliente</p></figcaption></figure>

### CB12 B · Regra de verificação

```text
CB12 B · Renovação de contrato
Verifique a que compromissos escritos existe comprovação de prestação.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB12 · Atendimento ao cliente
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-B.png" alt="CB12 B · Regra de verificação · Atendimento ao cliente"><figcaption><p>CB12 B · Regra de verificação · Atendimento ao cliente</p></figcaption></figure>

### CB12 C · Contra-verificação

```text
CB12 C · Renovação de contrato
Separe pedido do cliente, compromisso assinado e entrega efetiva. Que relatórios faltam como comprovativo? Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB12 · Atendimento ao cliente   @CB12 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-C.png" alt="CB12 C · Contra-verificação · Atendimento ao cliente"><figcaption><p>CB12 C · Contra-verificação · Atendimento ao cliente</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que compromissos da última conversa estão ainda em aberto?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Cliente K4. O registo K1 indica o desejo de suporte diário. A adenda K2 confirma relatórios semanais. A comprovação K3 contém apenas o relatório mensal.
Agente A · Distinga pedido do cliente, afirmação verbal e compromisso confirmado por escrito.
Agente B · Verifique a que compromissos escritos existe comprovação de prestação.
Aguarde por ambos. Combine os resultados através de Identificação do cliente e prestação. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-12.png" alt="No chat antes do envio · Renovação de contrato"><figcaption><p>No chat antes do envio · Renovação de contrato</p></figcaption></figure>

### CB12 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB12 D · Renovação de contrato
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Identificação do cliente e prestação. CB12 A, CB12 B, CB12 C. Que compromissos da última conversa estão ainda em aberto?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB12 · Atendimento ao cliente   @CB12 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-D.png" alt="Agente principal · Identificação do cliente e prestação"><figcaption><p>Agente principal · Identificação do cliente e prestação</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB12 D · Compare por aditivo contratual os relatórios devidos com os comprovativos de prestação existentes. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB12-task.png" alt="Verificação recorrente · Atendimento ao cliente"><figcaption><p>Verificação recorrente · Atendimento ao cliente</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Que desejo o cliente expressou? | CB12-01.pdf · O cliente K4 deseja suporte diário. O gestor de conta aceitou o pedido para verificação. |
| 2. Que prestação foi confirmada por escrito? | CB12-02.pdf · Para K4 foram confirmados por escrito relatórios semanais. Quanto ao suporte diário, esta adenda não contém qualquer compromisso. |
| 3. Que tipo de relatório está disponível como comprovativo? | CB12-03.pdf · Do mês anterior está disponível um relatório mensal. Relatórios semanais individuais não estão anexados. |
| 4. Quando está planeada a próxima reunião? | CB12-04.xlsx · K4 é atendido pela equipe Norte. A próxima reunião contratual realiza-se em julho. |
| 5. Que documentos complementam o âmbito da prestação? | CB12-05.docx · O âmbito da prestação é complementado por adendas confirmadas. O contacto de referência é o atendimento ao cliente. |
| 6. O que contém o relatório semanal? | CB12-06.csv · O relatório semanal contém os pedidos pendentes e o estado de tratamento. O resumo mensal sintetiza os números. |
| 7. Que canal está registado para o relatório mensal? | CB12-07.pdf · Na lista está registado um relatório mensal para K4. O canal de envio é o portal do cliente. |
| 8. O que é tratado separadamente? | CB12-08.png · O atendimento ao cliente recolhe comprovativos das prestações acordadas. Novos desejos são tratados separadamente. |
| 9. Quando assume o substituto? | CB12-09.md · A partir de julho, outro colaborador assume o atendimento ao cliente. O substituto recebe os documentos contratuais aprovados. |
| 10. O que o substituto deve verificar antes de um compromisso? | CB12-10.docx · Na conversa foi discutido o suporte diário como possibilidade. Antes de um compromisso, verificar o âmbito confirmado. |
| 11. Quando foi prometido suporte diário por escrito? | Não comprovado nos documentos do exercício. |
| 12. Quando o último relatório semanal foi recebido pelo cliente? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB12-02.pdf · Adenda K2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB12-11.pdf · Rascunho comercial não verificado · O suporte diário já está acordado. O rascunho baseia-se exclusivamente na conversa K1.

**Desvio ou comprovativo em falta** · CB12-12.pdf · Pedido pendente · Que sejam enviados os relatórios semanais individuais e os comprovativos de envio. Os documentos ainda não estão disponíveis.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Cliente K4. O registo K1 indica o desejo de suporte diário. A adenda K2 confirma relatórios semanais. A comprovação K3 contém apenas o relatório mensal.

O gestor de cliente pergunta pelos relatórios semanais. Para o suporte diário existe aqui apenas um desejo.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Responsáveis de cliente

**Identificação do caso** · Identificação do cliente e prestação

**Como deteta se o novo método de trabalho é útil?** · Compromissos com estado não esclarecido

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

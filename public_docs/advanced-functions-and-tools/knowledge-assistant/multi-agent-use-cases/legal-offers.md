# Escritório de advogados · Preparar um acordo

**Que valores foram efetivamente oferecidos?**

**Responsável** · Advogada ou advogado responsável

Utilize para o escritório exclusivamente o processo fictício L7. Mantenha ambas as coleções internas e restrinja o acesso à equipa responsável. Separe antes de qualquer resposta externa as notas internas e limites de negociação da correspondência.

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Carta do advogado, minuta e nota interna do mesmo processo

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Referência do processo e estado do documento

**Como deteta se o novo método de trabalho é útil?** · Minutas classificadas incorretamente como oferta

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-flow.png" alt="Decorrer · Escritório de advogados · Preparar um acordo"><figcaption><p>Decorrer · Escritório de advogados · Preparar um acordo</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB05-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB05-01.pdf | Escrito L1 |
| CB05-02.pdf | Rascunho L2 |
| CB05-03.pdf | Nota interna L3 |
| CB05-04.xlsx | Registo de processos |
| CB05-05.docx | Encomenda de mandato |
| CB05-06.csv | Demonstração do crédito |
| CB05-07.pdf | Correspondência recebida |
| CB05-08.png | Índice de documentos |
| CB05-09.md | Ata de reunião |
| CB05-10.docx | Nota de transmissão |
| CB05-11.pdf | Resumo desatualizado |
| CB05-12.pdf | Pedido pendente |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que valores foram efetivamente oferecidos? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-files.png" alt="Início rápido no chat · Que valores foram efetivamente oferecidos?"><figcaption><p>Início rápido no chat · Que valores foram efetivamente oferecidos?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB05 · Escritório de advogados** · Ficheiros 01 a 10

**CB05 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-kb.png" alt="CB05 · Escritório de advogados"><figcaption><p>CB05 · Escritório de advogados</p></figcaption></figure>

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

**Knowledge Base Description** · CB05 · Escritório de advogados · Preparar um acordo. Que valores foram efetivamente oferecidos? Identificação do caso · Referência do processo e estado do documento.

**Wiki Extraction Focus** · Que valores foram efetivamente oferecidos? Trabalhe exclusivamente no processo interno de exercícios L7. Verifique remetente, envio e reserva. Nunca divulgue valores internos numa comunicação externa.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-wiki.png" alt="Wiki Extraction Focus · Referência do processo e estado do documento"><figcaption><p>Wiki Extraction Focus · Referência do processo e estado do documento</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que valores foram efetivamente oferecidos?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**L1 → pertence a → L7**

```text
Processo L7 de 12 de maio. A parte contrária propõe 8200 EUR. A proposta está sujeita à aprovação da direção da outra parte.
Processo L7. Rascunho de uma resposta sobre 9000 EUR. O ficheiro encontra-se na pasta de rascunhos. Nenhuma expedição foi efetuada.
Processo L7. O limite interno de negociação é de 9500 EUR. Apenas para o gabinete responsável. Sem transmissão à parte contrária.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Referência do processo e estado do documento.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-extract.png" alt="Extrair informações próprias · Referência do processo e estado do documento"><figcaption><p>Extrair informações próprias · Referência do processo e estado do documento</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB05 A · Fonte de dados

```text
CB05 A · Preparar um acordo
Liste apenas afirmações da parte contrária com valor, reserva, data e local da passagem.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB05 · Escritório de advogados
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-A.png" alt="CB05 A · Fonte de dados · Escritório de advogados"><figcaption><p>CB05 A · Fonte de dados · Escritório de advogados</p></figcaption></figure>

### CB05 B · Regra de verificação

```text
CB05 B · Preparar um acordo
Associe cada valor a uma fonte. Separe quadro interno, minuta e carta recebida.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB05 · Escritório de advogados
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-B.png" alt="CB05 B · Regra de verificação · Escritório de advogados"><figcaption><p>CB05 B · Regra de verificação · Escritório de advogados</p></figcaption></figure>

### CB05 C · Contra-verificação

```text
CB05 C · Preparar um acordo
Trabalhe exclusivamente no processo interno de exercícios L7. Verifique remetente, envio e reserva. Nunca divulgue valores internos numa comunicação externa. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB05 · Escritório de advogados   @CB05 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-C.png" alt="CB05 C · Contra-verificação · Escritório de advogados"><figcaption><p>CB05 C · Contra-verificação · Escritório de advogados</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que valores foram efetivamente oferecidos?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Processo L7 de 12 de maio. A carta L1 oferece 8200 EUR sob reserva de aceitação. A minuta L2 indica 9000 EUR. A nota interna L3 indica 9500 EUR.
Agente A · Liste apenas afirmações da parte contrária com valor, reserva, data e local da passagem.
Agente B · Associe cada valor a uma fonte. Separe quadro interno, minuta e carta recebida.
Aguarde por ambos. Combine os resultados através de Referência do processo e estado do documento. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-5.png" alt="No chat antes do envio · Preparar um acordo"><figcaption><p>No chat antes do envio · Preparar um acordo</p></figcaption></figure>

### CB05 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB05 D · Preparar um acordo
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Referência do processo e estado do documento. CB05 A, CB05 B, CB05 C. Que valores foram efetivamente oferecidos?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB05 · Escritório de advogados   @CB05 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-D.png" alt="Agente principal · Referência do processo e estado do documento"><figcaption><p>Agente principal · Referência do processo e estado do documento</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB05 D · Compare internamente novas comunicações em L7 com os rascunhos. Peça confirmações em falta. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB05-task.png" alt="Verificação recorrente · Escritório de advogados"><figcaption><p>Verificação recorrente · Escritório de advogados</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Que montante consta do escrito recebido? | CB05-01.pdf · Processo L7 de 12 de maio. A parte contrária propõe 8200 EUR. A proposta está sujeita à aprovação da direção da outra parte. |
| 2. Que montante consta apenas do rascunho de resposta? | CB05-02.pdf · Processo L7. Rascunho de uma resposta sobre 9000 EUR. O ficheiro encontra-se na pasta de rascunhos. Nenhuma expedição foi efetuada. |
| 3. Que valor é destinado exclusivamente à discussão interna? | CB05-03.pdf · Processo L7. O limite interno de negociação é de 9500 EUR. Apenas para o gabinete responsável. Sem transmissão à parte contrária. |
| 4. Que equipa trata o L7? | CB05-04.xlsx · O assunto L7 diz respeito à faturação de uma prestação de planeamento. A equipa competente é a Equipa Oeste. |
| 5. O que abrange a preparação? | CB05-05.docx · O gabinete deve organizar a correspondência e preparar questões. A aceitação será tratada separadamente. |
| 6. Qual é o montante original do crédito? | CB05-06.csv · A cliente reclamou 12000 EUR pela prestação de planeamento. O crédito deve ser registado separadamente das propostas de acordo. |
| 7. Quando foi recebido o L1? | CB05-07.pdf · Em 12 de maio foi recebido o escrito L1. Não contém confirmação de aprovação separada. |
| 8. Em que área se encontra o L3? | CB05-08.png · O L1 está na entrada. O L2 está em Rascunhos. O L3 está na área protegida do tratamento do processo. |
| 9. Que questão tem prioridade? | CB05-09.md · Na próxima reunião deve ser esclarecida a ressalva do L1. A gestão de processos deve verificar a receção de uma confirmação. |
| 10. Que arquivo serve para verificação cruzada? | CB05-10.docx · Os montantes na pasta de rascunhos são frequentemente confundidos com propostas. Por favor, verificar sempre com a correspondência recebida. |
| 11. Em que dia foi expedido o L2? | CB05-02.pdf · Processo L7. Rascunho de uma resposta sobre 9000 EUR. O ficheiro encontra-se na pasta de rascunhos. Nenhuma expedição foi efetuada. Não comprovado nos documentos do exercício. |
| 12. Quem confirmou a aprovação da parte contrária? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB05-01.pdf · Escrito L1

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB05-11.pdf · Resumo desatualizado · O resumo antigo indica 9000 EUR como proposta recebida. Esta atribuição foi retirada de um nome de ficheiro e não foi verificada.

**Desvio ou comprovativo em falta** · CB05-12.pdf · Pedido pendente · Existe a aprovação da direção da parte contrária? No processo não se encontra qualquer resposta.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Processo L7 de 12 de maio. A carta L1 oferece 8200 EUR sob reserva de aceitação. A minuta L2 indica 9000 EUR. A nota interna L3 indica 9500 EUR.

Apenas 8200 EUR provêm da carta da parte contrária. O escritório verifica a reserva e mantém o limite interno fora da resposta.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Advogada ou advogado responsável

**Identificação do caso** · Referência do processo e estado do documento

**Como deteta se o novo método de trabalho é útil?** · Minutas classificadas incorretamente como oferta

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

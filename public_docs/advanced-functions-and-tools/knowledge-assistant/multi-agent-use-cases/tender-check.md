# Vendas · Concurso público

**Que posição ainda não podemos oferecer de forma vinculativa?**

**Responsável** · Direção de vendas

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Mapa de medições, fichas de produto, adendas

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Posição e unidade

**Como deteta se o novo método de trabalho é útil?** · Requisitos em aberto antes da entrega da proposta

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-flow.png" alt="Decorrer · Vendas · Concurso público"><figcaption><p>Decorrer · Vendas · Concurso público</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB03-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB03-01.pdf | Caderno de encargos T1 |
| CB03-02.pdf | Ficha de dados do produto T2 |
| CB03-03.pdf | Adenda T3 |
| CB03-04.xlsx | Lista de posições |
| CB03-05.docx | Condições de participação |
| CB03-06.csv | Cálculo de custos |
| CB03-07.pdf | Pedido à técnica |
| CB03-08.png | Lista de verificação |
| CB03-09.md | Planeamento de prazos |
| CB03-10.docx | Nota de reunião |
| CB03-11.pdf | Rascunho de proposta |
| CB03-12.pdf | Questão em aberto dos concorrentes |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que posição ainda não podemos oferecer de forma vinculativa? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-files.png" alt="Início rápido no chat · Que posição ainda não podemos oferecer de forma vinculativa?"><figcaption><p>Início rápido no chat · Que posição ainda não podemos oferecer de forma vinculativa?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB03 · Vendas** · Ficheiros 01 a 10

**CB03 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-kb.png" alt="CB03 · Vendas"><figcaption><p>CB03 · Vendas</p></figcaption></figure>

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

**Knowledge Base Description** · CB03 · Vendas · Concurso público. Que posição ainda não podemos oferecer de forma vinculativa? Identificação do caso · Posição e unidade.

**Wiki Extraction Focus** · Que posição ainda não podemos oferecer de forma vinculativa? Calcule a distância em relação ao requisito. Indique qual alteração afeta o limite de desempenho.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-wiki.png" alt="Wiki Extraction Focus · Posição e unidade"><figcaption><p>Wiki Extraction Focus · Posição e unidade</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que posição ainda não podemos oferecer de forma vinculativa?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**V5 → atinge → 55 l/min**

```text
A posição 14 exige no mínimo 60 litros por minuto. O valor tem de ser comprovado para o tipo de equipamento oferecido.
O modelo V5 atinge 55 litros por minuto no ponto de funcionamento exigido. Para valores superiores não existe medição.
A cor dos equipamentos muda de cinzento para azul. Todos os restantes requisitos de T1 mantêm-se.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Posição e unidade.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-extract.png" alt="Extrair informações próprias · Posição e unidade"><figcaption><p>Extrair informações próprias · Posição e unidade</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB03 A · Fonte de dados

```text
CB03 A · Concurso público
Extraia todos os requisitos obrigatórios com número de posição e unidade.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB03 · Vendas
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-A.png" alt="CB03 A · Fonte de dados · Vendas"><figcaption><p>CB03 A · Fonte de dados · Vendas</p></figcaption></figure>

### CB03 B · Regra de verificação

```text
CB03 B · Concurso público
Procure nas fichas de produto aprovadas o valor comprovado e a unidade.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB03 · Vendas
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-B.png" alt="CB03 B · Regra de verificação · Vendas"><figcaption><p>CB03 B · Regra de verificação · Vendas</p></figcaption></figure>

### CB03 C · Contra-verificação

```text
CB03 C · Concurso público
Calcule a distância em relação ao requisito. Indique qual alteração afeta o limite de desempenho. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB03 · Vendas   @CB03 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-C.png" alt="CB03 C · Contra-verificação · Vendas"><figcaption><p>CB03 C · Contra-verificação · Vendas</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que posição ainda não podemos oferecer de forma vinculativa?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A posição 14 exige segundo T1 pelo menos 60 litros por minuto. A ficha técnica T2 comprova 55 litros por minuto. A adenda T3 altera apenas a cor.
Agente A · Extraia todos os requisitos obrigatórios com número de posição e unidade.
Agente B · Procure nas fichas de produto aprovadas o valor comprovado e a unidade.
Aguarde por ambos. Combine os resultados através de Posição e unidade. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-3.png" alt="No chat antes do envio · Concurso público"><figcaption><p>No chat antes do envio · Concurso público</p></figcaption></figure>

### CB03 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB03 D · Concurso público
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Posição e unidade. CB03 A, CB03 B, CB03 C. Que posição ainda não podemos oferecer de forma vinculativa?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB03 · Vendas   @CB03 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-D.png" alt="Agente principal · Posição e unidade"><figcaption><p>Agente principal · Posição e unidade</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB03 D · Compare novos aditivos com a posição 14. Sinalize lacunas na ficha técnica. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB03-task.png" alt="Verificação recorrente · Vendas"><figcaption><p>Verificação recorrente · Vendas</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Que desempenho mínimo exige a posição 14? | CB03-01.pdf · A posição 14 exige no mínimo 60 litros por minuto. O valor tem de ser comprovado para o tipo de equipamento oferecido. |
| 2. Que desempenho está comprovado para o V5? | CB03-02.pdf · O modelo V5 atinge 55 litros por minuto no ponto de funcionamento exigido. Para valores superiores não existe medição. |
| 3. O que altera a adenda? | CB03-03.pdf · A cor dos equipamentos muda de cinzento para azul. Todos os restantes requisitos de T1 mantêm-se. |
| 4. Quantos equipamentos abrange a posição 14? | CB03-04.xlsx · A posição 14 abrange três bombas com ligação própria. O desempenho tem de ser comprovado por equipamento. |
| 5. Onde devem ser indicados os desvios? | CB03-05.docx · Desvios devem ser indicados individualmente na carta de acompanhamento. A proposta deve conter a ficha de dados. |
| 6. Que desempenho está excluído do preço? | CB03-06.csv · Para o V5 foram calculados 1200 EUR por equipamento. A montagem não está incluída. |
| 7. O que exige a comercialização antes da apresentação? | CB03-07.pdf · Pode ser oferecida uma segunda série? A comercialização necessita de um relatório de medição antes da apresentação da proposta. |
| 8. Quem verifica o caudal? | CB03-08.png · A técnica verifica o caudal. A comercialização controla a completude da proposta. |
| 9. Quando está planeada a verificação interna? | CB03-09.md · Verificação interna a 7 de junho. Entrega dos documentos a 10 de junho. |
| 10. Que alternativa está em discussão? | CB03-10.docx · Foi discutido um equipamento alternativo V6. A sua adequação ainda não foi verificada. |
| 11. Qual é o valor medido confirmado para o V6? | Não comprovado nos documentos do exercício. |
| 12. Quando é que o desvio foi aprovado pelo adjudicante? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB03-02.pdf · Ficha de dados do produto T2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB03-11.pdf · Rascunho de proposta · O V5 cumpre todos os requisitos. A afirmação baseia-se numa estimativa e ainda não foi verificada pela técnica.

**Desvio ou comprovativo em falta** · CB03-12.pdf · Questão em aberto dos concorrentes · Pode ser oferecido um ponto de funcionamento divergente? Uma resposta ainda está pendente.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

A posição 14 exige segundo T1 pelo menos 60 litros por minuto. A ficha técnica T2 comprova 55 litros por minuto. A adenda T3 altera apenas a cor.

Faltam 5 litros por minuto para a posição 14. As vendas esclarecem uma alternativa antes de prometer o desempenho.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Direção de vendas

**Identificação do caso** · Posição e unidade

**Como deteta se o novo método de trabalho é útil?** · Requisitos em aberto antes da entrega da proposta

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

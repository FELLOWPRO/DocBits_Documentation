# Imobiliário · Verificar despesas de condomínio

**Que prestação foi contabilizada duas vezes?**

**Responsável** · Gestão de imóveis

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Contrato de manutenção, relatórios do administrador, faturas

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Imóvel, período e prestação

**Como deteta se o novo método de trabalho é útil?** · Posições registadas em duplicado para reverificação

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-flow.png" alt="Decorrer · Imobiliário · Verificar despesas de condomínio"><figcaption><p>Decorrer · Imobiliário · Verificar despesas de condomínio</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB06-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB06-01.pdf | Contrato de manutenção V1 |
| CB06-02.pdf | Relatório de intervenção V2 |
| CB06-03.pdf | Fatura V3 |
| CB06-04.xlsx | Índice de imóveis |
| CB06-05.docx | Tabela de preços |
| CB06-06.csv | Descrição da prestação |
| CB06-07.pdf | Relatório do administrador |
| CB06-08.png | Lista mensal |
| CB06-09.md | Adenda |
| CB06-10.docx | Nota de transmissão |
| CB06-11.pdf | Rascunho de verificação |
| CB06-12.pdf | Pedido ao prestador de serviços |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que prestação foi contabilizada duas vezes? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-files.png" alt="Início rápido no chat · Que prestação foi contabilizada duas vezes?"><figcaption><p>Início rápido no chat · Que prestação foi contabilizada duas vezes?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB06 · Imobiliário** · Ficheiros 01 a 10

**CB06 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-kb.png" alt="CB06 · Imobiliário"><figcaption><p>CB06 · Imobiliário</p></figcaption></figure>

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

**Knowledge Base Description** · CB06 · Imobiliário · Verificar despesas de condomínio. Que prestação foi contabilizada duas vezes? Identificação do caso · Imóvel, período e prestação.

**Wiki Extraction Focus** · Que prestação foi contabilizada duas vezes? Verifique se uma segunda deslocação está documentada. Separe a anomalia de uma dupla faturagem confirmada.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-wiki.png" alt="Wiki Extraction Focus · Imóvel, período e prestação"><figcaption><p>Wiki Extraction Focus · Imóvel, período e prestação</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que prestação foi contabilizada duas vezes?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**W4 → refere-se a → Edifício B**

```text
Edifício B. A taxa fixa para a manutenção W4 inclui em março uma deslocação ao local. Intervenções adicionais requerem uma atribuição própria.
O técnico documenta em março uma visita ao Edifício B para a manutenção W4. Uma segunda deslocação não está indicada.
Edifício B, março. Para além da taxa fixa, é cobrada uma deslocação de 85 EUR relativa à W4.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Imóvel, período e prestação.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-extract.png" alt="Extrair informações próprias · Imóvel, período e prestação"><figcaption><p>Extrair informações próprias · Imóvel, período e prestação</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB06 A · Fonte de dados

```text
CB06 A · Verificar despesas de condomínio
Determine por imóvel as prestações incluídas na taxa fixa.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB06 · Imobiliário
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-A.png" alt="CB06 A · Fonte de dados · Imobiliário"><figcaption><p>CB06 A · Fonte de dados · Imobiliário</p></figcaption></figure>

### CB06 B · Regra de verificação

```text
CB06 B · Verificar despesas de condomínio
Associe prestações adicionais faturadas aos relatórios de intervenção.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB06 · Imobiliário
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-B.png" alt="CB06 B · Regra de verificação · Imobiliário"><figcaption><p>CB06 B · Regra de verificação · Imobiliário</p></figcaption></figure>

### CB06 C · Contra-verificação

```text
CB06 C · Verificar despesas de condomínio
Verifique se uma segunda deslocação está documentada. Separe a anomalia de uma dupla faturagem confirmada. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB06 · Imobiliário   @CB06 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-C.png" alt="CB06 C · Contra-verificação · Imobiliário"><figcaption><p>CB06 C · Contra-verificação · Imobiliário</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que prestação foi contabilizada duas vezes?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Edifício B em março. O contrato V1 inclui a deslocação para a manutenção W4. O relatório V2 confirma W4. A fatura V3 cobra adicionalmente 85 EUR de deslocação.
Agente A · Determine por imóvel as prestações incluídas na taxa fixa.
Agente B · Associe prestações adicionais faturadas aos relatórios de intervenção.
Aguarde por ambos. Combine os resultados através de Imóvel, período e prestação. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-6.png" alt="No chat antes do envio · Verificar despesas de condomínio"><figcaption><p>No chat antes do envio · Verificar despesas de condomínio</p></figcaption></figure>

### CB06 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB06 D · Verificar despesas de condomínio
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Imóvel, período e prestação. CB06 A, CB06 B, CB06 C. Que prestação foi contabilizada duas vezes?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB06 · Imobiliário   @CB06 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-D.png" alt="Agente principal · Imóvel, período e prestação"><figcaption><p>Agente principal · Imóvel, período e prestação</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB06 D · Verifique por objeto e mês que deslocações já estão incluídas na taxa fixa. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB06-task.png" alt="Verificação recorrente · Imobiliário"><figcaption><p>Verificação recorrente · Imobiliário</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Que deslocação está incluída na taxa fixa? | CB06-01.pdf · Edifício B. A taxa fixa para a manutenção W4 inclui em março uma deslocação ao local. Intervenções adicionais requerem uma atribuição própria. |
| 2. Quantas deslocações documenta o relatório? | CB06-02.pdf · O técnico documenta em março uma visita ao Edifício B para a manutenção W4. Uma segunda deslocação não está indicada. |
| 3. Que montante é cobrado adicionalmente? | CB06-03.pdf · Edifício B, março. Para além da taxa fixa, é cobrada uma deslocação de 85 EUR relativa à W4. |
| 4. Que identificação tem o Edifício B? | CB06-04.xlsx · O Edifício B pertence à propriedade Lindenhof. A identificação do imóvel é B04. |
| 5. Quanto custa uma deslocação encomendada separadamente? | CB06-05.docx · Uma deslocação adicional encomendada separadamente custa 85 EUR. A encomenda deve indicar o motivo. |
| 6. Como são faturadas as peças sobresselentes? | CB06-06.csv · A manutenção W4 inclui a inspeção visual e um registo no livro de instalações. Peças sobresselentes são indicadas separadamente. |
| 7. Que operação consta do relatório do administrador? | CB06-07.pdf · O administrador abriu a sala técnica ao serviço de manutenção. A visita foi registada sob W4. |
| 8. Que operação pertence ao Edifício C? | CB06-08.png · Em março estão registados W4 no Edifício B e W5 no Edifício C. As operações pertencem a imóveis diferentes. |
| 9. A partir de que mês entra em vigor a alteração? | CB06-09.md · A partir de abril aplica-se uma nova taxa fixa. Para março mantém-se o acordo anterior. |
| 10. Que três características devem ser verificadas? | CB06-10.docx · Antes de uma questão, verificar conjuntamente imóvel, mês e número de manutenção. Preços de deslocação isolados não constituem prova de faturação duplicada. |
| 11. Quem encomendou uma segunda deslocação? | Não comprovado nos documentos do exercício. |
| 12. Quando foi recebida uma nota de crédito? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB06-01.pdf · Contrato de manutenção V1

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB06-11.pdf · Rascunho de verificação · No rascunho, a deslocação para W4 foi assinalada como deslocação adicional. Não existe encomenda separada junto do rascunho.

**Desvio ou comprovativo em falta** · CB06-12.pdf · Pedido ao prestador de serviços · Por favor, atribuam a linha de deslocação a uma intervenção. Até agora não foi registada qualquer resposta.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Edifício B em março. O contrato V1 inclui a deslocação para a manutenção W4. O relatório V2 confirma W4. A fatura V3 cobra adicionalmente 85 EUR de deslocação.

A gestão pergunta ao prestador por que motivo cobrou 85 EUR pela deslocação para a manutenção W4. É preciso confirmar a duplicação antes de ajustar o valor.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Gestão de imóveis

**Identificação do caso** · Imóvel, período e prestação

**Como deteta se o novo método de trabalho é útil?** · Posições registadas em duplicado para reverificação

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

# Compras · Mudança de fornecedor

**Que componentes teríamos de reavaliar numa mudança?**

**Responsável** · Compras e direção de qualidade

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Lista de materiais, comunicação de alteração, lista de aprovações

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Artigo e revisão

**Como deteta se o novo método de trabalho é útil?** · Artigos sem comprovação correspondente

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-flow.png" alt="Decorrer · Compras · Mudança de fornecedor"><figcaption><p>Decorrer · Compras · Mudança de fornecedor</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB01-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB01-01.pdf | Lista de materiais S1 |
| CB01-02.pdf | Comunicação de alteração S2 |
| CB01-03.pdf | Lista de aprovação S3 |
| CB01-04.xlsx | Ficha de artigo |
| CB01-05.docx | Contrato-quadro |
| CB01-06.csv | Proposta de preço |
| CB01-07.pdf | Receção de mercadorias |
| CB01-08.png | Instrução de ensaio |
| CB01-09.md | Plano de fornecimentos |
| CB01-10.docx | Nota de transmissão |
| CB01-11.pdf | Pedido de esclarecimento à Südform |
| CB01-12.pdf | Rascunho não verificado |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que componentes teríamos de reavaliar numa mudança? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-files.png" alt="Início rápido no chat · Que componentes teríamos de reavaliar numa mudança?"><figcaption><p>Início rápido no chat · Que componentes teríamos de reavaliar numa mudança?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB01 · Compras** · Ficheiros 01 a 10

**CB01 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-kb.png" alt="CB01 · Compras"><figcaption><p>CB01 · Compras</p></figcaption></figure>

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

**Knowledge Base Description** · CB01 · Compras · Mudança de fornecedor. Que componentes teríamos de reavaliar numa mudança? Identificação do caso · Artigo e revisão.

**Wiki Extraction Focus** · Que componentes teríamos de reavaliar numa mudança? Pesquise uma aprovação com exatamente a mesma revisão e o mesmo fornecedor. A aprovação antiga é suficiente?

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-wiki.png" alt="Wiki Extraction Focus · Artigo e revisão"><figcaption><p>Wiki Extraction Focus · Artigo e revisão</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que componentes teríamos de reavaliar numa mudança?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**D7/B → substitui → D7/A**

```text
O grupo de montagem G4 contém a vedação D7/A. Por conjunto é prevista uma peça.
A partir do lote 41, D7/B substitui a vedação D7/A anterior em G4. O desenho permanece inalterado.
Verificado e aprovado está exclusivamente o artigo D7 na revisão A. A aprovação vale para o fornecedor anterior Nordwerk.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Artigo e revisão.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-extract.png" alt="Extrair informações próprias · Artigo e revisão"><figcaption><p>Extrair informações próprias · Artigo e revisão</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB01 A · Fonte de dados

```text
CB01 A · Mudança de fornecedor
Associe números de artigo antigos e novos. Marque associações não esclarecidas.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB01 · Compras
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-A.png" alt="CB01 A · Fonte de dados · Compras"><figcaption><p>CB01 A · Fonte de dados · Compras</p></figcaption></figure>

### CB01 B · Regra de verificação

```text
CB01 B · Mudança de fornecedor
Determine a que número de artigo e revisão se refere cada aprovação.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB01 · Compras
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-B.png" alt="CB01 B · Regra de verificação · Compras"><figcaption><p>CB01 B · Regra de verificação · Compras</p></figcaption></figure>

### CB01 C · Contra-verificação

```text
CB01 C · Mudança de fornecedor
Pesquise uma aprovação com exatamente a mesma revisão e o mesmo fornecedor. A aprovação antiga é suficiente? Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB01 · Compras   @CB01 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-C.png" alt="CB01 C · Contra-verificação · Compras"><figcaption><p>CB01 C · Contra-verificação · Compras</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que componentes teríamos de reavaliar numa mudança?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A lista de materiais S1 inclui D7/A. A alteração S2 substitui D7/A por D7/B. A aprovação S3 menciona apenas D7/A.
Agente A · Associe números de artigo antigos e novos. Marque associações não esclarecidas.
Agente B · Determine a que número de artigo e revisão se refere cada aprovação.
Aguarde por ambos. Combine os resultados através de Artigo e revisão. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-1.png" alt="No chat antes do envio · Mudança de fornecedor"><figcaption><p>No chat antes do envio · Mudança de fornecedor</p></figcaption></figure>

### CB01 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB01 D · Mudança de fornecedor
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Artigo e revisão. CB01 A, CB01 B, CB01 C. Que componentes teríamos de reavaliar numa mudança?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB01 · Compras   @CB01 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-D.png" alt="Agente principal · Artigo e revisão"><figcaption><p>Agente principal · Artigo e revisão</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB01 D · Verifique em cada nova revisão a aprovação e liste os artigos não esclarecidos. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB01-task.png" alt="Verificação recorrente · Compras"><figcaption><p>Verificação recorrente · Compras</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Qual revisão consta da lista de materiais original? | CB01-01.pdf · O grupo de montagem G4 contém a vedação D7/A. Por conjunto é prevista uma peça. |
| 2. A partir de que lote está previsto D7/B? | CB01-02.pdf · A partir do lote 41, D7/B substitui a vedação D7/A anterior em G4. O desenho permanece inalterado. |
| 3. Que revisão abrange a aprovação documentada? | CB01-03.pdf · Verificado e aprovado está exclusivamente o artigo D7 na revisão A. A aprovação vale para o fornecedor anterior Nordwerk. |
| 4. A que corresponde a letra após a barra? | CB01-04.xlsx · A vedação D7 pertence ao grupo de mercadorias 04. A letra após a barra designa a revisão. |
| 5. Quem confirma a verificação? | CB01-05.docx · O novo fornecedor Südform comunica por escrito alterações antes da primeira entrega. O controlo da qualidade confirma a verificação por revisão. |
| 6. Que quantidade mínima se aplica ao preço oferecido? | CB01-06.csv · A Südform oferece D7/B a partir de 200 peças a 46 EUR por peça. O prazo de entrega é de 15 dias úteis. |
| 7. Que estado tem a entrega de amostras? | CB01-07.pdf · Na entrega de amostras M8 chegaram cinco peças com a designação D7/B. A entrega está bloqueada. |
| 8. Que relatório exige o procedimento de laboratório? | CB01-08.png · Para cada nova revisão o laboratório de ensaios tem de elaborar um relatório de material. Uma simples comparação dimensional não é suficiente. |
| 9. Para que linha se destina o primeiro lote alterado? | CB01-09.md · O lote 41 está planeado para a linha 3. Antes da disponibilização, os aprovisionamentos verificam a nota de bloqueio. |
| 10. Que alcunha utiliza o aprovisionamento? | CB01-10.docx · Nos aprovisionamentos o artigo é frequentemente chamado anel 7. Em pedidos ao laboratório indicar sempre a revisão completa. |
| 11. Quando chegou o relatório de material solicitado? | Não comprovado nos documentos do exercício. |
| 12. Quem assinou a aprovação em série de D7/B? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB01-03.pdf · Lista de aprovação S3

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB01-11.pdf · Pedido de esclarecimento à Südform · Por favor enviem o relatório de material para D7/B. A receção de mercadorias aguarda uma confirmação por escrito.

**Desvio ou comprovativo em falta** · CB01-12.pdf · Rascunho não verificado · Proposta para o relatório mensal. Todas as variantes de D7 estão aprovadas. Este texto é um rascunho sem assinatura.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

A lista de materiais S1 inclui D7/A. A alteração S2 substitui D7/A por D7/B. A aprovação S3 menciona apenas D7/A.

Falta a aprovação para D7/B. As compras pedem esclarecimento sobre a nova revisão antes de encomendar.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Compras e direção de qualidade

**Identificação do caso** · Artigo e revisão

**Como deteta se o novo método de trabalho é útil?** · Artigos sem comprovação correspondente

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

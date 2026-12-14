# Construção · Verificar adenda

**Que prestação mudou em relação ao estado encomendado?**

**Responsável** · Direção de projeto

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Mapa de medições, ordem de alteração, diário de obra

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Encomenda e posição

**Como deteta se o novo método de trabalho é útil?** · Alterações sem encomenda associada

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-flow.png" alt="Decorrer · Construção · Verificar adenda"><figcaption><p>Decorrer · Construção · Verificar adenda</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB08-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB08-01.pdf | Mapa de medições B1 |
| CB08-02.pdf | Encomenda de alteração B2 |
| CB08-03.pdf | Diário de obra B3 |
| CB08-04.xlsx | Registo de posições |
| CB08-05.docx | Contrato de empreitada |
| CB08-06.csv | Lista de preços unitários |
| CB08-07.pdf | Folha de medição |
| CB08-08.png | Reunião de obra |
| CB08-09.md | Alteração de plano |
| CB08-10.docx | Transmissão |
| CB08-11.pdf | Faturação não verificada |
| CB08-12.pdf | Pedido de esclarecimento |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que prestação mudou em relação ao estado encomendado? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-files.png" alt="Início rápido no chat · Que prestação mudou em relação ao estado encomendado?"><figcaption><p>Início rápido no chat · Que prestação mudou em relação ao estado encomendado?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB08 · Construção** · Ficheiros 01 a 10

**CB08 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-kb.png" alt="CB08 · Construção"><figcaption><p>CB08 · Construção</p></figcaption></figure>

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

**Knowledge Base Description** · CB08 · Construção · Verificar adenda. Que prestação mudou em relação ao estado encomendado? Identificação do caso · Encomenda e posição.

**Wiki Extraction Focus** · Que prestação mudou em relação ao estado encomendado? Calcule a diferença face à última encomenda. Separe a quantidade documentada da faturação aceite.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-wiki.png" alt="Wiki Extraction Focus · Encomenda e posição"><figcaption><p>Wiki Extraction Focus · Encomenda e posição</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que prestação mudou em relação ao estado encomendado?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**B8 → abrange → posição 6**

```text
Encomenda B8, posição 6. Para a tubagem estão originalmente encomendados 40 m. A faturação é efetuada com base na medição executada.
Encomenda B8, posição 6. O comprimento acordado aumenta para um total de 45 m. Este valor substitui a quantidade indicada em B1.
A 14 de maio foram registados 48 m de tubagem executada para B8, posição 6.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Encomenda e posição.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-extract.png" alt="Extrair informações próprias · Encomenda e posição"><figcaption><p>Extrair informações próprias · Encomenda e posição</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB08 A · Fonte de dados

```text
CB08 A · Verificar adenda
Liste separadamente as quantidades originalmente encomendadas e as posições alteradas.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB08 · Construção
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-A.png" alt="CB08 A · Fonte de dados · Construção"><figcaption><p>CB08 A · Fonte de dados · Construção</p></figcaption></figure>

### CB08 B · Regra de verificação

```text
CB08 B · Verificar adenda
Procure a execução efetivamente documentada com data. Marque comprovações em falta.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB08 · Construção
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-B.png" alt="CB08 B · Regra de verificação · Construção"><figcaption><p>CB08 B · Regra de verificação · Construção</p></figcaption></figure>

### CB08 C · Contra-verificação

```text
CB08 C · Verificar adenda
Calcule a diferença face à última encomenda. Separe a quantidade documentada da faturação aceite. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB08 · Construção   @CB08 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-C.png" alt="CB08 C · Contra-verificação · Construção"><figcaption><p>CB08 C · Contra-verificação · Construção</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que prestação mudou em relação ao estado encomendado?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Encomenda B8, posição 6. O mapa B1 indica 40 m. A ordem de alteração B2 aumenta para 45 m. O diário de obra B3 documenta a 14 de maio 48 m.
Agente A · Liste separadamente as quantidades originalmente encomendadas e as posições alteradas.
Agente B · Procure a execução efetivamente documentada com data. Marque comprovações em falta.
Aguarde por ambos. Combine os resultados através de Encomenda e posição. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-8.png" alt="No chat antes do envio · Verificar adenda"><figcaption><p>No chat antes do envio · Verificar adenda</p></figcaption></figure>

### CB08 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB08 D · Verificar adenda
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Encomenda e posição. CB08 A, CB08 B, CB08 C. Que prestação mudou em relação ao estado encomendado?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB08 · Construção   @CB08 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-D.png" alt="Agente principal · Encomenda e posição"><figcaption><p>Agente principal · Encomenda e posição</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB08 D · Compare por posição a nova medição com a última ordem de alteração. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB08-task.png" alt="Verificação recorrente · Construção"><figcaption><p>Verificação recorrente · Construção</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Quantos metros foram originalmente encomendados? | CB08-01.pdf · Encomenda B8, posição 6. Para a tubagem estão originalmente encomendados 40 m. A faturação é efetuada com base na medição executada. |
| 2. Que quantidade é válida após a adenda? | CB08-02.pdf · Encomenda B8, posição 6. O comprimento acordado aumenta para um total de 45 m. Este valor substitui a quantidade indicada em B1. |
| 3. Que comprimento está documentado a 14 de maio? | CB08-03.pdf · A 14 de maio foram registados 48 m de tubagem executada para B8, posição 6. |
| 4. Que parte do edifício pertence à posição 6? | CB08-04.xlsx · A posição 6 pertence à ala este. A tubagem da ala oeste pertence à posição 7. |
| 5. A que remete uma alteração de quantidade? | CB08-05.docx · Uma alteração de quantidade recebe um número de encomenda próprio e uma referência à posição original. |
| 6. Que preço unitário consta da lista? | CB08-06.csv · Para a posição 6, o preço acordado é de 22 EUR por metro. Medições adicionais devem ser verificadas separadamente. |
| 7. Qual é o comprimento da segunda parcela? | CB08-07.pdf · Para a ala este foram medidas duas parcelas de 20 m e 28 m. A medição foi transferida para B3. |
| 8. Quem deve investigar o desvio? | CB08-08.png · A direção de obra deve esclarecer o desvio na ala este. A posição na ala oeste mantém-se inalterada. |
| 9. Que estado do plano tem em conta a alteração? | CB08-09.md · O estado do plano C tem em conta o novo traçado da tubagem. A encomenda da quantidade consta em B2. |
| 10. O que é comparado com a medição executada? | CB08-10.docx · Comparar sempre a última encomenda emitida com a medição executada. Guardar separadamente os rascunhos de proposta. |
| 11. Que número de encomenda confirma os 3 m adicionais? | Não comprovado nos documentos do exercício. |
| 12. Quando foi aprovada a remuneração da quantidade remanescente? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB08-02.pdf · Encomenda de alteração B2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB08-11.pdf · Faturação não verificada · A fatura de rascunho indica 8 m de quantidade adicional face à encomenda original. B2 ainda não foi tido em conta.

**Desvio ou comprovativo em falta** · CB08-12.pdf · Pedido de esclarecimento · A direção de obra solicita o comprovativo para o comprimento adicional. A decisão sobre a remuneração está pendente.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Encomenda B8, posição 6. O mapa B1 indica 40 m. A ordem de alteração B2 aumenta para 45 m. O diário de obra B3 documenta a 14 de maio 48 m.

A direção de obra procura a encomenda para os 3 m adicionais. Os 40 m originalmente encomendados são a base errada para esta diferença.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Direção de projeto

**Identificação do caso** · Encomenda e posição

**Como deteta se o novo método de trabalho é útil?** · Alterações sem encomenda associada

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

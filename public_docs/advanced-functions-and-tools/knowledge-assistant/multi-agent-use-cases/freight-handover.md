# Logística · Dano no transporte

**Em que ponto de transmissão está documentada a primeira divergência?**

**Responsável** · Equipa de reclamações

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Lista de embalagem, carta de transporte, registo de receção de mercadorias, descrições de imagens

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Número de expedição e momento

**Como deteta se o novo método de trabalho é útil?** · Tempo até ao processo de comprovativos completo

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-flow.png" alt="Decorrer · Logística · Dano no transporte"><figcaption><p>Decorrer · Logística · Dano no transporte</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB09-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB09-01.pdf | Lista de embalagem P1 |
| CB09-02.pdf | Carta de porte P2 |
| CB09-03.pdf | Receção de mercadorias P3 |
| CB09-04.xlsx | Registo de remessas |
| CB09-05.docx | Ordem de transporte |
| CB09-06.csv | Especificação de embalagem |
| CB09-07.pdf | Descrição de imagem |
| CB09-08.png | Lista de controlo |
| CB09-09.md | Comunicação de avaria |
| CB09-10.docx | Passagem de turno |
| CB09-11.pdf | Mensagem não confirmada |
| CB09-12.pdf | Investigação em curso |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Em que ponto de transmissão está documentada a primeira divergência? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-files.png" alt="Início rápido no chat · Em que ponto de transmissão está documentada a primeira divergência?"><figcaption><p>Início rápido no chat · Em que ponto de transmissão está documentada a primeira divergência?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB09 · Logística** · Ficheiros 01 a 10

**CB09 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-kb.png" alt="CB09 · Logística"><figcaption><p>CB09 · Logística</p></figcaption></figure>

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

**Knowledge Base Description** · CB09 · Logística · Dano no transporte. Em que ponto de transmissão está documentada a primeira divergência? Identificação do caso · Número de expedição e momento.

**Wiki Extraction Focus** · Em que ponto de transmissão está documentada a primeira divergência? Ordene todas as contagens por hora. Verifique se o local exato da perda pode ser deduzido a partir da última quantidade confirmada.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-wiki.png" alt="Wiki Extraction Focus · Número de expedição e momento"><figcaption><p>Wiki Extraction Focus · Número de expedição e momento</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Em que ponto de transmissão está documentada a primeira divergência?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**S9 → contém na partida → 12 caixas**

```text
A remessa S9 foi embalada às 08 horas com 12 caixas. O posto de embalagem não comunicou danos visíveis.
A remessa S9 foi recebida às 09 horas com 12 caixas. Na entrega não está registada qualquer falta.
No destino foram contadas às 14 horas um total de 11 caixas para S9. A receção de mercadorias registou a diferença.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Número de expedição e momento.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-extract.png" alt="Extrair informações próprias · Número de expedição e momento"><figcaption><p>Extrair informações próprias · Número de expedição e momento</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB09 A · Fonte de dados

```text
CB09 A · Dano no transporte
Crie uma cronologia por número de expedição com quantidade e estado.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB09 · Logística
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-A.png" alt="CB09 A · Fonte de dados · Logística"><figcaption><p>CB09 A · Fonte de dados · Logística</p></figcaption></figure>

### CB09 B · Regra de verificação

```text
CB09 B · Dano no transporte
Verifique a primeira divergência e liste todas as lacunas na cadeia de transmissão. Não derive responsabilidade.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB09 · Logística
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-B.png" alt="CB09 B · Regra de verificação · Logística"><figcaption><p>CB09 B · Regra de verificação · Logística</p></figcaption></figure>

### CB09 C · Contra-verificação

```text
CB09 C · Dano no transporte
Ordene todas as contagens por hora. Verifique se o local exato da perda pode ser deduzido a partir da última quantidade confirmada. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB09 · Logística   @CB09 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-C.png" alt="CB09 C · Contra-verificação · Logística"><figcaption><p>CB09 C · Contra-verificação · Logística</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Em que ponto de transmissão está documentada a primeira divergência?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Expedição S9. A lista de embalagem P1 indica às 08 horas 12 caixas. A carta de transporte P2 indica às 09 horas 12. A receção P3 conta às 14 horas 11. Falta um controlo intermédio.
Agente A · Crie uma cronologia por número de expedição com quantidade e estado.
Agente B · Verifique a primeira divergência e liste todas as lacunas na cadeia de transmissão. Não derive responsabilidade.
Aguarde por ambos. Combine os resultados através de Número de expedição e momento. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-9.png" alt="No chat antes do envio · Dano no transporte"><figcaption><p>No chat antes do envio · Dano no transporte</p></figcaption></figure>

### CB09 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB09 D · Dano no transporte
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Número de expedição e momento. CB09 A, CB09 B, CB09 C. Em que ponto de transmissão está documentada a primeira divergência?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB09 · Logística   @CB09 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-D.png" alt="Agente principal · Número de expedição e momento"><figcaption><p>Agente principal · Número de expedição e momento</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB09 D · Sinalize novas diferenças de quantidade por expedição e a última contagem completa. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB09-task.png" alt="Verificação recorrente · Logística"><figcaption><p>Verificação recorrente · Logística</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Quantas caixas indica o posto de embalagem? | CB09-01.pdf · A remessa S9 foi embalada às 08 horas com 12 caixas. O posto de embalagem não comunicou danos visíveis. |
| 2. Quando foi S9 recebida pela transportadora? | CB09-02.pdf · A remessa S9 foi recebida às 09 horas com 12 caixas. Na entrega não está registada qualquer falta. |
| 3. Quantas caixas foram contadas no destino? | CB09-03.pdf · No destino foram contadas às 14 horas um total de 11 caixas para S9. A receção de mercadorias registou a diferença. |
| 4. Que encomenda pertence a S9? | CB09-04.xlsx · A remessa S9 segue do armazém Este para o armazém Oeste. A referência da encomenda é K21. |
| 5. Que depósito está previsto para o transbordo? | CB09-05.docx · Para S9 está previsto um transbordo no depósito Centro. O comprovativo de entrega deve ser associado ao processo. |
| 6. O que conta como unidade de contagem? | CB09-06.csv · Uma caixa corresponde a uma unidade de contagem. Paletes são registados separadamente. |
| 7. Que lado do palete falta na fotografia? | CB09-07.pdf · A fotografia do posto de embalagem mostra caixas fechadas. O lado traseiro do palete não é visível. Uma contagem completa não é possível com base na imagem. |
| 8. Que comprovativo falta entre a partida e a chegada? | CB09-08.png · Os documentos P1, P2 e P3 estão disponíveis. O comprovativo intermédio do depósito falta. |
| 9. Com que motivo foi aberto o processo de verificação? | CB09-09.md · A receção de mercadorias abriu às 14 horas um processo de verificação devido à falta. Não está documentado nenhum dano no conteúdo. |
| 10. Que serviço deve a logística contactar? | CB09-10.docx · A logística deve solicitar o comprovativo de entrega no depósito. A hora da deteção deve ser separada do momento da perda. |
| 11. A que hora é que a caixa foi efetivamente perdida? | Não comprovado nos documentos do exercício. |
| 12. Quem causou a perda? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB09-02.pdf · Carta de porte P2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB09-11.pdf · Mensagem não confirmada · Supostamente falta uma caixa desde a partida. A mensagem não contém qualquer comprovativo de contagem.

**Desvio ou comprovativo em falta** · CB09-12.pdf · Investigação em curso · A investigação sobre a remessa S9 está em curso. Nos documentos falta a atribuição de responsabilidade.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Expedição S9. A lista de embalagem P1 indica às 08 horas 12 caixas. A carta de transporte P2 indica às 09 horas 12. A receção P3 conta às 14 horas 11. Falta um controlo intermédio.

Às 14 horas falta comprovivamente pela primeira vez uma caixa. A logística solicita o comprovativo de transmissão. O momento da perda permanece em aberto.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Equipa de reclamações

**Identificação do caso** · Número de expedição e momento

**Como deteta se o novo método de trabalho é útil?** · Tempo até ao processo de comprovativos completo

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

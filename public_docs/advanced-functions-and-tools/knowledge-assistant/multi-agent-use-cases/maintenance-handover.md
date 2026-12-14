# Manutenção · Preservar o conhecimento antes da reforma

**Qual das duas bombas de aspeto igual foi convertida?**

**Responsável** · Chefe de turno

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Registo de transmissão, livro de manutenção, lista de peças sobresselentes

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Número de série

**Como deteta se o novo método de trabalho é útil?** · Perguntas do substituto até à escolha correta da peça

### Assegurar o conhecimento de experiência antes da reforma

Peça a uma pessoa experiente que percorra em voz alta um caso difícil. Pergunte por alcunhas, exceções, sinais de aviso e a última fonte fiável. Registe também quando pede ajuda. Peça à pessoa especialista que confirme o registo.

Seis meses antes da mudança, registe decisões recorrentes. Três meses antes, o substituto executa autonomamente um caso. No último mês, a equipa fecha lacunas de conhecimento, verifica os direitos e define para cada orientação uma pessoa responsável.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-flow.png" alt="Decorrer · Manutenção · Preservar o conhecimento antes da reforma"><figcaption><p>Decorrer · Manutenção · Preservar o conhecimento antes da reforma</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB02-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB02-01.pdf | Registo de transmissão H1 |
| CB02-02.pdf | Livro de manutenção H2 |
| CB02-03.pdf | Catálogo de peças sobresselentes H3 |
| CB02-04.xlsx | Registo de equipamentos |
| CB02-05.docx | Contrato de manutenção |
| CB02-06.csv | Instrução de trabalho |
| CB02-07.pdf | Stock |
| CB02-08.png | Relatório de avaria |
| CB02-09.md | Comprovativo de alteração |
| CB02-10.docx | Entrevista com perito |
| CB02-11.pdf | Pedido de esclarecimento do substituto |
| CB02-12.pdf | Antiga lista de armazém |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Qual das duas bombas de aspeto igual foi convertida? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-files.png" alt="Início rápido no chat · Qual das duas bombas de aspeto igual foi convertida?"><figcaption><p>Início rápido no chat · Qual das duas bombas de aspeto igual foi convertida?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB02 · Manutenção** · Ficheiros 01 a 10

**CB02 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-kb.png" alt="CB02 · Manutenção"><figcaption><p>CB02 · Manutenção</p></figcaption></figure>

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

**Knowledge Base Description** · CB02 · Manutenção · Preservar o conhecimento antes da reforma. Qual das duas bombas de aspeto igual foi convertida? Identificação do caso · Número de série.

**Wiki Extraction Focus** · Qual das duas bombas de aspeto igual foi convertida? Verifique se a lista histórica de armazém ainda corresponde ao suporte modificado. Separe a necessidade da instalação efetiva.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-wiki.png" alt="Wiki Extraction Focus · Número de série"><figcaption><p>Wiki Extraction Focus · Número de série</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Qual das duas bombas de aspeto igual foi convertida?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**P7-13 → requer após a alteração → D8**

```text
No salão 2 encontram-se P7-12 e P7-13. Ambos são chamados Sete Azuis no serviço. Visto pela carcaça, a diferença não é visível.
A 14 de maio, a sede da bomba P7-13 foi reconstruída. Na P7-12 verificou-se apenas o nível de óleo.
Bombas com sede reconstruída necessitam da vedação D8. Com sede inalterada mantém-se prevista a D7.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Número de série.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-extract.png" alt="Extrair informações próprias · Número de série"><figcaption><p>Extrair informações próprias · Número de série</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB02 A · Fonte de dados

```text
CB02 A · Preservar o conhecimento antes da reforma
Procure alcunhas e números de série correspondentes. Indique casos duvidosos.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB02 · Manutenção
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-A.png" alt="CB02 A · Fonte de dados · Manutenção"><figcaption><p>CB02 A · Fonte de dados · Manutenção</p></figcaption></figure>

### CB02 B · Regra de verificação

```text
CB02 B · Preservar o conhecimento antes da reforma
Associe a cada número de série a última conversão documentada e a peça sobresselente adequada.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB02 · Manutenção
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-B.png" alt="CB02 B · Regra de verificação · Manutenção"><figcaption><p>CB02 B · Regra de verificação · Manutenção</p></figcaption></figure>

### CB02 C · Contra-verificação

```text
CB02 C · Preservar o conhecimento antes da reforma
Verifique se a lista histórica de armazém ainda corresponde ao suporte modificado. Separe a necessidade da instalação efetiva. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB02 · Manutenção   @CB02 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-C.png" alt="CB02 C · Contra-verificação · Manutenção"><figcaption><p>CB02 C · Contra-verificação · Manutenção</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Qual das duas bombas de aspeto igual foi convertida?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A transmissão H1 indica P7-12 e P7-13. O livro de manutenção H2 regista a conversão de P7-13. Segundo H3, apenas a bomba convertida precisa de D8 em vez de D7.
Agente A · Procure alcunhas e números de série correspondentes. Indique casos duvidosos.
Agente B · Associe a cada número de série a última conversão documentada e a peça sobresselente adequada.
Aguarde por ambos. Combine os resultados através de Número de série. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-2.png" alt="No chat antes do envio · Preservar o conhecimento antes da reforma"><figcaption><p>No chat antes do envio · Preservar o conhecimento antes da reforma</p></figcaption></figure>

### CB02 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB02 D · Preservar o conhecimento antes da reforma
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Número de série. CB02 A, CB02 B, CB02 C. Qual das duas bombas de aspeto igual foi convertida?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB02 · Manutenção   @CB02 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-D.png" alt="Agente principal · Número de série"><figcaption><p>Agente principal · Número de série</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB02 D · Verifique novas reconversões contra a lista de armazém e a entrega. Indique comprovativos de instalação em falta. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB02-task.png" alt="Verificação recorrente · Manutenção"><figcaption><p>Verificação recorrente · Manutenção</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Que equipamentos têm a mesma alcunha? | CB02-01.pdf · No salão 2 encontram-se P7-12 e P7-13. Ambos são chamados Sete Azuis no serviço. Visto pela carcaça, a diferença não é visível. |
| 2. Que bomba foi reconstruída? | CB02-02.pdf · A 14 de maio, a sede da bomba P7-13 foi reconstruída. Na P7-12 verificou-se apenas o nível de óleo. |
| 3. Que vedação pertence à sede alterada? | CB02-03.pdf · Bombas com sede reconstruída necessitam da vedação D8. Com sede inalterada mantém-se prevista a D7. |
| 4. Onde está P7-13? | CB02-04.xlsx · P7-12 está no local Oeste e P7-13 no local Este. O número de série encontra-se na placa de características. |
| 5. Quem seleciona as peças? | CB02-05.docx · Para as bombas no salão 2, a equipa de oficina assume a seleção das peças. O serviço pós-venda confirma a data. |
| 6. Quem ajuda quando a placa de características está ilegível? | CB02-06.csv · Antes da encomenda, devem ser comparados o número de série e a nota de reconversão. Com a placa de características ilegível, a chefia de turno é a responsável. |
| 7. Quantas vedações D8 estão no compartimento? | CB02-07.pdf · No compartimento B6 encontram-se quatro vedações D7 e duas vedações D8. O stock foi contado na segunda-feira. |
| 8. Em que local ocorreu a avaria? | CB02-08.png · No local Este foi comunicada uma fuga após uma mudança de turno. Uma análise de causas está pendente. |
| 9. Que número de processo tem a reconversão? | CB02-09.md · A reconversão foi documentada sob o processo U9. A oficina subscreveu a entrada no livro de manutenção. |
| 10. Que lista ainda não conhece a conversão? | CB02-10.docx · Antes da minha reforma quero registar uma exceção. A antiga lista de armazém só conhece D7. Por isso verifico primeiro o número de série e depois o livro de manutenção. |
| 11. Quem concluiu a substituição? | Não comprovado nos documentos do exercício. |
| 12. Durante quanto tempo a P7-13 funcionou sem avarias após a última substituição? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB02-02.pdf · Livro de manutenção H2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB02-11.pdf · Pedido de esclarecimento do substituto · A nova vedação já está montada? No último registo de transmissão falta a resposta relativa a isso.

**Desvio ou comprovativo em falta** · CB02-12.pdf · Antiga lista de armazém · Para todas as bombas azuis está prevista a D7. Estado anterior à conversão. Esta lista não contém números de série.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

A transmissão H1 indica P7-12 e P7-13. O livro de manutenção H2 regista a conversão de P7-13. Segundo H3, apenas a bomba convertida precisa de D8 em vez de D7.

P7-13 precisa de D8. O substituto verifica o número de série no equipamento antes de encomendar a peça.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Chefe de turno

**Identificação do caso** · Número de série

**Como deteta se o novo método de trabalho é útil?** · Perguntas do substituto até à escolha correta da peça

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

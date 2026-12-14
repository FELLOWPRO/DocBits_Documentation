# Serviço · Reclamação

**O novo defeito tem a mesma causa do último?**

**Responsável** · Direção de serviço

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Tickets de avaria, notas de versão, relatórios de intervenção

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Série de construção e versão

**Como deteta se o novo método de trabalho é útil?** · Casos com solução comprovada na primeira conversa

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-flow.png" alt="Decorrer · Serviço · Reclamação"><figcaption><p>Decorrer · Serviço · Reclamação</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB04-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB04-01.pdf | Bilhete de avaria F1 |
| CB04-02.pdf | Relatório de intervenção F2 |
| CB04-03.pdf | Plano de ensaio F3 |
| CB04-04.xlsx | Registo de equipamentos |
| CB04-05.docx | Acordo de assistência |
| CB04-06.csv | Nota de versão |
| CB04-07.pdf | Histórico de suporte |
| CB04-08.png | Ficha de diagnóstico |
| CB04-09.md | Nota de manutenção |
| CB04-10.docx | Transmissão |
| CB04-11.pdf | Nota não verificada |
| CB04-12.pdf | Questão pendente |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
O novo defeito tem a mesma causa do último? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-files.png" alt="Início rápido no chat · O novo defeito tem a mesma causa do último?"><figcaption><p>Início rápido no chat · O novo defeito tem a mesma causa do último?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB04 · Serviço** · Ficheiros 01 a 10

**CB04 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-kb.png" alt="CB04 · Serviço"><figcaption><p>CB04 · Serviço</p></figcaption></figure>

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

**Knowledge Base Description** · CB04 · Serviço · Reclamação. O novo defeito tem a mesma causa do último? Identificação do caso · Série de construção e versão.

**Wiki Extraction Focus** · O novo defeito tem a mesma causa do último? Verifique a suspeita de rutura de cabo contra a versão respetiva. Identifique o ensaio em falta.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-wiki.png" alt="Wiki Extraction Focus · Série de construção e versão"><figcaption><p>Wiki Extraction Focus · Série de construção e versão</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
O novo defeito tem a mesma causa do último?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**M4 → reporta → E7**

```text
O equipamento M4 apresenta E7 após o arranque. Está instalada a versão 3.2. Um reinício não eliminou a mensagem.
No equipamento anterior M4 com a versão 3.1, o E7 ocorreu após uma rutura de cabo. Após a substituição, a mensagem deixou de aparecer.
Para o M4 com a versão 3.2 está previsto um ensaio próprio. A estação de ensaio está reservada. Ainda não existe relatório de ensaio.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Série de construção e versão.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-extract.png" alt="Extrair informações próprias · Série de construção e versão"><figcaption><p>Extrair informações próprias · Série de construção e versão</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB04 A · Fonte de dados

```text
CB04 A · Reclamação
Compare sintomas, série de construção e estado do software. Trate semelhanças como indicações.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB04 · Serviço
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-A.png" alt="CB04 A · Fonte de dados · Serviço"><figcaption><p>CB04 A · Fonte de dados · Serviço</p></figcaption></figure>

### CB04 B · Regra de verificação

```text
CB04 B · Reclamação
Verifique que medidas foram documentadas para exatamente este estado e se o defeito voltou.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB04 · Serviço
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-B.png" alt="CB04 B · Regra de verificação · Serviço"><figcaption><p>CB04 B · Regra de verificação · Serviço</p></figcaption></figure>

### CB04 C · Contra-verificação

```text
CB04 C · Reclamação
Verifique a suspeita de rutura de cabo contra a versão respetiva. Identifique o ensaio em falta. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB04 · Serviço   @CB04 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-C.png" alt="CB04 C · Contra-verificação · Serviço"><figcaption><p>CB04 C · Contra-verificação · Serviço</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
O novo defeito tem a mesma causa do último?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
O ticket F1 reporta E7 no modelo M4 com versão 3.2. O relatório F2 descreve E7 no M4 com versão 3.1 após uma rutura de cabo. Falta um teste para 3.2.
Agente A · Compare sintomas, série de construção e estado do software. Trate semelhanças como indicações.
Agente B · Verifique que medidas foram documentadas para exatamente este estado e se o defeito voltou.
Aguarde por ambos. Combine os resultados através de Série de construção e versão. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-4.png" alt="No chat antes do envio · Reclamação"><figcaption><p>No chat antes do envio · Reclamação</p></figcaption></figure>

### CB04 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB04 D · Reclamação
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Série de construção e versão. CB04 A, CB04 B, CB04 C. O novo defeito tem a mesma causa do último?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB04 · Serviço   @CB04 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-D.png" alt="Agente principal · Série de construção e versão"><figcaption><p>Agente principal · Série de construção e versão</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB04 D · Classifique novas mensagens E7 por versão. Liste causas não verificadas separadamente. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB04-task.png" alt="Verificação recorrente · Serviço"><figcaption><p>Verificação recorrente · Serviço</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Em que versão ocorre o novo defeito? | CB04-01.pdf · O equipamento M4 apresenta E7 após o arranque. Está instalada a versão 3.2. Um reinício não eliminou a mensagem. |
| 2. Qual foi a causa identificada no equipamento anterior? | CB04-02.pdf · No equipamento anterior M4 com a versão 3.1, o E7 ocorreu após uma rutura de cabo. Após a substituição, a mensagem deixou de aparecer. |
| 3. Que comprovação está pendente para a nova versão? | CB04-03.pdf · Para o M4 com a versão 3.2 está previsto um ensaio próprio. A estação de ensaio está reservada. Ainda não existe relatório de ensaio. |
| 4. Qual é o número de série do equipamento atual? | CB04-04.xlsx · M4 na localização Este tem o número de série 430. O equipamento anterior tinha o número 419. |
| 5. Que informações recebe a direção técnica? | CB04-05.docx · Em caso de avarias repetidas, a direção técnica recebe os números de caso e os estados de versão de ambos os equipamentos. |
| 6. O que mudou no arranque? | CB04-06.csv · Desde a versão 3.2, a autoteste é ativado mais cedo no arranque. A descrição do E7 mantém-se igual. |
| 7. Quantas vezes ocorreu a mensagem num turno? | CB04-07.pdf · A cliente comunicou a avaria às 10 horas. A mensagem ocorreu três vezes num turno. |
| 8. O que falta além do estado de versão conhecido? | CB04-08.png · Para a análise são necessários o registo de arranque e o estado da versão. O estado da versão já foi registado. |
| 9. Que componente foi substituído em abril? | CB04-09.md · O equipamento 430 recebeu em abril um novo painel de operação. A substituição do cabo não está registada. |
| 10. O que o serviço a cliente pergunta primeiro em caso de E7? | CB04-10.docx · Em caso de E7, perguntar sempre pelo número de versão. Códigos de erro iguais tiveram no passado causas diferentes. |
| 11. Que causa foi confirmada no equipamento atual? | Não comprovado nos documentos do exercício. |
| 12. Em que dia a avaria atual foi definitivamente resolvida? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB04-02.pdf · Relatório de intervenção F2

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB04-11.pdf · Nota não verificada · Suposição do serviço de guardia. Provavelmente novamente uma rutura de cabo. O equipamento ainda não foi inspecionado.

**Desvio ou comprovativo em falta** · CB04-12.pdf · Questão pendente · Por favor, adicionar o próximo resultado de ensaio ao bilhete. Depois disso, pode ser decidida a continuidade do tratamento.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

O ticket F1 reporta E7 no modelo M4 com versão 3.2. O relatório F2 descreve E7 no M4 com versão 3.1 após uma rutura de cabo. Falta um teste para 3.2.

O código de defeito coincide. Para a versão mais recente a causa está em aberto. O serviço solicita o registo de ensaio.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Direção de serviço

**Identificação do caso** · Série de construção e versão

**Como deteta se o novo método de trabalho é útil?** · Casos com solução comprovada na primeira conversa

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

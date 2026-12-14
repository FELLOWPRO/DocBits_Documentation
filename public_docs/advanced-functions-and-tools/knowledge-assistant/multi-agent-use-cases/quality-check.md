# Qualidade · Desvio recorrente

**A medida corretiva foi verificada no lote seguinte?**

**Responsável** · Direção de qualidade

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Registos de inspeção, lista de medidas, relatório de acompanhamento

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Lote e ID da medida

**Como deteta se o novo método de trabalho é útil?** · Medidas sem reverificação documentada

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-flow.png" alt="Decorrer · Qualidade · Desvio recorrente"><figcaption><p>Decorrer · Qualidade · Desvio recorrente</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB11-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB11-01.pdf | Relatório de verificação Q1 |
| CB11-02.pdf | Registo de medidas Q2 |
| CB11-03.pdf | Relatório subsequente Q3 |
| CB11-04.xlsx | Registo de lotes |
| CB11-05.docx | Acordo de verificação |
| CB11-06.csv | Plano de verificação |
| CB11-07.pdf | Registo de manutenção |
| CB11-08.png | Lista de amostras |
| CB11-09.md | Anotação de alteração |
| CB11-10.docx | Transmissão |
| CB11-11.pdf | Relatório mensal não verificado |
| CB11-12.pdf | Aprovação pendente |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
A medida corretiva foi verificada no lote seguinte? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-files.png" alt="Início rápido no chat · A medida corretiva foi verificada no lote seguinte?"><figcaption><p>Início rápido no chat · A medida corretiva foi verificada no lote seguinte?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB11 · Qualidade** · Ficheiros 01 a 10

**CB11 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-kb.png" alt="CB11 · Qualidade"><figcaption><p>CB11 · Qualidade</p></figcaption></figure>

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

**Knowledge Base Description** · CB11 · Qualidade · Desvio recorrente. A medida corretiva foi verificada no lote seguinte? Identificação do caso · Lote e ID da medida.

**Wiki Extraction Focus** · A medida corretiva foi verificada no lote seguinte? Distinga a conclusão do trabalho da comprovação de eficácia. Verifique o campo para Q9.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-wiki.png" alt="Wiki Extraction Focus · Lote e ID da medida"><figcaption><p>Wiki Extraction Focus · Lote e ID da medida</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
A medida corretiva foi verificada no lote seguinte?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**M2 → refere-se a → Q8**

```text
Lote Q8, medida M2. O filtro deve ser substituído até 15 de junho. Para o lote seguinte é necessário um valor de medição.
A substituição do filtro para Q8 foi comunicada como concluída a 12 de junho. A eficácia é verificada separadamente.
No relatório do lote Q9 o campo valor de medição está vazio. A amostra está anotada para verificação.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Lote e ID da medida.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-extract.png" alt="Extrair informações próprias · Lote e ID da medida"><figcaption><p>Extrair informações próprias · Lote e ID da medida</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB11 A · Fonte de dados

```text
CB11 A · Desvio recorrente
Determine por desvio a medida acordada e a data alvo.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB11 · Qualidade
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-A.png" alt="CB11 A · Fonte de dados · Qualidade"><figcaption><p>CB11 A · Fonte de dados · Qualidade</p></figcaption></figure>

### CB11 B · Regra de verificação

```text
CB11 B · Desvio recorrente
Procure no relatório de acompanhamento a comprovação de eficácia. Uma nota de fecho sozinha não basta.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB11 · Qualidade
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-B.png" alt="CB11 B · Regra de verificação · Qualidade"><figcaption><p>CB11 B · Regra de verificação · Qualidade</p></figcaption></figure>

### CB11 C · Contra-verificação

```text
CB11 C · Desvio recorrente
Distinga a conclusão do trabalho da comprovação de eficácia. Verifique o campo para Q9. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB11 · Qualidade   @CB11 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-C.png" alt="CB11 C · Contra-verificação · Qualidade"><figcaption><p>CB11 C · Contra-verificação · Qualidade</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
A medida corretiva foi verificada no lote seguinte?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
Lote Q8, medida M2. O relatório Q1 exige até 15 de junho uma troca de filtro. Q2 comunica a 12 de junho como concluído. Para o lote seguinte Q9 falta em Q3 um valor de medição.
Agente A · Determine por desvio a medida acordada e a data alvo.
Agente B · Procure no relatório de acompanhamento a comprovação de eficácia. Uma nota de fecho sozinha não basta.
Aguarde por ambos. Combine os resultados através de Lote e ID da medida. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-11.png" alt="No chat antes do envio · Desvio recorrente"><figcaption><p>No chat antes do envio · Desvio recorrente</p></figcaption></figure>

### CB11 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB11 D · Desvio recorrente
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Lote e ID da medida. CB11 A, CB11 B, CB11 C. A medida corretiva foi verificada no lote seguinte?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB11 · Qualidade   @CB11 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-D.png" alt="Agente principal · Lote e ID da medida"><figcaption><p>Agente principal · Lote e ID da medida</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB11 D · Verifique para medidas concluídas o valor medido da ordem seguinte. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB11-task.png" alt="Verificação recorrente · Qualidade"><figcaption><p>Verificação recorrente · Qualidade</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Até quando está prevista a substituição? | CB11-01.pdf · Lote Q8, medida M2. O filtro deve ser substituído até 15 de junho. Para o lote seguinte é necessário um valor de medição. |
| 2. Quando a medida foi comunicada como concluída? | CB11-02.pdf · A substituição do filtro para Q8 foi comunicada como concluída a 12 de junho. A eficácia é verificada separadamente. |
| 3. Que dado falta no relatório subsequente? | CB11-03.pdf · No relatório do lote Q9 o campo valor de medição está vazio. A amostra está anotada para verificação. |
| 4. Em que linha foram fabricados ambos os lotes? | CB11-04.xlsx · Q9 segue imediatamente Q8. Ambos os lotes foram fabricados na linha 4. |
| 5. O que deve estar disponível para a conclusão? | CB11-05.docx · Para a conclusão da verificação de eficácia são necessários um valor de medição e uma avaliação. |
| 6. Quem avalia o resultado? | CB11-06.csv · O laboratório assume a medição. O controlo de qualidade avalia o resultado. |
| 7. Que inserto foi instalado? | CB11-07.pdf · Na substituição do filtro foi instalado o inserto F8. O registo de manutenção documenta apenas a execução. |
| 8. Que amostra pertence a Q9? | CB11-08.png · A amostra para Q9 tem a identificação L6. A lista não contém nenhum valor laboratorial. |
| 9. Que dois estados devem ser mantidos separadamente? | CB11-09.md · Desde junho, a lista de medidas distingue entre executado e eficaz. Ambos os campos devem ser mantidos separadamente. |
| 10. Que documento deve ser solicitado quando um campo de medição está vazio? | CB11-10.docx · Com campos de medição vazios, a equipe de qualidade solicita o relatório laboratorial. Um campo vazio não é um valor zero. |
| 11. Que valor de medição foi determinado para Q9? | Não comprovado nos documentos do exercício. |
| 12. Quem confirmou definitivamente a eficácia? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB11-03.pdf · Relatório subsequente Q3

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB11-11.pdf · Relatório mensal não verificado · M2 é eficaz. Esta afirmação foi copiada da anotação de concluído. Nenhuma medição está anexada.

**Desvio ou comprovativo em falta** · CB11-12.pdf · Aprovação pendente · A avaliação final aguarda os documentos laboratoriais. Falta uma confirmação.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

Lote Q8, medida M2. O relatório Q1 exige até 15 de junho uma troca de filtro. Q2 comunica a 12 de junho como concluído. Para o lote seguinte Q9 falta em Q3 um valor de medição.

A troca de filtro está documentada. O controlo de qualidade exige para Q9 o valor de medição antes de confirmar a eficácia.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Direção de qualidade

**Identificação do caso** · Lote e ID da medida

**Como deteta se o novo método de trabalho é útil?** · Medidas sem reverificação documentada

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

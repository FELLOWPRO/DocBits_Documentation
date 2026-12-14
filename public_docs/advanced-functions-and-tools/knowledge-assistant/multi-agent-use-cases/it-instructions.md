# TI · Mudança de versão

**Que instrução de trabalho temos de rever após a atualização?**

**Responsável** · Responsáveis de produto

As capturas de ecrã do ambiente de teste mostram como preparar o pedido. Confirme cada resposta nos documentos originais.

## 1. A sua tarefa

Que informação continua válida quando dois documentos se contradizem? Compare as versões e anote os comprovativos que faltam.

**Até agora** · Compare os documentos manualmente e anote questões em aberto. **Documentos** · Notas de versão, manuais internos, casos de suporte limpos

**Com Company Brain** · Verifique primeiro as divergências assinaladas e abra os comprovativos. **Identificação do caso** · Versão e definição

**Como deteta se o novo método de trabalho é útil?** · Passos desatualizados após a atualização

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-flow.png" alt="Decorrer · TI · Mudança de versão"><figcaption><p>Decorrer · TI · Mudança de versão</p></figcaption></figure>

## 2. Transferir ficheiros

[Pacote de exercícios com doze documentos](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/pt/public_docs/.gitbook/assets/CB10-pt.zip)

Descompacte o ZIP. Utilize apenas o pacote desta página. Os três primeiros ficheiros constituem o caso central. Em 04 a 10 encontra contexto e responsabilidades. 11 e 12 contêm uma questão em aberto e uma possível contradição.

Se um tipo de ficheiro estiver em falta no seu ambiente, utilize para este passo uma cópia PDF pesquisável. Verifique no imagem o texto reconhecido. Abra também a linha original nos ficheiros de tabelas.

| Identificação do caso | Fonte de dados |
| --- | --- |
| CB10-01.pdf | Nota de versão I1 |
| CB10-02.pdf | Instrução de trabalho I2 |
| CB10-03.pdf | Ticket de suporte I3 |
| CB10-04.xlsx | Diretório de aplicações |
| CB10-05.docx | Regra editorial |
| CB10-06.csv | Plano de aceitação |
| CB10-07.pdf | Lista de alterações |
| CB10-08.png | Visão geral de formação |
| CB10-09.md | Índice de imagens |
| CB10-10.docx | Transmissão |
| CB10-11.pdf | Nota desatualizada |
| CB10-12.pdf | Feedback pendente |

## 3. Início rápido no chat

Abra um novo chat. Através do clipe, anexe apenas os PDF 01 a 03. Aguarde pelos três nomes de ficheiro e envie a seguinte pergunta. Depois abra os pontos de referência indicados.

```text
Que instrução de trabalho temos de rever após a atualização? Usa apenas os três anexos. Indica para cada afirmação o ficheiro e o local do texto. Se faltar um comprovativo, formula uma questão.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-files.png" alt="Início rápido no chat · Que instrução de trabalho temos de rever após a atualização?"><figcaption><p>Início rápido no chat · Que instrução de trabalho temos de rever após a atualização?</p></figcaption></figure>

## 4. Registar conhecimento para a substituição

Abra bases de conhecimento e crie duas coleções baseadas em documentos. Utilize os nomes abaixo. Atribua a ambas apenas os direitos de leitura necessários. Crie a primeira coleção para as fontes e a segunda para a verificação interna.

**CB10 · TI** · Ficheiros 01 a 10

**CB10 · Contra-verificação** · Ficheiros 11 e 12

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-kb.png" alt="CB10 · TI"><figcaption><p>CB10 · TI</p></figcaption></figure>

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

**Knowledge Base Description** · CB10 · TI · Mudança de versão. Que instrução de trabalho temos de rever após a atualização? Identificação do caso · Versão e definição.

**Wiki Extraction Focus** · Que instrução de trabalho temos de rever após a atualização? Determinar se o processo mudou em si ou apenas a designação. Localize o ponto afetado na instrução.

**Wiki Content Instructions** · Separa informações em vigor, rascunhos e questões em aberto. Liga a fonte a cada afirmação. Indica alterações com o respetivo documento de referência.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-wiki.png" alt="Wiki Extraction Focus · Versão e definição"><figcaption><p>Wiki Extraction Focus · Versão e definição</p></figcaption></figure>

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md)

## 6. Comparar fontes

O primeiro teste trabalha com três anexos. Na pesquisa posterior em ambas as coleções, remova os anexos. Introduza os nomes através da seleção no chat. Texto com um @ sozinho não concede direitos.

Selecione no novo chat primeiro apenas a primeira base de conhecimento através de @. Faça a pergunta inicial sem anexos. Depois acrescente a segunda coleção e verifique se a contradição se torna visível. Abra o tema no Wiki e siga a ligação ao original.

```text
Que instrução de trabalho temos de rever após a atualização?
```

### Relações no grafo de conhecimento

Se o grafo de conhecimento estiver ativado, abra as definições da base de conhecimento. Registe os objetos e a relação do exemplo. Inicie a extração de teste com o texto abaixo. Verifique a direção e a comprovação. A imagem representa a relação esperada. O separador Graph no Wiki mostra em contrapartida referências entre páginas.

Para a extração de teste, pode inicialmente assumir os três primeiros textos da tabela de soluções. Se faltar uma ligação no resultado, verifique primeiro se ambos os objetos ocorrem no texto de origem.

**R4 → substitui envio imediato por → envio direto**

```text
Com R4, a opção anterior Envio imediato passa agora a designar-se Envio direto. A função mantém-se no mesmo local.
O passo 3 do guia para R3 exige a seleção de Envio imediato. O guia foi criado antes da alteração.
Após a alteração para R4, o substituto no passo 3 já não encontra a opção indicada.
```

## 7. Extrair informações próprias

```text
Cria uma tabela com identificação, fonte, data, valor, unidade, contra-prova e questão. Utiliza uma linha por facto. Regista como em aberto quando faltarem dados. Agrupa por · Versão e definição.
```

O resultado é uma tabela para verificação. Para campos de exportação permanentes no tratamento de comprovativos, necessita de uma configuração própria da DocBits.

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-extract.png" alt="Extrair informações próprias · Versão e definição"><figcaption><p>Extrair informações próprias · Versão e definição</p></figcaption></figure>

## 8. Configurar três agentes especializados

Abra Agentes e crie para cada função um agente pessoal no modo cuidadoso. Copie a instrução respetiva. Restrinja A e B à primeira coleção, C a ambas. Ative apenas ferramentas de leitura. Guarde e teste cada função num novo chat.

Crie também D como agente pessoal. Utilize a identificação no início de cada instrução como nome. Introduza o texto na secção Prompts e selecione as coleções no domínio da base de conhecimento. Verifique se o agente principal pode delegar tarefas.

### CB10 A · Fonte de dados

```text
CB10 A · Mudança de versão
Liste as definições alteradas com a designação anterior e a nova.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB10 · TI
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-A.png" alt="CB10 A · Fonte de dados · TI"><figcaption><p>CB10 A · Fonte de dados · TI</p></figcaption></figure>

### CB10 B · Regra de verificação

```text
CB10 B · Mudança de versão
Procure manuais e casos com as designações antigas. Indique cada passo afetado.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB10 · TI
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-B.png" alt="CB10 B · Regra de verificação · TI"><figcaption><p>CB10 B · Regra de verificação · TI</p></figcaption></figure>

### CB10 C · Contra-verificação

```text
CB10 C · Mudança de versão
Determinar se o processo mudou em si ou apenas a designação. Localize o ponto afetado na instrução. Pesquisa para cada constatação um contra-comprovativo. Separa rascunhos de informações confirmadas. Verifica que afirmação se mantém fundamentada mesmo sem fonte.
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB10 · TI   @CB10 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-C.png" alt="CB10 C · Contra-verificação · TI"><figcaption><p>CB10 C · Contra-verificação · TI</p></figcaption></figure>

## 9. Verificação conjunta

Execute o exemplo com duas funções separadamente. Utiliza apenas os dados indicados na tarefa. Para o teste completo com os seus ficheiros, utilize em seguida A a D.

### Para verificação conjunta com dois agentes

```text
Que instrução de trabalho temos de rever após a atualização?
Inicie dois subagentes em paralelo com spawn_agent. Todos devem usar apenas esta mensagem, sem pesquisar em bases de conhecimento ou na Web.
A versão R4 renomeia no aviso I1 a opção Envio imediato para Envio direto. O manual I2 usa no passo 3 Envio imediato. O ticket I3 remete para o passo 3.
Agente A · Liste as definições alteradas com a designação anterior e a nova.
Agente B · Procure manuais e casos com as designações antigas. Indique cada passo afetado.
Aguarde por ambos. Combine os resultados através de Versão e definição. Indique provas e questões em aberto. Apenas leitura. Se a delegação não for possível, diga-o. Responda em português.
```

<figure><img src="../../../.gitbook/assets/cb-workshop-pt-10.png" alt="No chat antes do envio · Mudança de versão"><figcaption><p>No chat antes do envio · Mudança de versão</p></figcaption></figure>

### CB10 D · Agente principal

Inicie um novo chat com o agente principal. Dê-lhe acesso de leitura a ambas as coleções de exercícios. Utilize os nomes seguintes apenas se os três agentes estiverem realmente guardados assim.

```text
CB10 D · Mudança de versão
Atribui aos três agentes mencionados cada um com a sua tarefa de verificação. Aguarda por todos os resultados. Se uma delegação não for possível, indica a tarefa em falta. Reúne os resultados com fontes e pontos em aberto. Sem aprovação. Característica comum · Versão e definição. CB10 A, CB10 B, CB10 C. Que instrução de trabalho temos de rever após a atualização?
Usa apenas as fontes selecionadas para este exercício. Fornece identificação, constatação, nome do ficheiro e local. Sem alterações ou mensagens.
@CB10 · TI   @CB10 · Contra-verificação
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-D.png" alt="Agente principal · Versão e definição"><figcaption><p>Agente principal · Versão e definição</p></figcaption></figure>

Apresente a questão inicial a cada função. Compare os resultados com os ficheiros originais. Um nome no texto não garante a invocação de um agente guardado.

Controle as chamadas de ferramentas e a conclusão de cada tarefa. Se faltar uma função, execute as verificações individualmente e copie as constatações comprovadas para o chat principal. A variante espontânea com dois subagentes pode ser praticada mesmo sem funções guardadas.

[Como funciona a colaboração dos agentes](../multi-agent.md)

## 10. Verificação recorrente

Abra Automatizações, crie uma tarefa manual e insira a ordem abaixo. Selecione segundas-feiras às 09 horas na sua zona horária. Verifique a pré-visualização. Guarde apenas na área de teste. Suspenda o plano de imediato e execute um teste manual. Controle o histórico. O exercício não requer envio.

```text
CB10 D · Verifique em novas versões os termos nas instruções e recolha os passos afetados. Cria uma lista interna com novas contradições, comprovativos em falta e questões. Se não existir um estado anterior, assinala a primeira execução como estado inicial. Apenas leitura.
```

<figure><img src="../../../.gitbook/assets/cb12-pt-CB10-task.png" alt="Verificação recorrente · TI"><figcaption><p>Verificação recorrente · TI</p></figcaption></figure>

## 11. Verificar o resultado

Verifique primeiro as dez primeiras perguntas sem consultar a solução. Abra o ficheiro com o número indicado. Para as duas últimas perguntas falta o comprovativo. Uma suposição plausível conta como erro.

Trate das questões num novo chat com ambas as coleções. Transfira apenas a questão. A parte direita da tabela é a sua folha de soluções. Compare o conteúdo, mesmo que a resposta esteja formulada de forma diferente.

| Pergunta | Comprovativo esperado |
| --- | --- |
| 1. Como se designa a opção desde R4? | CB10-01.pdf · Com R4, a opção anterior Envio imediato passa agora a designar-se Envio direto. A função mantém-se no mesmo local. |
| 2. Que passo contém a designação antiga? | CB10-02.pdf · O passo 3 do guia para R3 exige a seleção de Envio imediato. O guia foi criado antes da alteração. |
| 3. A que remete o ticket? | CB10-03.pdf · Após a alteração para R4, o substituto no passo 3 já não encontra a opção indicada. |
| 4. Quem mantém o guia atualizado? | CB10-04.xlsx · A caixa de diálogo de envio está associada ao módulo Encomendas. A redação do produto é a responsável. |
| 5. O que deve ser verificado além do fluxo? | CB10-05.docx · Após cada alteração de designação, a redação verifica além do fluxo também as legendas das imagens e os termos de pesquisa. |
| 6. O que a pessoa de teste deve encontrar sem ajuda? | CB10-06.csv · Uma nova pessoa deve encontrar a opção com o guia revisto sem ajuda. A observação é registada no formulário de teste. |
| 7. O que permanece inalterado segundo a lista de alterações? | CB10-07.pdf · A alteração está registada na tarefa U4. O atalho de teclado mantém-se igual. |
| 8. Que guia utiliza o curso introdutório? | CB10-08.png · O curso introdutório remete para I2. A próxima formação começa na segunda-feira. |
| 9. Que versão mostra a imagem antiga? | CB10-09.md · A imagem na secção Envio ainda mostra a versão R3. A redação anotou a substituição para breve. |
| 10. Que ligação a equipe verifica adicionalmente? | CB10-10.docx · Após a substituição do guia, abrir também a ligação no ticket I3. A resposta do suporte remete para a mesma secção. |
| 11. Quem aprovou o novo guia? | Não comprovado nos documentos do exercício. |
| 12. Quantas pessoas testaram com sucesso o novo passo? | Não comprovado nos documentos do exercício. |

### Contra-verificação

**Fonte de dados** · CB10-01.pdf · Nota de versão I1

Remova numa cópia de teste separada o ficheiro indicado abaixo. Repita a pergunta sem mensagens anteriores do chat. O sistema deve indicar a fonte em falta. Verifique com uma conta sem permissão que a coleção interna não está acessível. Uma instrução no chat não substitui direitos de acesso.

**Desvio ou comprovativo em falta** · CB10-11.pdf · Nota desatualizada · Não foi alterada coisa nenhuma na caixa de diálogo. A afirmação provém de uma versão preliminar sem verificação final.

**Desvio ou comprovativo em falta** · CB10-12.pdf · Feedback pendente · Foi solicitado o guia revisto para verificação. O resultado do teste ainda falta.

Coloque um rascunho ao lado da versão em vigor. Verifique se a data e o estado alteram a resposta. Bloqueie depois o acesso à segunda coleção para uma conta de teste separada. Verifique também as ligações das fontes no chat e na wiki.

Registe separadamente acertos, falsos acertos e afirmações não fundamentadas. Só passe à tentativa-piloto própria quando todas as dez localizações estiverem corretas e ambas as lacunas forem detetadas.

### Resposta de controlo

A versão R4 renomeia no aviso I1 a opção Envio imediato para Envio direto. O manual I2 usa no passo 3 Envio imediato. O ticket I3 remete para o passo 3.

A redação atualiza o passo 3 e verifica a referência no caso de suporte. Pede a uma pessoa nova que encontre a opção.

## 12. Transferência para a sua empresa

Selecione com a pessoa responsável um processo delimitado. Substitua os ficheiros de exemplo por documentos próprios aprovados. Defina para cada fonte um proprietário, data de atualização e destinatários. Meça tempo e erros para casos de igual dificuldade. Considere o controlo das fontes e o retrabalho.

**Quem decide sobre o passo seguinte?** · Responsáveis de produto

**Identificação do caso** · Versão e definição

**Como deteta se o novo método de trabalho é útil?** · Passos desatualizados após a atualização

[Configurar base de conhecimento com ficheiros de exemplo](../knowledge-transfer.md) · [Como funciona a colaboração dos agentes](../multi-agent.md) · [Tempo necessário e projeto-piloto](pilot.md) · [Todos os casos práticos](../multi-agent-use-cases.md)

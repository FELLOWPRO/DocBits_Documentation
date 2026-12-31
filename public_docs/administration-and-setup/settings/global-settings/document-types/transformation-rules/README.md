# Regras de transformação

## Do valor extraído à verificação a jusante

<figure><img src="../../../../../.gitbook/assets/process-transformation-en-20261103.png" alt="How transformation rules work: An extracted value becomes a specifically processed value."><figcaption><p><em>Imagem · inglês</em> — Um valor extraído torna-se num valor processado especificamente. O diagrama é esquemático; as definições ativas da sua organização determinam o comportamento real.</p></figcaption></figure>

Uma transformação altera dados existentes; não executa o OCR novamente. Lê uma entrada, verifica a sua condição, executa os passos configurados e grava o resultado de volta. Se a condição não for cumprida, a regra é ignorada.

**Exemplo:** Uma célula da tabela de dados contém `STK`. Um mapeamento de valores aplicável ao fornecedor grava `PCE`. O PO matching a jusante usa depois o código de unidade normalizado. Teste também um valor já normalizado e um valor ao qual a regra não deve ser aplicada.

1. **Acionamento:** As regras são executadas após a extração e novamente sempre que o documento é gravado com dados de extração alterados. A opção **Also run after master data lookup** acrescenta mais uma passagem depois do lookup de dados mestre e antes do PO matching.
2. **Ordem:** Numa mesma execução, os âmbitos são processados nesta ordem: as regras **Header field** e **Field group** em conjunto (por prioridade) → **Routing** → **Table rows** → **Table column**. Dentro de um âmbito, a prioridade e a chave da regra determinam a ordem. Todas as regras que correspondem são executadas, uma a seguir à outra; não existe "a primeira que corresponde ganha" (consulte [Quando várias regras escrevem o mesmo destino](#quando-varias-regras-escrevem-o-mesmo-destino)).
3. **Efeito:** Uma regra de tabela de dados pode alterar ou remover itens de linha. Isso pode alterar a contagem de linhas e os pré-requisitos do PO matching. Substituir linhas que já foram correspondidas pode remover uma atribuição existente.
4. **Controlo:** Compare a entrada, a pré-visualização e o resultado gravado. Quando o registo de execução está ativado, o rasto da condição mostra porque é que a regra foi aplicada ou ignorada.

**Verifique repetições:** Uma regra não deve alterar o seu valor já preparado cada vez que é gravada. Use passos idempotentes adequados, uma origem inalterada ou a execução única pretendida. Os detalhes e os exemplos seguem abaixo; as [regras de PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md) explicam o mapeamento a jusante.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules/v1/pt.mp4" %}

## Exemplo prático

[Corrigir um erro de OCR num número de PO](correct-po-number-ocr-error.md): altere o prefixo `060` afetado para `06O`, preserve os restantes caracteres e verifique os valores não afetados.

## Visão geral

**Âmbito:** Uma regra aplica-se a um dos seguintes:

* um **header field** (número da fatura, moeda, NIF do fornecedor …),
* um **field group**: um campo dentro de um grupo repetível do layout, processado uma vez por cópia do grupo,
* uma **column** em cada linha de uma tabela de dados (unidade, número de artigo, base de preço …),
* as **rows** de uma tabela de dados (limpá-las, adicionar uma linha),
* um **atributo do documento** — atualmente a sub-organização a que pertence (**Routing**).

Cada regra **lê** um valor, envia-o por uma curta **pipeline** de passos e **grava** o resultado de volta. As regras são executadas antes do PO matching; consulte [Quando as regras são executadas](#quando-as-regras-sao-executadas) para ver as passagens exatas. Se uma regra tiver de ser executada numa ordem fixa relativamente à validação ou a scripts, verifique primeiro o registo de execução.

As regras de transformação substituem a maior parte dos pequenos scripts que as organizações escreviam para "limpar sempre este campo", "mapear os códigos de unidade deste fornecedor", "adicionar o prefixo que o nosso ERP espera" ou "colapsar as linhas deste fornecedor numa única linha de total" — com um formulário, uma pré-visualização em tempo real e sem código.

### Problemas que resolvem

| Requisito | Regra |
| --- | --- |
| Um fornecedor imprime o número da fatura sem o prefixo `INV-` que o nosso ERP espera | Header field _Invoice Number_, apenas para esse fornecedor: Trim → UPPERCASE → Affix: add prefix `INV-` |
| Os fornecedores enviam códigos de unidade alemães (`STK`, `Std`), o ERP espera códigos UN/ECE (`PCE`, `HUR`) | Table column _UNIT_: Map values `STK → PCE`, `KG → KGM`, `Std → HUR` |
| Os números de artigo vêm com um prefixo como `Art.-Nr. 4711` | Table column _ITEM\_NUMBER_: Affix: strip prefix `Art.-Nr.` |
| Os NIF contêm espaços e pontos | Header field _Supplier Tax ID_: Sanitise, keep alphanumeric |
| Um fornecedor é correspondido pelo total, não pelas linhas | Table rows: Clear all rows → Add a row with o valor líquido |
| Todos os documentos de determinados fornecedores pertencem a uma sub-organização | Routing: definir a sub-organização quando _Supplier ID is one of …_ |
| As datas têm de ser escritas num formato fixo num campo de texto livre | Header field: Reformat date `%d.%m.%Y` |
| O número de PO está no campo errado (por exemplo em _Invoice Number_) | Header field _Purchase Order_: ler de _Invoice Number_, apenas quando _Purchase Order is empty_ |
| O número de PO tem zeros à esquerda ou um prefixo que a ordem de compra não tem | Header field _Purchase Order_: Trim `0` à esquerda, ou Affix: strip prefix |
| Os números de artigo diferem das linhas da ordem de compra em maiúsculas/minúsculas, espaços ou prefixos | Table column _ITEM\_NUMBER_: Affix: strip prefix → Sanitise → UPPERCASE |

## Ativar as regras de transformação

As regras de transformação são ativadas **por tipo de documento** por um **administrador da organização**. O interruptor está **desativado por predefinição**: enquanto estiver desativado para um tipo de documento, nenhuma das suas regras é executada, mesmo que existam regras.

1. Aceda a **Configurações → Processamento de documentos → Tipos de documentos**.
2. Clique no ícone **configurações** (roda dentada) no cartão do tipo de documento.
3. Abra **Regras de Transformação** e ative o interruptor (está desativado até o fazer). Clique em **Gerenciar regras de transformação** para abrir a lista.

<figure><img src="../../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pt.png" alt="Os alternadores de regras nas configurações adicionais de um tipo de documento, incluindo Regras de Transformação"><figcaption><p>O alternador Regras de Transformação nas configurações adicionais de um tipo de documento</p></figcaption></figure>

O cartão do tipo de documento mostra agora uma ligação **Regras de Transformação** e uma ligação **Logs** para os registos de execução.

## A lista de regras

A lista mostra todas as regras do tipo de documento, ordenadas por **prioridade** e depois por nome. Esta **não** é a ordem em que as regras são executadas: quando um documento é processado, primeiro vem o âmbito (consulte [Quando as regras são executadas](#quando-as-regras-sao-executadas)); a prioridade só decide a ordem dentro de um âmbito.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-list-20261207-pt.png" alt="A lista de Regras de Transformação com números de ordem, filtros de âmbito, botões Exportar e Importar e o menu de linha aberto de uma regra"><figcaption><p>A lista de regras: ordem, filtros de âmbito e de estado no topo, Exportar e Importar e o menu de linha com Editar, Duplicado, Exportar e Excluir.</p></figcaption></figure>

### O que um cartão de regra mostra

* **Número de classificação e pega de arrastar** à esquerda (consulte [Alterar a ordem](#alterar-a-ordem)).
* O **nome** da regra e o resumo de uma frase do que ela faz.
* **Etiquetas**: o âmbito (**Header**, **Table rows**, **Table column**, **Field group**, **Routing**), o número de passos, **once per doc** (Run only once per document), **after lookup** (Also run after master data lookup), a origem da regra (ver abaixo), **created via assistant/MCP** (a regra foi criada pelo assistente de definições ou através da interface MCP, e não no construtor) e **Log execution** quando o registo está ativo.
* Quem alterou a regra e quando.
* Um interruptor **Active**. Desativar uma regra mantém-na, mas impede que seja executada. Ativar ou desativar uma regra **System default** cria uma cópia sua da mesma.
* Um menu **⋮** com **Customize** (regras System default), **Duplicate**, **Reset to default** (regras de sistema personalizadas) e **Delete**.

Acima da lista pode pesquisar, filtrar por âmbito (**All**, **Header**, **Table**, **Column**, **Group**, **Routing**) e por **Active / Inactive**, e usar **Export**, **Import** e **New rule**.

As regras vêm de três origens, tal como nas validation rules, apresentadas em três cores com uma legenda: regras **System default** fornecidas com o DocBits (use **Customize** para obter uma cópia editável), regras de sistema **Customized** (**Reset to default** repõe o original) e regras **Custom** criadas por si.

### Alterar a ordem

Arraste um cartão de regra pela sua pega para uma nova posição. O DocBits guarda a nova ordem como **prioridade** das regras (0, 1, 2 …); as regras com um número mais baixo são executadas mais cedo dentro do seu âmbito. Apenas são guardadas as regras cuja posição mudou. Arrastar só está disponível enquanto não houver pesquisa nem filtro ativo. Se mover uma regra **System default**, o DocBits cria primeiro uma cópia sua da mesma.

Use a ordem de forma deliberada quando duas regras escrevem o mesmo destino (ver abaixo).

### Exportar e importar regras

**Export** abre um seletor em que escolhe as regras a exportar; o DocBits descarrega-as como um único ficheiro JSON (`transformation_rules_<tipo de documento>_<data>.json`). **Import** aceita esse ficheiro por arrastar e largar ou por seleção de ficheiro. Se já existir uma regra com a mesma chave, escolhe como tratar o conflito:

* **Skip**: manter a regra existente e ignorar a importada.
* **Rename**: importar a regra com uma nova chave, ao lado da existente.

Quando a importação termina, uma lista de resultados mostra, para cada regra, se foi **created**, **revived**, **renamed**, **skipped** ou **failed**. Use a exportação e a importação para mover regras entre tipos de documento ou ambientes. Verifique as regras importadas na pré-visualização em tempo real antes de confiar nelas.

As regras vêm de três origens, tal como nas validation rules: regras **System default** fornecidas com o DocBits (clique em **Customize** para obter uma cópia editável), regras de sistema **Customized** (**Reset to Default** repõe o original) e regras **Custom** criadas por si.

<figure><img src="../../../../../.gitbook/assets/transformation-export-picker-20261207-pt.png" alt="O seletor de exportação da lista de Regras de Transformação para escolher as regras a exportar"><figcaption><p>O seletor de exportação: escolha as regras que vão para o ficheiro JSON.</p></figcaption></figure>

## Criar uma regra

Clique em **New rule**. O construtor tem três passos à esquerda e uma **Live preview** à direita. No topo, resume a regra numa frase à medida que a constrói.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-scope-20261207-pt.png" alt="Os cartões de âmbito do construtor de regras: Campo de cabeçalho, Linhas da tabela, Coluna da tabela, Grupo de campo e Roteamento"><figcaption><p>Os cinco cartões de âmbito do construtor de regras: Campo de cabeçalho, Linhas da tabela, Coluna da tabela, Grupo de campo e Roteamento.</p></figcaption></figure>

### Passo 1 — O quê e onde

**O que altera esta regra?** — o âmbito:

| Âmbito | Altera | Destino | Executa |
| --- | --- | --- | --- |
| **Header field** | um valor por documento | um campo de formulário do cabeçalho, p. ex. _Invoice Number_ | uma vez por documento |
| **Table rows** | linhas de artigos completas — limpá-las ou adicionar linhas | uma tabela de dados, p. ex. `INVOICE_TABLE` | uma vez por documento |
| **Table column** | um valor em cada linha de artigo | uma tabela de dados e uma coluna, p. ex. `INVOICE_TABLE` / `UNIT` | uma vez por linha |
| **Field group** | um campo dentro de um grupo repetível do layout (subgrupo) | um field group e o campo nele; a origem pode ser outro campo do mesmo grupo | uma vez por cópia do grupo |
| **Routing** | um atributo do documento — atualmente a sub-organização | _sub-organização_ | uma vez por documento |

Com **Field group**, escolhe também o grupo em **Field group**; o seletor fica vazio quando nenhum layout do tipo de documento tem um grupo repetível. De seguida, introduza o **Rule Name** (a **Rule key** é gerada a partir dele), escolha o **Target field** / o **Table name** / a **Target column** e, opcionalmente, uma **Description**. **Log execution** escreve uma entrada de registo por aplicação — útil enquanto ajusta uma regra.

<figure><img src="../../../../../.gitbook/assets/transformation-rule-field-group-20261207-pt.png" alt="Etapa 1 de uma regra de transformação com o âmbito Grupo de campo selecionado e o seletor Grupo de campo"><figcaption><p>Etapa 1 com o âmbito Grupo de campo: escolha o grupo e depois o campo de destino dentro dele.</p></figcaption></figure>

### Passo 2 — Quando é executada

* **Always** — a regra é executada em todos os documentos do tipo.
* **Only when…** — a regra só é executada se uma condição for verdadeira, por exemplo _Supplier ID is HP0000278_. Nas regras **Table column**, a condição pode usar as colunas da linha atual e é verificada linha a linha. Consulte [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) para todos os campos, operadores e exemplos. Uma condição também pode analisar o texto do próprio documento (campos **Document text** como _Document Content_ e _First Page Content_, marcados como **Slower**) — consulte [Document text](../rule-conditions-applies-when.md#document-text-doc).

Duas opções controlam a frequência com que a regra se aplica:

| Opção | Efeito |
| --- | --- |
| **Run only once per document** | Normalmente, as regras são executadas novamente em cada gravação. Com esta opção ativa, a regra aplica-se **no máximo uma vez** a um documento e fica concluída com ele. Uma passagem em que as condições não correspondem não conta, pelo que a regra ainda pode aplicar-se numa gravação posterior. Necessário para passos que voltariam a alterar o valor em cada gravação (ver [Idempotência](#execucao-unica-e-idempotencia)) e para regras de tabela de dados que não devem reconstruir as linhas novamente. |
| **Also run after master data lookup** | Executa a regra numa passagem adicional depois de os dados de lookup (por exemplo, dados mestre do fornecedor) terem sido preenchidos e antes do PO matching. Use-a quando a regra precisa de um valor fornecido por um lookup. A regra continua a ser executada também nas etapas habituais. Uma regra de execução única com esta opção fica retida durante a passagem posterior à extração; se o lookup for ignorado, uma passagem posterior ainda pode aplicá-la. |

### Passo 3 — A pipeline

<figure><img src="../../../../../.gitbook/assets/s150-transformation-rule-pipeline.png" alt="Processing steps of a transformation rule in the English editor."><figcaption><p>Passos de processamento de uma regra de transformação no editor em inglês.</p></figcaption></figure>

* **Read from** — **o próprio campo (ou coluna)** ou **outro campo**. Ler de outro campo permite preencher um campo a partir de um diferente, por exemplo copiar o número da ordem de compra de um campo de texto livre.
* **Steps** — o valor passa pelos passos **de cima para baixo**; a saída de um passo é a entrada do seguinte. Adicione passos com **+ Add a step**, reordene-os com as setas e remova-os com **✕**. Cada passo mostra à direita o valor intermédio da amostra.
* **Write to** — o destino do passo 1. O DocBits grava o valor armazenado e atualiza automaticamente o valor apresentado em seguida.

### Os passos

Nos exemplos abaixo, `·` marca um espaço, para que os espaços iniciais, finais e repetidos permaneçam visíveis. Introduza um espaço real no DocBits, não o símbolo `·`.

<figure><img src="../../../../../.gitbook/assets/transformation-step-menu-20261207-pt.png" alt="O menu de passos do construtor de regras com todos os passos agrupados por finalidade"><figcaption><p>Todos os passos, agrupados por finalidade</p></figcaption></figure>

| Passo | Definições | Exemplo de entrada → saída |
| --- | --- | --- |
| **Change case** | UPPERCASE, lowercase, Title Case, Capitalise first | `inv-4711` → `INV-4711` |
| **Trim** | side (both, left, right); characters (em branco = espaço) | `··4711·` → `4711`; com os caracteres `0` e side left: `004711` → `4711` |
| **Pad** | length, fill character, side | length 10, `0`, left: `4711` → `0000004711` |
| **Truncate** | maximum length | 10: `ABCDEFGHIJKL` → `ABCDEFGHIJ` |
| **Affix** | add prefix, add suffix, strip prefix, strip suffix; text | add prefix `INV-`: `4711` → `INV-4711`; strip prefix `Art.-Nr.` : `Art.-Nr. 4711` → `4711` |
| **Sanitise** | keep only (alphanumeric, letters, digits, alphanumeric + space) ou strip given characters | keep alphanumeric: `DE 123.456.789` → `DE123456789` |
| **Take a slice** | start, length ou end | start 0, length 4: `2026-09-29` → `2026` |
| **Extract** | pattern, grupo de captura | pattern `PO[- ]?(\d+)`, group 1: `Order PO-45001234` → `45001234` |
| **Find & replace** | pattern, replace with, count (0 = todos) | pattern `\s+`, replace with um espaço: `ACME····GmbH` → `ACME·GmbH` |
| **Map values** | mappings (from → to), value when no match (em branco = manter a entrada), ignore case | `STK → PCE`: `stk` → `PCE` |
| **Reformat date** | output pattern (`%d.%m.%Y`, `%m/%d/%Y`, `%Y-%m-%d`, `%d %b %Y`) | `%d.%m.%Y`: `2026-09-29` → `29.09.2026` |
| **Format number** | locale (de\_DE, en\_US, en\_GB, fr\_FR), mín. e máx. casas decimais | de\_DE, 2 casas decimais: `1234.5` → `1234,50` |
| **Fix value** | o valor | escreve sempre o valor, independentemente do que o campo continha |
| **Clear** | – | esvazia o campo |

**Capitalise first** transforma `hELLO wORLD` em `Hello world`; **Title Case** transforma-o em `Hello World`. Ambos os modos convertem as letras restantes em minúsculas.

As regras **Table rows** usam dois passos diferentes, que atuam sobre linhas em vez de valores:

| Passo | Efeito |
| --- | --- |
| **Clear all rows** | elimina todas as linhas extraídas. As linhas adicionadas por um passo posterior subsistem. |
| **Add a row** | adiciona uma linha **depois da última linha** ou **antes da primeira linha**. Para cada coluna, escolha **Value** (um valor fixo) ou **Field** (o valor de um campo de formulário do cabeçalho). As colunas que omitir ficam vazias. |

{% hint style="info" %}
**Reformat date** espera a data tal como o DocBits a armazena internamente (`YYYY-MM-DD`). Aplique-o ao próprio campo, não a um texto que já contém uma data formatada.
{% endhint %}

### Live preview

A pré-visualização em tempo real executa a regra sobre uma amostra enquanto a constrói:

* **Sample input** — introduza um valor como viria do documento. Para regras de tabela de dados, introduza o número de linhas extraídas (**Sample table**) e os valores dos campos que as novas linhas leem (**Row source values**).
* **Condition values** — para regras com uma condição, introduza os valores dos campos da condição. A pré-visualização mostra **Conditions match — rule runs** ou **Conditions do not match — rule is skipped**.
* Abaixo, vê o valor após **cada passo** e o resultado final que seria gravado ("invoice\_id → INV-230620-03A", ou "unchanged").

**Espaços nos valores de amostra:** o `·` abaixo representa um espaço normal. Os marcadores tornam a entrada legível; introduza espaços reais em **Sample input**.

| Passo | Amostra de entrada (espaços mostrados como `·`) | Resultado |
| --- | --- | --- |
| Trim, dos dois lados | `··4711·` | `4711` |
| Find & replace: `\s+` com um espaço | `ACME····GmbH` | `ACME·GmbH` |

Trim remove os espaços nas extremidades; não colapsa os espaços entre palavras. Em Find & replace, introduza um espaço real em **Replace with**.

Nada é gravado enquanto utiliza a pré-visualização. Clique em **Save** para guardar a regra.

## Exemplos

### Limpar o número de fatura de um fornecedor

Header field **Invoice Number** · apenas quando _Supplier ID is HP0000278_ · Trim → Change case UPPERCASE → Affix add prefix `INV-`. Amostra `··230620-03a·` → `INV-230620-03A` (`·` = um espaço). Ver a captura de ecrã da pipeline acima.

### Mapear códigos de unidade

Table column **INVOICE\_TABLE / UNIT** · sempre · Trim → Map values `STK → PCE`, `KG → KGM`, `Std → HUR`, **Ignore case when matching** ativo, valor em caso de não correspondência em branco (manter a entrada).

<figure><img src="../../../../../.gitbook/assets/s150-transformation-column-value-map.png" alt="Value mapping for a table column in the transformation editor."><figcaption><p>Mapeamento de valores para uma coluna de tabela de dados no editor de transformação.</p></figcaption></figure>

### Uma única linha de total para um fornecedor correspondido pelo total

Table rows **INVOICE\_TABLE** · apenas quando _Supplier ID is HP0000278_ · Clear all rows → Add a row with `POSITION` = value `001`, `QUANTITY` = value `1`, `NET_AMOUNT` = field _Total Net Amount_.

<figure><img src="../../../../../.gitbook/assets/s150-transformation-add-row-columns.png" alt="Unsaved transformation step to add a table row."><figcaption><p>Passo de transformação não guardado para adicionar uma linha à tabela de dados.</p></figcaption></figure>

A ordem é importante: **Clear all rows** tem de vir **antes** de **Add a row**. O construtor avisa se não for o caso ("Clear all rows runs after Add a row …") e avisa também se um passo **Add a row** não for precedido de **Clear all rows**, porque a regra acrescentaria então outra cópia da linha em cada gravação. Combine esta regra com uma regra de PO matching baseada no total que esteja ativa para documentos com uma linha.

### Preencher a ordem de compra a partir do campo do número da fatura

Header field **Purchase Order** · apenas quando _Purchase Order is empty_ · **Read from** _Invoice Number_ → Trim → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-po-from-invoice-number.png" alt="The rule builder for the rule that fills Purchase Order from Invoice Number, with the live preview"><figcaption><p>A regra e a sua pré-visualização em tempo real: <code>po-4711</code> torna-se <code>PO-4711</code> em <code>purchase_order</code>. Regra de exemplo com um valor de amostra.</p></figcaption></figure>

Alguns fornecedores imprimem o número da encomenda onde a extração espera o número da fatura. Então **Invoice Number** contém o número de PO e **Purchase Order** está vazio, e o matcher de ordens de compra não encontra nada para corresponder. Esta regra copia o valor antes de o matching começar. Um documento com exatamente este problema pode passar de _não correspondido_ a _totalmente correspondido_ depois de ser gravado com a regra. A regra só é executada enquanto **Purchase Order** estiver vazio, pelo que nunca substitui um número extraído corretamente.

### Tornar os números de artigo comparáveis para o PO matching

Table column **INVOICE\_TABLE / ITEM\_NUMBER** · sempre · Affix: strip prefix `Art.-Nr.` → Sanitise: keep alphanumeric → Change case UPPERCASE.

<figure><img src="../../../../../.gitbook/assets/transformation-item-number-compare.png" alt="The rule builder for the item number rule with the live preview"><figcaption><p>A pré-visualização em tempo real mostra cada passo: <code>Art.-Nr. ab-12/3</code> torna-se <code>AB123</code></p></figcaption></figure>

Se a fatura contém `Art.-Nr. ab-12/3` e a ordem de compra tem `AB123`, as linhas não correspondem. A regra converte o valor da fatura para a forma da ordem de compra. Verifique a forma usada pelas suas ordens de compra e adapte os passos.

### Mais exemplos

| Objetivo | Âmbito | Condição | Passos |
| --- | --- | --- | --- |
| Remover espaços e pontos do NIF | Header _Supplier Tax ID_ | sempre | Sanitise: keep alphanumeric |
| Remover o prefixo do artigo | Column _ITEM\_NUMBER_ | sempre | Affix: strip prefix `Art.-Nr.` |
| Números de fornecedor com 10 dígitos | Header _Supplier ID_ | sempre | Trim → Pad length 10 com `0`, left |
| Extrair o número de PO de um texto de referência | Header _Purchase Order_, com leitura de outro campo | only when _Purchase Order is empty_ | Extract `PO[- ]?(\d+)`, group 1 |
| Usar sempre uma única moeda para um fornecedor | Header _Currency_ | only when _Supplier ID is 10040_ | Fix value `CHF` |
| Remover um valor extraído incorretamente | Header _Discount Term_ | only when _Supplier ID is 20723_ | Clear |
| Base de preço por unidade | Column _UNIT\_PRICE\_PER_ | only when _row.UNIT\_PRICE\_PER is empty_ | Fix value `1` |
| Encaminhar fornecedores para uma sub-organização | Routing | _Supplier ID is one of_ `10040, 10041` | assign a fixed sub-organisation |
| Remover os zeros à esquerda do número de PO | Header _Purchase Order_ | sempre | Trim characters `0`, side left |
| Manter apenas os dígitos do número de PO | Header _Purchase Order_ | sempre | Sanitise: keep digits only (`PO-45001234` → `45001234`) |
| Cortar uma referência de PO demasiado longa | Header _Purchase Order_ | only when _Supplier ID is 20723_ | Truncate to 10 characters |
| Adicionar ao número de PO o prefixo que o seu ERP espera | Header _Purchase Order_ | only when _Supplier ID is 10040_ | Affix: add prefix `4500` |
| Gravar os montantes como o seu ERP os lê | Header _Total Amount_ | sempre | Format number, locale `de_DE`, 2 casas decimais |
| Remover espaços dentro dos números de artigo | Column _ITEM\_NUMBER_ | sempre | Sanitise: strip the characters (space) |
| Usar maiúsculas nos números de artigo | Column _ITEM\_NUMBER_ | sempre | Change case UPPERCASE |
| Enviar POs de uma fábrica para uma sub-organização | Routing | _Purchase Order starts with_ `4500` | assign a fixed sub-organisation |

## Regras de Routing (sub-organização)

Uma regra **Routing** não altera um campo. Marca um atributo no documento quando as suas condições correspondem — atualmente a **sub-organização**. Escolha **Assign a fixed sub-organisation** e selecione-a na lista, ou **Map from a field** para mapear valores de um campo extraído para sub-organizações. O documento passa então a pertencer a essa sub-organização, com os seus utilizadores, permissões e definições. Um valor que não seja uma sub-organização válida nunca é gravado.

## Quando as regras são executadas

* **Durante o processamento**, após a extração, com uma passagem adicional após o lookup de dados mestre para as regras que têm **Also run after master data lookup** ativado. Uma regra de execução única com essa opção fica retida durante a passagem posterior à extração; se o lookup for ignorado, uma passagem posterior ainda pode aplicá-la. A ordem relativa dos scripts depende do seu gatilho.
* Em **cada gravação** do documento em que os dados extraídos foram alterados. As regras sem **Run only once per document** são aplicadas novamente de cada vez.
* Numa mesma passagem, as regras são executadas nesta ordem: as regras **Header** e **Field group** em conjunto (por prioridade) → **Routing** → **Table rows** → **Table column**. Uma regra de coluna aplica-se, por isso, também às linhas que uma regra de tabela de dados acabou de adicionar. Dentro de um âmbito, as regras são executadas por prioridade e depois pela chave da regra. A ordem da lista na página de definições (prioridade em todos os âmbitos) não é, por isso, a ordem de execução entre âmbitos.

### Quando várias regras escrevem o mesmo destino

O DocBits não pára na primeira regra que corresponde. **Todas as regras cuja condição corresponde são executadas**, uma a seguir à outra, e cada uma escreve o seu destino. Se duas regras escrevem o mesmo campo, a que é executada depois substitui o resultado da anterior. Prefira uma regra por destino ou defina a prioridade (arrastar e largar) de modo que a regra que deve prevalecer seja executada em último lugar.

### Erros

* Se a condição de uma regra não puder ser avaliada, a regra conta como **não correspondente** e é ignorada; o erro é escrito nos registos.
* Se uma expressão regular num passo **Extract** ou **Find & replace** demorar demasiado, o DocBits interrompe-a e deixa o valor **inalterado**.

### Execução única e idempotência

A maioria dos passos dá o mesmo resultado quando é executada sobre a sua própria saída — limpar um valor já limpo, mapear `PCE` novamente, adicionar um prefixo que já existe. Estas regras podem ser executadas em segurança em cada gravação.

O editor atual trata **Take a slice**, **Extract** e **Find & replace** como passos dependentes da posição e exige **Read from another field**, para que a sua entrada fique separada do destino. **Run only once per document** não remove esta restrição. Quando o requisito é uma substituição condicional de prefixo, use os [dois passos Affix no exemplo do prefixo de PO](correct-po-number-ocr-error.md).

## As regras de transformação e o PO matching

As regras são executadas **antes** do PO matching, para poderem preparar exatamente o que o matcher lê:

| O matcher lê | Uma regra pode | Exemplo |
| --- | --- | --- |
| O número da ordem de compra no cabeçalho | copiá-lo de outro campo, extraí-lo de um texto, remover prefixos e zeros à esquerda | [Preencher a ordem de compra a partir do campo do número da fatura](#preencher-a-ordem-de-compra-a-partir-do-campo-do-numero-da-fatura) |
| Os números de artigo das linhas | remover prefixos, remover caracteres especiais, unificar as maiúsculas/minúsculas | [Tornar os números de artigo comparáveis](#tornar-os-numeros-de-artigo-comparaveis-para-o-po-matching) |
| Os códigos de unidade | mapear os códigos do fornecedor para os seus | [Mapear códigos de unidade](#mapear-codigos-de-unidade) |
| O número de linhas | colapsar as linhas numa única linha de total | [Uma única linha de total](#uma-unica-linha-de-total-para-um-fornecedor-correspondido-pelo-total) |

As regras de tabela de dados e as regras de coluna alteram o que o matcher de PO vê:

* Uma regra de tabela de dados que **reconstrói** linhas (por exemplo, limpar todas as linhas e adicionar uma linha de total) mantém uma correspondência de ordem de compra existente desde que produza **novamente as mesmas linhas** — os valores são comparados pelo significado, pelo que `1.0` e `1.00` são a mesma linha. As linhas mantêm a sua identidade e a correspondência sobrevive a cada gravação.
* Se uma regra **substituir ou remover linhas que foram correspondidas**, a correspondência não pode ser mantida. O documento regista então qual regra a eliminou, o ecrã Purchase Order Matching apresenta isso como motivo ("_The PO match could not be saved: the transformation rule "…" rebuilt the table_") e os administradores recebem uma ligação para a regra. O **histórico de correspondência** do documento mostra um passo _Transformation rules_ antes da primeira etapa de correspondência, com as regras que foram executadas.
* O número de linhas após as regras é o que contam as [condições de ativação](../more-settings/purchase-order/purchase-order-matching-rules.md#condicoes-de-ativacao) das regras de correspondência. Uma regra que colapsa uma fatura em **uma** só linha apenas faz sentido em conjunto com uma regra baseada no total que esteja ativa para documentos com uma linha (`[[count(table_lines)]] >= 1`).

## Registos

Com **Log execution** ativo, cada aplicação da regra é escrita em **Document Types → (document type) → Logs**, com o resultado (applied, no change, skipped), o documento e — para as regras ignoradas — o rasto da condição que explica o motivo. Consulte [Registos de Execução de Regras](../rule-execution-logs.md) e [Ler o rastreamento da condição](../rule-conditions-applies-when.md#ler-o-rastreamento-da-condicao-nos-logs).

## Boas práticas

* **Um objetivo por regra.** "Clean up invoice number" e "Map unit codes" são duas regras, não uma.
* **Construa com a pré-visualização em tempo real**, usando valores reais copiados de documentos, incluindo os invulgares (espaços, minúsculas, prefixos).
* **Limite as regras específicas de fornecedores com uma condição**, em vez de as deixar aplicar-se a tudo.
* **Prefira passos idempotentes.** Use a execução única apenas onde for necessária.
* **Vigie a correspondência da ordem de compra** depois de adicionar regras de tabela de dados; verifique o histórico de correspondência de alguns documentos.
* **Desative o Log execution** quando a regra funcionar.

## Resolução de problemas

| Sintoma | O que verificar |
| --- | --- |
| A regra não alterou nada | Está ativa e a funcionalidade está ativada para o tipo de documento? A condição é verdadeira para este documento (valor exato, incluindo espaços e maiúsculas/minúsculas)? Já foi aplicada ao documento uma regra **run once**? Verifique o rasto do registo. |
| O valor volta a mudar em cada gravação | Verifique os passos e as suas condições. Os passos dependentes da posição exigem um campo de origem separado no editor atual; Run only once não remove essa restrição. |
| Uma tabela de dados ganha mais uma linha em cada gravação | Um passo **Add a row** sem **Clear all rows** antes dele. Adicione primeiro o passo de limpeza ou ative a execução única. |
| A correspondência da ordem de compra perde-se após gravar | Uma regra de tabela de dados substituiu as linhas correspondidas. O motivo indicado no documento identifica a regra; faça a regra reproduzir as mesmas linhas ou defina-a para execução única. |
| Uma regra de correspondência nunca é executada após a transformação | A regra alterou o número de linhas; ajuste a condição de ativação da regra de correspondência. |
| A regra precisa de um valor dos dados mestre do fornecedor, mas este continua vazio | Ative **Also run after master data lookup**. |
| Um campo tem um valor diferente do que a regra deveria escrever | Outra regra pode escrever o mesmo destino mais tarde. Verifique a ordem na lista (número de classificação) e a ordem de execução por âmbito; a regra posterior prevalece. |
| Uma data não é reformatada | Reformat date espera `YYYY-MM-DD` como entrada. |

## Conteúdo relacionado

* [Rule Conditions (Applies when)](../rule-conditions-applies-when.md) — as condições em detalhe
* [Custom Validation Rules](../custom-validation-rules.md) — verificar os valores transformados
* [Layout Selection Rules](../layout-manager/layout-selection-rules.md) — escolher o layout que um documento utiliza
* [Regras de PO matching](../more-settings/purchase-order/purchase-order-matching-rules.md)

## Formação prática detalhada

[Regras de transformação: exemplos práticos](complete-practical-guide.md) reúne entradas e resultados testados por passo, contraexemplos, os limites da pré-visualização e nove breves tutoriais em vídeo.

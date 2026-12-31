# Regras de Validação Personalizadas

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/custom-validation-rules/5a99e5f42b9c/pt.mp4" %}

[Legendas em português (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/custom-validation-rules/5a99e5f42b9c/pt.vtt)

## Visão Geral

As regras de validação personalizadas permitem que um administrador defina **suas próprias verificações** nos dados que o DocBits extrai de um documento — sem escrever um script e sem esperar por uma alteração no produto.

Uma regra responde a três perguntas:

1. **Onde** o problema é exibido? Em um campo de cabeçalho ou em uma célula de uma linha de tabela.
2. **Quando** a regra se aplica? Sempre, ou somente para documentos (ou linhas) que atendem a uma condição — veja [Condições da Regra (Applies when)](rule-conditions-applies-when.md).
3. **O que** deve ser verdadeiro? Um campo deve estar preenchido, corresponder a um formato, estar em um intervalo, corresponder a uma lista, ser comparado corretamente com outro campo ou fechar a soma.

Quando a verificação falha, o DocBits marca o campo ou a célula na **tela de validação** e exibe a sua mensagem — exatamente como uma verificação nativa. Com a severidade **Erro**, o documento não pode ser validado até que o problema seja corrigido. Com **Aviso**, o documento também fica retido, mas o usuário pode liberá-lo reconhecendo a mensagem no campo, sem alterar o valor — veja [Confirmar um aviso na tela de validação](custom-validation-rules.md#confirmar-um-aviso-na-tela-de-validacao).

As regras são definidas por **tipo de documento** e são executadas em todos os documentos desse tipo: durante o processamento e sempre que o documento é salvo.

Todos que podem abrir as configurações podem ler as regras e testá-las. Criar, editar, ativar, importar e excluir regras exige um **administrador da organização**; os demais usuários recebem o erro "organization administrator required".

### Problemas que elas resolvem

| Requisito de negócio                                         | Sem regras personalizadas              | Com uma regra personalizada                                                                       |
| ------------------------------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------------------------------- |
| Faturas alemãs acima de 250 EUR devem exibir o número de identificação fiscal do fornecedor | um script, ou os usuários precisam se lembrar | **Obrigatório** em Supplier Tax ID, _applies when_ a origem é DE e o valor total é maior que 250 |
| Os números de fatura de um fornecedor sempre têm o formato `INV-123456`   | erros de digitação chegam ao ERP                    | **Padrão** `^INV-\d{6}$` em Invoice Number para esse fornecedor                                     |
| Toda linha de artigo precisa de uma quantidade maior que zero               | linhas com quantidade 0 são exportadas     | **Faixa** (mínimo 0.01) na coluna Quantity                                                   |
| A data de vencimento não pode ser anterior à data da fatura             | execuções de pagamento incorretas                     | **Comparar campos**: Due Date igual ou posterior a Invoice Date                                             |
| As linhas devem somar o valor líquido                      | apenas a verificação nativa fixa          | **Fórmula** `sum(row.NET_AMOUNT) == header.total_net_amount` com a sua própria tolerância              |
| Somente moedas que o seu ERP conhece são permitidas                   | erros de exportação no ERP               | **Lista de Valores** em Currency                                                                    |
| Sinalizar valores incomuns sem forçar uma correção             | um script, ou os usuários precisam se lembrar | qualquer regra com a severidade **Aviso** — o usuário confirma o valor com **Acknowledge**         |

## Ativar as regras de validação personalizadas

As regras de validação personalizadas são ativadas **por tipo de documento**. Não existe uma chave geral para toda a organização.

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, clique no ícone de **configurações** (engrenagem).
3. Abra a seção **Regras de Validação Personalizadas** e ative o alternador.
4. Clique em **Gerenciar regras de validação** para abrir a lista de regras.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pt.png" alt="Opções de layouts, regras de validação personalizadas e regras de transformação"><figcaption><p>Ative Regras de Validação Personalizadas e clique em Gerenciar regras de validação para ver as regras desse tipo de documento.</p></figcaption></figure>

A partir de agora, o cartão do tipo de documento também mostra um link **Validation Rules** e um link **Logs** para os registros de execução.

<figure><img src="../../../../.gitbook/assets/doc-types-rules-links.png" alt="The document type card with the Validation Rules link"><figcaption><p>Os links no cartão do tipo de documento</p></figcaption></figure>

{% hint style="warning" %}
**O alternador altera a forma como as verificações de valores são executadas.** Enquanto as regras de validação personalizadas estiverem ativadas para um tipo de documento, as verificações de valores são realizadas por regras: a verificação dos totais ("valor total = valor líquido + valor do imposto") volta como uma **regra padrão do sistema ativa** (`totals_sum_check_us` / `totals_sum_check_eu`), portanto você não precisa recriá-la. As verificações de valor de linha / desconto (`line_total_math*`) são regras padrão do sistema **inativas** por padrão; ative a que se ajusta aos seus documentos se você depende dela. Consulte [Regras padrão do sistema](custom-validation-rules.md#catalogo-de-regras-padrao-do-sistema). Todas as outras validações de campo (campos obrigatórios, formatos, dados mestres) continuam sendo executadas.
{% endhint %}

## A lista de regras

**Document Types → (document type) → Validation Rules** lista todas as regras do tipo de documento.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207.png" alt="The Custom Validation Rules list with the Field group level filter, the Import and Export buttons and the open row menu of a rule"><figcaption><p>A lista de regras: filtre por nível e estado, Import e Export na barra de ferramentas e o menu da linha com Edit, Duplicate, Export e Delete.</p></figcaption></figure>

Cada cartão mostra o nome e a descrição da regra, além dos selos de seu **nível** (Header / Line / Table / Field group), **severidade** (Error / Warning), do **campo** ao qual o erro está associado e de sua **origem**. Use o interruptor à direita para ativar ou desativar uma regra e o menu **⋮** para editá-la, duplicá-la, exportá-la ou excluí-la. Filtre a lista por nível (**All / Header / Line / Table / Field group**) e por estado (**All / Active / Inactive**), ou pesquise nela. Cada cartão também mostra quem alterou a regra por último e quando. O interruptor é salvo imediatamente.

A barra de ferramentas tem botões **Import** e **Export**. Export grava as regras do tipo de documento em um arquivo; Import lê esse arquivo para o mesmo tipo de documento ou para outro tipo de documento ou organização. O menu **⋮** de uma regra também oferece **Export** para essa regra individual. Verifique as regras importadas com **Regra de teste** antes de depender delas.

### Regras System default, Customized e Custom

| Origem             | O que é                                                           | O que você pode fazer                                                                                                                                                                                                 |
| ------------------ | -------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **System default** | Uma regra fornecida com o DocBits para todas as organizações.                   | Ela não pode ser editada diretamente — o construtor exibe "This is a system default rule and cannot be edited." Clique em **Customize** para criar sua própria cópia editável, ou desative-a para que deixe de valer para a sua organização. |
| **Customized**     | Uma regra padrão do sistema que a sua organização alterou ou desativou. | Edite-a como uma regra própria. **Reset to Default** exclui a sua cópia e restaura a original.                                                                                                                |
| **Custom**         | Uma regra criada pela sua organização.                                    | Editar, **Duplicate**, **Delete**.                                                                                                                                                                                |

As alterações nas regras padrão do sistema nunca afetam outras organizações.

### Catálogo de regras padrão do sistema

O DocBits fornece estas regras padrão do sistema para o tipo de documento Invoice (várias também são fornecidas para outros tipos de documento, como notas de crédito). Ative as de que você precisa; Active significa que a regra é executada sem nenhuma ação sua.

| Chave da regra | Verifica | Estado padrão |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Valor total = valor líquido + valor do imposto (tolerância 0.05 / 0.10; ignorada para documentos eletrônicos) | **Active** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Total da linha = quantidade × preço unitário, com as variantes de desconto | Inactive |
| `lines_sum_matches_net` | As linhas somam o valor líquido (Warning) | Inactive |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Formato do número de identificação fiscal alemão (IVA), formato do IBAN SEPA, taxas de imposto alemãs permitidas | Inactive |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilidade de datas | Inactive |
| `line_quantity_positive` | Quantidade maior que zero nas linhas | Inactive |

## Criar uma regra

Clique em **Nova regra**. O construtor tem três etapas. **Regra de teste** e **Salvar** ficam no canto superior direito. **Salvar** armazena a regra e a ativa imediatamente; desative-a na lista se ela ainda não deve ser executada.

### Etapa 1 — Nome e escopo

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-pt.png" alt="Primeira etapa de uma regra para um campo de cabeçalho"><figcaption><p>Escolha o nível da regra e a gravidade. O nível determina quais valores a regra pode ler e onde a mensagem aparece.</p></figcaption></figure>

| Configuração                            | O que faz                                                                                                                                                                      |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Nível da regra**                     | O que a regra observa e onde o erro é exibido — veja [Níveis da regra](custom-validation-rules.md#niveis-da-regra).                                                                  |
| **Gravidade**                       | **Erro** marca o campo como inválido e bloqueia a validação até que o valor seja corrigido. **Aviso** também retém o documento, mas o usuário pode liberá-lo com **Acknowledge** na tela de validação sem alterar o valor. |
| **Rule Name**                      | Exibido na lista, nos registros e para os administradores. Faça com que descreva a regra ("Supplier tax ID required for German invoices").                                                 |
| **Rule key**                       | Uma chave técnica gerada a partir do nome. Ela permanece a mesma quando você renomeia a regra mais tarde. Clique no lápis para escolher a sua própria chave antes do primeiro salvamento; depois disso, ela fica fixa. |
| **Description**                    | Explicação opcional para outros administradores.                                                                                                                                    |
| **Table name**                     | _Somente Table line._ A tabela cujas linhas são verificadas, por exemplo `INVOICE_TABLE`.                                                                                                 |
| **Attach error to field / column** | O campo (ou, para linhas de tabela, a coluna) que exibe o erro na tela de validação.                                                                                        |
| **Log execution**                  | Grava uma entrada de registro por avaliação, incluindo o motivo pelo qual a regra se aplicou ou não. Veja [Registros de execução de regras](rule-execution-logs.md).                                                          |

#### Níveis da regra

| Nível            | Executa                                            | O erro é exibido em           | Pode ler                                                                         | Regra típica                                         |
| ---------------- | ----------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- | ---------------------------------------------------- |
| **Campo de cabeçalho** | uma vez por documento                               | um campo de cabeçalho              | `header.*`, `doc.*`                                                              | "Supplier tax ID is required for German invoices"    |
| **Linha da tabela**   | uma vez para cada linha da tabela selecionada        | a célula da linha que falhou | `row.*` (a linha atual), `header.*`, `doc.*`                                   | "Quantity must be greater than zero"                 |
| **Tabela inteira**  | uma vez por documento, olhando todas as linhas em conjunto | um campo de cabeçalho              | totais sobre as linhas (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "The line net amounts must add up to the net amount" |
| **Grupo de campo**  | uma vez para cada instância de um grupo de campos       | a instância do grupo de campos    | os campos do grupo (`group.*`), `header.*`, `doc.*`                         | uma verificação que se aplica a cada instância de um grupo de campos repetido |

As regras **Tabela inteira** oferecem apenas a verificação **Fórmula**; as demais verificações não estão disponíveis nesse nível. Para uma regra **Grupo de campo**, a etapa 1 exibe um seletor **Grupo de campo** (a regra é listada com o selo *Field group · name*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-pt.png" alt="Nível Grupo de campo com a lista de grupos vazia"><figcaption><p>A lista fica vazia se nenhum layout desse tipo de documento tiver um grupo de campos que possa se repetir.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-pt.png" alt="Regra para a coluna QUANTITY da tabela INVOICE_TABLE"><figcaption><p>Selecione a tabela e a coluna em que o erro deve aparecer. Neste exemplo, a coluna é a de quantidade.</p></figcaption></figure>

### Etapa 2 — Aplica-se quando <a id="etapa-2-applies-when"></a>

Decida se a regra é executada para todos os documentos ou apenas para alguns. Deixe em branco para verificar todos os documentos. Caso contrário, adicione linhas de condição — por exemplo "Document Origin is Deutsch" e "Total Amount greater than 250" — e combine-as com **All** / **ANY** e grupos aninhados.

<figure><img src="../../../../.gitbook/assets/applies-when-nested-example.png" alt="An Applies when condition"><figcaption><p>A verificação só é executada para documentos alemães acima de 250 com EUR ou sem moeda</p></figcaption></figure>

Para regras Table line, a condição também pode usar as colunas da linha atual, e é avaliada **linha por linha**: linhas que não correspondem simplesmente não são verificadas.

<figure><img src="../../../../.gitbook/assets/applies-when-row-condition.png" alt="A row condition"><figcaption><p>Somente linhas de artigo (linhas com um número de item) são verificadas</p></figcaption></figure>

As condições são explicadas em detalhes — cada campo, operador e regra de comparação, com muitos exemplos — em [Condições da Regra (Applies when)](rule-conditions-applies-when.md). Uma condição no cabeçalho ou na tabela inteira também pode consultar o texto do próprio documento (campos **Document text** como _Document Content_ e _First Page Content_, marcados como **Slower**) — veja [Document text](rule-conditions-applies-when.md#document-text-doc).

### Etapa 3 — Verificação: o que deve ser verdadeiro

Escolha uma verificação. As configurações abaixo dos cartões mudam conforme a verificação que você escolher.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-pt.png" alt="Sete tipos de verificação com a opção Obrigatório selecionada"><figcaption><p>Escolha Obrigatório para verificar se o campo contém um valor. Essa verificação não exige outros ajustes.</p></figcaption></figure>

#### Obrigatório — o campo deve ter um valor <a id="required-o-campo-deve-ter-um-valor"></a>

Falha quando o campo está vazio (ausente ou contendo apenas espaços). Nenhuma configuração adicional.

Use-a junto com **Applies when** para tornar um campo **obrigatório condicionalmente**. Um campo que deve estar sempre preenchido é melhor configurado como campo obrigatório nas configurações do campo.

> _Supplier Tax ID is required_ — aplica-se quando _Document Origin is Deutsch_ e _Total Amount greater than 250_.

#### Fórmula — os valores devem fechar a soma <a id="formula-os-valores-devem-fechar-a-soma"></a>

Uma comparação aritmética. A expressão contém exatamente **uma** comparação (`==`, `!=`, `>`, `>=`, `<`, `<=`); ambos os lados podem usar `+ - * /`, números, parênteses e referências a campos.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-pt.png" alt="Fórmula para conferir o valor líquido da fatura com a soma dos valores líquidos das linhas"><figcaption><p>A tolerância é de 0,05. Se a diferença for maior, a mensagem de erro mostrará o valor calculado no lugar de {actual} e o esperado no lugar de {expected}.</p></figcaption></figure>

* Clique nos chips abaixo da expressão para inserir funções e prefixos de campo: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Enquanto você digita um nome de campo, uma lista de campos correspondentes é aberta.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` funcionam sobre todas as linhas e estão disponíveis somente no nível **Tabela inteira**. `count()` conta as linhas em que a coluna está preenchida.
* `default(header.discount, 0)` usa `0` quando o campo está vazio; `coalesce(header.a, header.b, 0)` usa o primeiro valor preenchido.
* **Tolerance**: para `==` e `!=`, diferenças até esse valor contam como iguais. Use `0.01` ou `0.05` para absorver arredondamentos. Não tem efeito sobre `<`, `>`, `<=` e `>=`.
* Valores vazios ou ilegíveis contam como `0`. Uma divisão por zero ignora a regra em vez de gerar um erro.
* Na mensagem de erro, `{actual}` é substituído pelo resultado do lado esquerdo e `{expected}` pelo resultado do lado direito.

Exemplos:

| Finalidade                                    | Nível        | Expressão                                                                 | Tolerance |
| ------------------------------------------ | ------------ | -------------------------------------------------------------------------- | --------- |
| Totais do cabeçalho consistentes               | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01      |
| As linhas somam o valor líquido             | Whole table  | `sum(row.NET_AMOUNT) == header.total_net_amount`                           | 0.05      |
| Valor da linha = quantidade × preço unitário        | Table line   | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`                          | 0.01      |
| Imposto não superior a 19 % do valor líquido | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19`                | –         |
| Pelo menos uma linha                          | Whole table  | `count(row.ITEM_NUMBER) >= 1`                                              | 0         |

#### Padrão — corresponder a um formato / regex <a id="pattern-corresponder-a-um-formato-regex"></a>

O valor deve corresponder a uma **expressão regular**. A expressão pesquisa dentro do valor, portanto ancore-a com `^` (início) e `$` (fim) quando o valor inteiro precisar corresponder. Marque **Case-insensitive match** se maiúsculas e minúsculas não importarem.

| Formato                                             | Expressão regular               |
| -------------------------------------------------- | -------------------------------- |
| `INV-` seguido de seis dígitos                      | `^INV-\d{6}$`                    |
| Número de identificação fiscal alemão                                      | `^DE\d{9}$`                      |
| Pedido de compra começando com 45 e com 10 dígitos | `^45\d{8}$`                      |
| Somente dígitos                                        | `^\d+$`                          |
| IBAN (verificação aproximada)                                 | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Faixa — entre mínimo e máximo <a id="range-entre-minimo-e-maximo"></a>

O valor deve ser um número entre **Minimum** e **Maximum** (ambos incluídos). Preencha um ou ambos. Um valor que não é um número falha. Valores formatados como `1.234,56` são compreendidos.

Os próprios limites são digitados como números simples: um sinal opcional e dígitos, com vírgula aceita como separador decimal (`0,5`). Separadores de milhar, expoentes e palavras são recusados ao salvar, com uma dica de que o limite não é um número. Preencha pelo menos um limite, porque um intervalo sem um mínimo e sem um máximo não é salvo, e mantenha o mínimo igual ou abaixo do máximo.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-pt.png" alt="Verificação de faixa com mínimo de 0,01 e sem máximo definido"><figcaption><p>O DocBits verifica cada linha da tabela. Uma quantidade inferior a 0,01 gera um erro.</p></figcaption></figure>

#### Comparar campos — por exemplo, vencimento ≥ data da fatura <a id="compare-fields-por-exemplo-vencimento-data-da-fatura"></a>

Compara o valor de um campo com outro campo, com **hoje** ou com um valor fixo, usando _equal to_, _not equal to_, _greater than_, _less than_, _on or after (≥)_ ou _on or before (≤)_. Números são comparados como números e datas como datas.

* Due Date **on or after (≥)** Invoice Date
* Invoice Date **on or before (≤)** today — nenhuma fatura com data no futuro
* Discount **less than** 100

#### Valores permitidos — de uma lista fixa <a id="allowed-values-de-uma-lista-fixa"></a>

O valor deve ser um dos valores que você digitar, **um valor por linha**. Opcionalmente, sem diferenciar maiúsculas de minúsculas. Bom para listas curtas e estáveis (`EUR`, `CHF`, `USD`).

#### Lista de Valores — de uma LOV nomeada <a id="list-of-values-de-uma-lov-nomeada"></a>

Como _Valores permitidos_, mas os valores vêm de uma **Lista de Valores** compartilhada, gerenciada em **Configurações → Processamento de documentos → Lista de Valores**. Escolha a lista em vez de digitá-la novamente; quando a lista muda, a regra passa a usar os novos valores (após um pequeno atraso de cache). Contam apenas os valores das entradas da lista, não os rótulos.

{% hint style="info" %}
Exceto para **Obrigatório**, toda verificação **passa quando o valor está vazio**. Uma regra Pattern em Purchase Order não reclama de faturas sem pedido de compra. Se um valor vazio também for um problema, adicione uma regra Required ou limite a regra com _Applies when … is not empty_.
{% endhint %}

#### Mensagem de erro e código de erro

* **Error message shown to the processing user** — o texto na tela de validação. Diga o que está errado **e** o que fazer: "Supplier tax ID is missing. German invoices over 250 EUR must show it."
* **Error code** — um código técnico curto, por exemplo `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Ele aparece em exportações e registros e permite agrupar erros.

#### Quando um salvamento ignora um campo

Uma regra de validação precisa de uma posição na página do documento. Se um campo carrega um valor mas não tem uma posição na página, nenhuma regra pode ser associada a ele — e, nesse caso, o salvamento não informa um simples sucesso: o DocBits nomeia cada campo ignorado e diz que a regra não foi salva para ele.

Dê ao campo uma posição no modelo ou no mapeamento e salve a regra novamente.

## Testar a regra <a id="test-rule"></a>

Clique em **Regra de teste** para executar a versão atual da regra — salva ou não — em um documento. Informe um **ID do documento** ou mude para **Por documento JSON** e cole os dados extraídos. **Nothing is saved**, e o documento não é alterado.

O resultado é uma de três alternativas:

| Resultado                              | Significado                                                                                                              |
| ------------------------------------ | -------------------------------------------------------------------------------------------------------------------- |
| **Rule failed — error raised**       | A condição correspondia e a verificação falhou. A mensagem é exibida exatamente como o usuário a veria.                   |
| **Rule passed**                      | A condição correspondia e a verificação passou. Regras Table line mostram o resultado por linha ("4 of 4 checked rows passed"). |
| **Rule skipped — scope not matched** | A condição _Applies when_ era falsa para este documento, portanto nada foi verificado e nenhum erro foi gerado.            |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207.png" alt="Test rule dialog showing Rule failed with the configured error message"><figcaption><p>O documento de teste não tem número de pedido de compra: a regra falha e exibe a mensagem configurada.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207.png" alt="Test rule dialog showing Rule skipped, scope not matched"><figcaption><p>A condição Applies when não corresponde ao documento de teste, então a regra é ignorada e nenhum erro é gerado.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: per-row results"><figcaption><p>Uma regra Table line relata cada linha verificada</p></figcaption></figure>

Teste cada nova regra em pelo menos um documento que deve falhar, um que deve passar e um que deve ser ignorado.

## Quando as regras são executadas

* **During processing**, junto com as demais validações, após as regras de extração e de transformação.
* **On every save** do documento na tela de validação.
* **After a rule change**, os documentos existentes **não** são verificados novamente de uma só vez. Cada documento é verificado novamente com as novas regras na próxima vez que for salvo ou reprocessado. Documentos já exportados não são afetados.
* Regras com a severidade Error são executadas antes das regras com a severidade Warning; dentro de cada grupo, a ordem é fixada pela chave da regra. Não há configuração de prioridade. Um campo exibe **um** erro: se duas regras falharem no mesmo campo, a primeira prevalece; regras posteriores não o sobrescrevem.
* Os avisos são coletados separadamente e nunca ocultam um erro: um campo que também falha em uma regra rígida exibe apenas o erro, e não há nada a reconhecer ali.
* Se uma regra não puder ser avaliada — por exemplo, uma divisão por zero em uma fórmula — ela é ignorada. Uma regra com defeito nunca marca um documento como inválido por engano.

## Confirmar um aviso na tela de validação

Uma regra que falha com a severidade **Aviso** retém o documento da mesma forma que um erro: até que o campo seja reconhecido, o documento não pode ser validado. A diferença está no que o usuário precisa fazer.

Na tela de validação, a mensagem da regra aparece abaixo do campo, junto com o botão **Acknowledge**. Um clique confirma todos os avisos naquele campo sem alterar o valor. A mensagem é então substituída pela nota **Acknowledged. Changing the value asks again.**

A confirmação pertence ao valor para o qual foi dada. Se o usuário editar o valor, extraí-lo novamente ou o campo for verificado novamente com um resultado diferente, o aviso volta e precisa ser reconhecido outra vez. Um campo que exibe um erro rígido em vez disso não pode ser reconhecido — corrija o valor ali.

Em um documento somente leitura, o botão não é exibido, então um aviso ali precisa ser resolvido por alguém que possa editar o campo.

O botão **Acknowledge** é oferecido para campos de cabeçalho.

## Logs

Ative **Log execution** em uma regra para registrar suas avaliações. A opção vem desativada por padrão. Cada avaliação passa a aparecer em **Document Types → (document type) → Logs**, com o resultado (**passed**, **failed** ou **skipped**), o documento e o rastreamento da condição que explica o motivo. A mesma página mostra os registros das regras de transformação e de seleção de layout.

Pesquise por chave de regra, ID de regra ou documento, e restrinja a lista por tipo de regra, resultado, se a regra foi executada e por intervalo de datas. Veja [Registros de execução de regras](rule-execution-logs.md) para os filtros, as colunas, os detalhes das entradas e as observações sobre o crescimento da tabela. Desative **Log execution** novamente quando terminar de analisar a regra.

## Receitas

Copie estas regras como ponto de partida. As chaves de campos e colunas são as do tipo de documento **Invoice** padrão; ajuste-as aos seus tipos de documento.

**1. Número de identificação fiscal do fornecedor para faturas alemãs acima de 250 EUR** Campo de cabeçalho · Erro · associar a _Supplier Tax ID_ · Aplica-se quando **All**: _Document Origin_ é _Deutsch_, _Total Amount_ maior que _250_ · Verificação **Obrigatório** · Mensagem "Supplier tax ID is missing. German invoices over 250 EUR must show it." · Código `REQUIRED_CONDITIONAL`.

**2. Totais do cabeçalho fecham a soma** (uma variante mais rigorosa da regra padrão do sistema ativa `totals_sum_check_*`) Campo de cabeçalho · Erro · associar a _Total Amount_ · sempre · **Fórmula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerância `0.01` · Mensagem "Total {actual} does not equal net plus tax ({expected})."

**3. As linhas somam o valor líquido** (semelhante à regra padrão do sistema inativa `lines_sum_matches_net`) Tabela inteira · Erro · associar a _Total Net Amount_ · sempre · **Fórmula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerância `0.05` · Mensagem "Line net amounts add up to {actual}, but the invoice net amount is {expected}." · Código `LINES_HEADER_MISMATCH`.

**4. A quantidade deve ser positiva nas linhas de artigo** Linha da tabela · Erro · tabela `INVOICE_TABLE`, coluna `QUANTITY` · Aplica-se quando _row.ITEM\_NUMBER_ não está vazio · **Faixa** mínimo `0.01` · Código `OUT_OF_RANGE`.

**5. Valor da linha = quantidade × preço unitário** Linha da tabela · Aviso · coluna `NET_AMOUNT` · sempre · **Fórmula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerância `0.01`.

**6. Formato do número de fatura de um fornecedor** Campo de cabeçalho · Erro · _Invoice Number_ · Aplica-se quando _Supplier ID_ é _20723_ · **Padrão** `^INV-\d{6}$`.

**7. Data de vencimento não anterior à data da fatura** Campo de cabeçalho · Erro · _Due Date_ · sempre · **Comparar campos** Due Date _on or after (≥)_ Invoice Date · Código `DATE_ORDER`.

**8. Nenhuma fatura com data no futuro** Campo de cabeçalho · Erro · _Invoice Date_ · sempre · **Comparar campos** Invoice Date _on or before (≤)_ today.

**9. Somente moedas aprovadas (confirmar em vez de corrigir)** Campo de cabeçalho · **Aviso** · _Currency_ · sempre · **Lista de Valores** _approved\_currencies_ · Código `VALUE_NOT_ALLOWED`. O usuário precisa reconhecer o aviso antes que o documento possa ser validado.

**10. Pedido de compra obrigatório acima de 5.000** Campo de cabeçalho · Erro · _Purchase Order_ · Aplica-se quando _Total Amount_ maior que _5000_ · **Obrigatório**.

## Melhores práticas

* **Comece como um aviso.** Como o salvamento ativa uma regra imediatamente, escolha a severidade **Aviso** para uma regra nova, acompanhe-a por alguns dias (Test rule, registros) e então mude-a para **Erro**. Os usuários não são forçados a corrigir o valor, mas ficam impedidos até reconhecerem cada ocorrência.
* **Uma regra, uma mensagem.** Várias regras pequenas com mensagens claras são mais fáceis de entender do que uma única fórmula grande.
* **Use Applies when em vez de cópias.** Uma regra com uma condição é melhor do que cinco cópias para cinco fornecedores.
* **Seja tolerante com valores monetários.** Dê sempre uma tolerância às fórmulas de valores.
* **Nomeie as regras pela regra de negócio**, não pela técnica ("Due date not before invoice date", não "Compare rule 3").
* **Desative Log execution** quando uma regra estiver funcionando; ele grava uma entrada a cada salvamento.

## Solução de problemas

| Sintoma                                     | O que verificar                                                                                                                                      |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| A regra nunca gera um erro              | O recurso está ativado para o tipo de documento e a regra está **Active**? Execute **Regra de teste** no documento: "skipped" significa que _Applies when_ era falso. |
| Um campo vazio não é relatado              | Somente **Obrigatório** relata valores vazios. Adicione uma regra Required.                                                                                       |
| As verificações de valor de linha não estão em execução      | As regras padrão do sistema `line_total_math*` estão inativas por padrão. Ative a que se ajusta ou crie uma regra Formula (receita 5). A verificação de totais é uma regra padrão do sistema ativa.                                                              |
| Uma regra alterada não tem efeito em um documento  | Os documentos são verificados novamente no próximo salvamento. Salve ou reprocesse o documento.                                                                       |
| Um Pattern corresponde a valores que não deveria      | Os padrões pesquisam dentro do valor. Ancore com `^` e `$`.                                                                                         |
| Apenas um de dois erros é exibido em um campo  | Um campo exibe apenas a primeira regra que falha (erros antes de avisos). Associe uma das regras a outro campo ou combine-as em uma única regra.                                      |
| As colunas da tabela estão ausentes em _Applies when_ | Elas estão disponíveis somente no nível **Linha da tabela**.                                                                                               |
| A regra padrão do sistema não pode ser alterada   | Clique em **Customize** para criar sua própria cópia.                                                                                                       |

## Relacionado

* [Condições da Regra (Applies when)](rule-conditions-applies-when.md) — condições em detalhes
* [Regras de Transformação](transformation-rules) — corrija valores antes que sejam validados
* [Regras de Seleção de Layout](layout-manager/layout-selection-rules.md) — escolha o layout que um documento usa
* [Definir Validação e Pontuação de Correspondência](fields/setting-validation-and-match-score.md) — configurações de validação por campo

**Como torno obrigatório o número da fatura?** · [Campos e regras](../../../../practice/50-cases.md#set-3)

# Regras de Validação Personalizadas

## Visão Geral

As regras de validação personalizadas permitem que um administrador defina **suas próprias verificações** nos dados que o DocBits extrai de um documento — sem escrever um script e sem esperar por uma alteração no produto.

Uma regra responde a três perguntas:

1. **Onde** o problema é exibido? Em um campo de cabeçalho ou em uma célula de uma linha de tabela.
2. **Quando** a regra se aplica? Sempre, ou somente para documentos (ou linhas) que atendem a uma condição — veja [Condições da Regra (Applies when)](rule-conditions-applies-when.md).
3. **O que** deve ser verdadeiro? Um campo deve estar preenchido, corresponder a um formato, estar dentro de um intervalo, corresponder a uma lista, ser comparado corretamente com outro campo ou fechar a soma.

Quando a verificação falha, o DocBits marca o campo ou a célula na **tela de validação** e exibe a sua mensagem — exatamente como uma verificação nativa. Com a severidade **Erro**, o documento não pode ser validado até que o problema seja corrigido; com **Aviso**, o documento também fica retido, mas o usuário pode liberá-lo reconhecendo a mensagem no campo, sem alterar o valor — veja [Confirmar um aviso na tela de validação](#acknowledge).

As regras são definidas por **tipo de documento** e são executadas em todos os documentos desse tipo: durante o processamento e sempre que o documento é salvo.

Todos que podem abrir as configurações podem ler as regras e testá-las. Criar, editar, ativar, importar e excluir regras exige um **administrador da organização**; os demais usuários recebem o erro "administrador da organização necessário".

### Problemas que elas resolvem

| Requisito de negócio | Sem regras personalizadas | Com uma regra personalizada |
| --- | --- | --- |
| Faturas alemãs acima de 250 EUR devem exibir o número de identificação fiscal do fornecedor | um script, ou os usuários precisam se lembrar | **Required** em Supplier Tax ID, *applies when* a origem é DE e o valor total é maior que 250 |
| Os números de fatura de um fornecedor sempre têm o formato `INV-123456` | erros de digitação chegam ao ERP | **Default** `^INV-\d{6}$` em Invoice Number para esse fornecedor |
| Toda linha de artigo precisa de uma quantidade maior que zero | linhas com quantidade 0 são exportadas | **Faixa** (mínimo 0,01) na coluna Quantity |
| A data de vencimento não pode ser anterior à data da fatura | execuções de pagamento incorretas | **Comparar campos**: Due Date na data da fatura ou depois dela (Invoice Date) |
| As linhas devem somar o valor líquido | apenas a verificação nativa fixa | **Fórmula** `sum(row.NET_AMOUNT) == header.total_net_amount` com a sua própria tolerância |
| Somente moedas conhecidas pelo seu ERP são permitidas | erros de exportação no ERP | **Lista de Valores** em Currency |
| Sinalizar valores incomuns sem forçar uma correção | um script, ou os usuários precisam se lembrar | qualquer regra com a severidade **Aviso** — o usuário confirma o valor com **Reconhecer** |

## Ativar as regras de validação personalizadas

As regras de validação personalizadas são ativadas **por tipo de documento**. Não existe uma chave geral para toda a organização.

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, clique no ícone de **configurações** (engrenagem).
3. Abra a seção **Regras de Validação Personalizadas** e ative o alternador.
4. Clique em **Gerenciar regras de validação** para abrir a lista de regras.

<figure><img src="../../../../.gitbook/assets/doc-type-rule-toggles-20261207-pt.png" alt="Os alternadores de regras nas configurações adicionais de um tipo de documento: Gerenciar layouts, Regras de Validação Personalizadas e Regras de Transformação"><figcaption><p>Os alternadores de Gerenciar layouts, Regras de Validação Personalizadas e Regras de Transformação</p></figcaption></figure>

A partir de agora, o cartão do tipo de documento também mostra um link **Regras de Validação**.

<figure><img src="../../../../.gitbook/assets/validation-cvr-card-links.png" alt="O cartão do tipo de documento com o link Validation Rules"><figcaption><p>Os links no cartão do tipo de documento</p></figcaption></figure>

{% hint style="warning" %}
**O alternador altera a forma como as verificações de valores são executadas.** Enquanto as regras de validação personalizadas estiverem ativadas para um tipo de documento, as verificações de valores são realizadas por regras: a verificação dos totais ("valor total = valor líquido + valor do imposto") volta como uma **regra padrão do sistema ativa** (`totals_sum_check_us` / `totals_sum_check_eu`), portanto você não precisa recriá-la. As verificações de valor de linha / desconto (`line_total_math*`) são regras padrão do sistema **inativas** por padrão; ative a que se ajusta aos seus documentos se você depende dela. Consulte [Regras padrão do sistema](custom-validation-rules.md#system-default-rules-catalog). Todas as outras validações de campo (campos obrigatórios, formatos, dados mestres) continuam sendo executadas.
{% endhint %}

## A lista de regras

**Tipos de documentos → (tipo de documento) → Regras de Validação** lista todas as regras do tipo de documento.

<figure><img src="../../../../.gitbook/assets/validation-rules-list-20261207-pt.png" alt="A lista de Regras de Validação Personalizadas com os filtros de nível e de estado, os botões Exportar e Importar e o menu de linha aberto de uma regra"><figcaption><p>A lista de regras: filtre por nível e estado, Exportar e Importar na barra de ferramentas e o menu de linha com Editar, Duplicado, Exportar e Excluir.</p></figcaption></figure>

Cada cartão mostra o nome e a descrição da regra, além dos selos de seu **nível** (Header / Line / Table / Field group), **severidade** (Error / Warning), do **campo** ao qual o erro está associado e de sua **origem**. Use o interruptor à direita para ativar ou desativar uma regra e o menu **⋮** para editá-la, duplicá-la, exportá-la ou excluí-la. Filtre a lista por nível (**All / Header / Line / Table / Field group**) e por estado (**All / Active / Inactive**), ou pesquise nela. Cada cartão também mostra quem alterou a regra por último e quando. O interruptor é salvo imediatamente.

A barra de ferramentas tem os botões **Importar** e **Exportar**. Exportar grava as regras do tipo de documento em um arquivo; Importar lê esse arquivo para o mesmo tipo de documento ou para outro tipo de documento ou organização. O menu **⋮** de uma regra também oferece **Exportar** para essa regra individual. Verifique as regras importadas com **Test rule** antes de depender delas.

### Regras System default, Customized e Custom

| Origem | O que é | O que você pode fazer |
| --- | --- | --- |
| **Padrão do sistema** | Uma regra fornecida com o DocBits para todas as organizações. | Ela não pode ser editada diretamente — o construtor exibe "This is a system default rule and cannot be edited." Clique em **Customize** para criar sua própria cópia editável, ou desative-a para que deixe de valer para a sua organização. |
| **Personalizado** | Uma regra padrão do sistema que a sua organização alterou ou desativou. | Edite-a como uma regra própria. **Restaurar padrões de fábrica** exclui a sua cópia e restaura a original. |
| **Personalizado** | Uma regra criada pela sua organização. | Editar, **Duplicate**, **Delete**. |

As alterações nas regras padrão do sistema nunca afetam outras organizações.

### Catálogo de regras padrão do sistema <a id="system-default-rules-catalog"></a>

O DocBits fornece estas regras padrão do sistema para o tipo de documento Fatura (várias também são fornecidas para outros tipos de documento, como notas de crédito). Ative as de que você precisa; Ativa significa que a regra é executada sem nenhuma ação sua.

| Chave da regra | Verifica | Estado padrão |
| --- | --- | --- |
| `totals_sum_check_us`, `totals_sum_check_eu` | Valor total = valor líquido + valor do imposto (tolerância 0,05 / 0,10; ignorada para documentos eletrônicos) | **Ativa** |
| `line_total_math`, `line_total_math_discount`, `line_total_math_discount_percent`, `line_total_math_discount_per_unit` | Total da linha = quantidade × preço unitário, com as variantes de desconto | Inativa |
| `lines_sum_matches_net` | As linhas somam o valor líquido (Aviso) | Inativa |
| `de_vat_id_format`, `iban_format_sepa`, `tax_rate_allowed_de` | Formato do número de identificação fiscal alemão (IVA), formato do IBAN SEPA, taxas de imposto alemãs permitidas | Inativa |
| `invoice_date_not_future`, `due_date_after_invoice_date` | Plausibilidade das datas | Inativa |
| `line_quantity_positive` | Quantidade acima de zero nas linhas | Inativa |

## Criar uma regra

Clique em **New rule**. O construtor tem três etapas. **Test rule** e **Save** ficam no canto superior direito. **Save** salva a regra e a ativa imediatamente; desative-a na lista se ela ainda não deve ser executada.

### Etapa 1 — Nome e escopo

<figure><img src="../../../../.gitbook/assets/validation-rule-step1-20261207-pt.png" alt="Etapa 1 do construtor de regras de validação com os quatro níveis de regra Campo de cabeçalho, Linha da tabela, Tabela inteira e Grupo de campo"><figcaption><p>Etapa 1 para uma regra de campo de cabeçalho. Os quatro botões de nível decidem o que a regra pode ver e onde o erro aparece.</p></figcaption></figure>

| Configuração | O que faz |
| --- | --- |
| **Nível da regra** | O que a regra analisa e onde o erro é exibido — veja [Níveis de regra](#niveis-de-regra). |
| **Gravidade** | **Erro** marca o campo como inválido e bloqueia a validação até que o valor seja corrigido. **Aviso** também retém o documento, mas o usuário pode liberá-lo com **Reconhecer** na tela de validação, sem alterar o valor. |
| **Rule Name** | Exibido na lista e para os administradores. Faça com que descreva a regra ("Supplier tax ID required for German invoices"). |
| **Rule key** | Uma chave técnica gerada a partir do nome. Ela permanece a mesma quando você renomeia a regra mais tarde. Clique no lápis para escolher sua própria chave antes do primeiro salvamento; depois disso, ela fica fixa. |
| **Descrição** | Explicação opcional para outros administradores. |
| **Nome da tabela** | *Somente para linha de tabela.* A tabela cujas linhas são verificadas, por exemplo `INVOICE_TABLE`. |
| **Attach error to field / column** | O campo (ou, para linhas de tabela, a coluna) que exibe o erro na tela de validação. |
| **Log execution** | Grava uma entrada de registro por avaliação, incluindo por que a regra se aplicou ou não. Consulte [Registros de execução de regras](rule-execution-logs.md). |

#### Níveis de regra

| Nível | Executa | O erro é exibido em | Pode ler | Regra típica |
| --- | --- | --- | --- | --- |
| **Campo do cabeçalho** | uma vez por documento | um campo de cabeçalho | `header.*`, `doc.*` | "O número de identificação fiscal do fornecedor é obrigatório para faturas alemãs" |
| **Linha da tabela** | uma vez para cada linha da tabela selecionada | a célula da linha com falha | `row.*` (a linha atual), `header.*`, `doc.*` | "A quantidade deve ser maior que zero" |
| **Tabela completa** | uma vez por documento, analisando todas as linhas em conjunto | um campo de cabeçalho | totais sobre as linhas (`sum()`, `count()`, `min()`, `max()`), `header.*`, `doc.*` | "Os valores líquidos das linhas devem somar o valor líquido" |
| **Grupo de campos** | uma vez para cada instância de um grupo de campos | a instância do grupo de campos | os campos do grupo (`group.*`), `header.*`, `doc.*` | uma verificação que se aplica a cada instância de um grupo de campos repetido |

As regras de **Tabela completa** oferecem apenas a verificação **Fórmula**; as demais verificações não estão disponíveis nesse nível. Para uma regra de **Grupo de campos**, a etapa 1 mostra um seletor **Field group** (a regra é listada com o selo *Field group · nome*).

<figure><img src="../../../../.gitbook/assets/validation-rule-field-group-20261207-pt.png" alt="Etapa 1 de uma regra de Grupo de campo com o seletor Grupo de campo ao lado do nome e da chave da regra"><figcaption><p>Etapa 1 de uma regra de Grupo de campo: o seletor Grupo de campo ao lado do campo de destino. O seletor fica vazio quando nenhum layout tem um grupo repetível.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-step1-20261207-pt.png" alt="Etapa 1 para uma regra de linha da tabela com o nome da tabela e a coluna que exibe o erro"><figcaption><p>Uma regra de linha da tabela: a tabela e a coluna que exibe o erro</p></figcaption></figure>

### Passo 2 — Condições de aplicação (Applies when)

Decida se a regra é executada para todos os documentos ou apenas para alguns. Deixe vazio para verificar todos os documentos. Caso contrário, adicione linhas de condição — por exemplo "Document Origin is Deutsch" e "Total Amount greater than 250" — e combine-as com **Todos** / **ANY** e grupos aninhados.

<figure><img src="../../../../.gitbook/assets/validation-cvr-applies-when.png" alt="Uma condição Applies when"><figcaption><p>A verificação só é executada para documentos alemães acima de 250 com EUR ou sem moeda</p></figcaption></figure>

Para regras de linha de tabela, a condição também pode usar as colunas da linha atual e é avaliada **linha por linha**: as linhas que não correspondem simplesmente não são verificadas.

<figure><img src="../../../../.gitbook/assets/validation-cvr-row-condition.png" alt="Uma condição de linha"><figcaption><p>Somente as linhas de artigo (linhas com número de item) são verificadas</p></figcaption></figure>

As condições são explicadas em detalhes — cada campo, operador e regra de comparação, com muitos exemplos — em [Condições da Regra (Applies when)](rule-conditions-applies-when.md).

### Etapa 3 — Verificação: o que deve ser verdadeiro

Escolha uma verificação. As configurações abaixo dos cartões mudam conforme a verificação escolhida.

<figure><img src="../../../../.gitbook/assets/validation-rule-step3-checks-20261207-pt.png" alt="Etapa 3 do construtor de regras com as sete verificações Obrigatório, Fórmula, Padrão, Faixa, Comparar campos, Valores permitidos e Lista de Valores"><figcaption><p>As sete verificações. Obrigatório não precisa de configurações adicionais.</p></figcaption></figure>

#### Required — o campo deve ter um valor

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-required.png" alt="uma verificação Required"><figcaption><p>Uma verificação Required: sem configuração adicional</p></figcaption></figure>

Falha quando o campo está vazio (ausente ou contendo apenas espaços). Sem configurações adicionais.

Use-a junto com **Aplica-se quando** para tornar um campo obrigatório **condicionalmente**. Um campo que deve estar sempre preenchido é melhor configurado como campo obrigatório nas configurações do campo.

> *Supplier Tax ID é obrigatório* — aplica-se quando *Document Origin is Deutsch* e *Total Amount greater than 250*.

#### Formula — os valores devem fechar a soma

Uma comparação aritmética. A expressão contém exatamente **uma** comparação (`==`, `!=`, `>`, `>=`, `<`, `<=`); ambos os lados podem usar `+ - * /`, números, parênteses e referências a campos.

<figure><img src="../../../../.gitbook/assets/validation-rule-formula-20261207-pt.png" alt="Uma regra de Tabela inteira com a verificação Fórmula, uma tolerância e marcadores de posição na mensagem de erro"><figcaption><p>Uma fórmula de tabela inteira com tolerância e marcadores de posição na mensagem. As regras de Tabela inteira oferecem apenas a verificação Fórmula.</p></figcaption></figure>

* Clique nos chips abaixo da expressão para inserir funções e prefixos de campo: `sum()`, `count()`, `min()`, `max()`, `default()`, `coalesce()`, `header.`, `doc.`. Enquanto você digita o nome de um campo, uma lista de campos correspondentes é aberta.
* `sum(row.NET_AMOUNT)`, `count(row.ITEM_NUMBER)`, `min(...)`, `max(...)` funcionam sobre todas as linhas e só estão disponíveis no nível **Tabela completa**. `count()` conta as linhas em que a coluna está preenchida.
* `default(header.discount, 0)` usa `0` quando o campo está vazio; `coalesce(header.a, header.b, 0)` usa o primeiro valor preenchido.
* **Tolerância**: para `==` e `!=`, diferenças de até este valor são consideradas iguais. Use `0.01` ou `0.05` para absorver arredondamentos. Não tem efeito em `<`, `>`, `<=` e `>=`.
* Valores vazios ou ilegíveis contam como `0`. Uma divisão por zero ignora a regra em vez de gerar um erro.
* Na mensagem de erro, `{actual}` é substituído pelo resultado do lado esquerdo e `{expected}` pelo resultado do lado direito.

Exemplos:

| Finalidade | Nível | Expressão | Tolerância |
| --- | --- | --- | --- |
| Os totais do cabeçalho são consistentes | Header field | `header.total_amount == header.total_net_amount + header.total_tax_amount` | 0.01 |
| As linhas somam o valor líquido | Whole table | `sum(row.NET_AMOUNT) == header.total_net_amount` | 0.05 |
| Valor da linha = quantidade × preço unitário | Table line | `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE` | 0.01 |
| Imposto não superior a 19 % do valor líquido | Header field | `header.total_tax_amount <= header.total_net_amount * 0.19` | – |
| Pelo menos uma linha | Whole table | `count(row.ITEM_NUMBER) >= 1` | 0 |

#### Pattern — corresponder a um formato / regex

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-pattern.png" alt="uma verificação Pattern"><figcaption><p>Uma verificação Pattern com uma expressão regular</p></figcaption></figure>

O valor deve corresponder a uma **expressão regular**. A expressão procura dentro do valor; portanto, ancore-a com `^` (início) e `$` (fim) quando o valor inteiro precisar corresponder. Marque **correspondência que não diferencia maiúsculas de minúsculas** se a diferença entre maiúsculas e minúsculas não importar.

| Formato | Expressão regular |
| --- | --- |
| `INV-` seguido de seis dígitos | `^INV-\d{6}$` |
| Número de IVA alemão (VAT ID) | `^DE\d{9}$` |
| Pedido de compra começando com 45 e com 10 dígitos | `^45\d{8}$` |
| Somente dígitos | `^\d+$` |
| IBAN (verificação aproximada) | `^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$` |

#### Range — entre mínimo e máximo

O valor deve ser um número entre **Mínimo** e **Máximo** (ambos incluídos). Preencha um deles ou ambos. Um valor que não seja um número falha. Valores formatados como `1.234,56` são compreendidos.

Os limites são introduzidos como números simples: um sinal opcional e dígitos, com a vírgula aceite como separador decimal (`0,5`). Separadores de milhares, expoentes e palavras são recusados ao guardar, com um aviso de que o limite não é um número. Introduza pelo menos um limite, porque um intervalo sem mínimo e máximo não é guardado, e mantenha o mínimo igual ou inferior ao máximo.

<figure><img src="../../../../.gitbook/assets/validation-rule-line-range-20261207-pt.png" alt="Uma regra de linha da tabela com a verificação Faixa e um mínimo de 0,01"><figcaption><p>Faixa somente com mínimo: as quantidades devem ser de pelo menos 0,01</p></figcaption></figure>

#### Compare fields — por exemplo, vencimento ≥ data da fatura

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-compare.png" alt="uma verificação Compare fields"><figcaption><p>Compare fields: comparar um campo com outro campo, com hoje ou com um valor fixo</p></figcaption></figure>

Compara o valor de um campo com outro campo, com **hoje** ou com um valor fixo, usando *igual a*, *diferente de*, *maior que*, *menor que*, *na data ou depois (≥)* ou *na data ou antes (≤)*. Números são comparados como números e datas como datas.

* Due Date **na data ou depois (≥)** de Invoice Date
* Invoice Date **na data ou antes (≤)** de hoje — sem faturas com data futura
* Discount **menor que** 100

#### Allowed values — a partir de uma lista fixa

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-allowed.png" alt="uma verificação Allowed values"><figcaption><p>Allowed values: um valor por linha, opcionalmente sem diferenciar maiúsculas de minúsculas</p></figcaption></figure>

O valor deve ser um dos valores que você digitar, **um valor por linha**. Opcionalmente sem diferenciar maiúsculas de minúsculas. Bom para listas curtas e estáveis (`EUR`, `CHF`, `USD`).

#### List of Values — a partir de uma LOV nomeada

<figure><img src="../../../../.gitbook/assets/validation-cvr-an-lov.png" alt="uma verificação List of Values"><figcaption><p>List of Values: os valores vêm de uma lista nomeada nas configurações</p></figcaption></figure>

Como *Allowed values*, mas os valores vêm de uma **Lista de Valores** compartilhada, gerenciada em **Settings › List of Values**. Escolha a lista em vez de digitá-la novamente; quando a lista muda, a regra passa a usar os novos valores (após um breve atraso de cache). Contam apenas os valores das entradas da lista, não os seus rótulos.

{% hint style="info" %}
Exceto **Required**, toda verificação **é aprovada quando o valor está vazio**. Uma regra Pattern no Purchase Order não reclama de faturas sem pedido de compra. Se um valor vazio também for um problema, adicione uma regra Required ou limite a regra com *Applies when … is not empty*.
{% endhint %}

#### Mensagem de erro e código de erro

* **Mensagem de erro exibida ao usuário que está processando o erro.** — o texto na tela de validação. Diga o que está errado **e** o que fazer: "Supplier tax ID is missing. German invoices over 250 EUR must show it."
* **Código de erro** — um código técnico curto, por exemplo `REQUIRED_CONDITIONAL`, `FORMAT_MISMATCH`, `OUT_OF_RANGE`, `DATE_ORDER`, `LINES_HEADER_MISMATCH`, `VALUE_NOT_ALLOWED`. Ele aparece nas exportações e permite agrupar erros.

## Testar a regra

Clique em **Test rule** para executar a versão atual da regra — salva ou não — em um documento. Informe um **ID do documento** ou mude para **Por documento JSON** e cole os dados extraídos. **Nada é salvo** e o documento não é alterado.

O resultado é um destes três desfechos:

| Resultado | Significado |
| --- | --- |
| **Regra falhou — erro detectado** | A condição correspondeu e a verificação falhou. A mensagem é exibida exatamente como o usuário a veria. |
| **Regra aprovada** | A condição correspondeu e a verificação foi aprovada. As regras de linha de tabela mostram o resultado por linha ("4 of 4 checked rows passed"). |
| **Regra ignorada — escopo não correspondido** | A condição *Applies when* era falsa para este documento; portanto, nada foi verificado e nenhum erro foi gerado. |

<figure><img src="../../../../.gitbook/assets/validation-rule-test-failed-20261207-pt.png" alt="Caixa de diálogo Regra de teste com o resultado Regra falhou e a mensagem de erro configurada"><figcaption><p>O documento de teste não tem número do pedido: a regra falha e mostra a mensagem configurada.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-test-skipped-20261207-pt.png" alt="Caixa de diálogo Regra de teste com o resultado Regra ignorada, escopo não correspondido"><figcaption><p>A condição de aplicação não corresponde ao documento de teste: a regra é ignorada e nenhum erro é gerado.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/validation-rule-line-test.png" alt="Test rule: resultados por linha"><figcaption><p>Uma regra de linha de tabela informa cada linha verificada</p></figcaption></figure>

Teste cada nova regra em pelo menos um documento que deva falhar, um que deva ser aprovado e um que deva ser ignorado.

## Quando as regras são executadas

* **Durante o processamento**, junto com as outras validações, após a extração e as regras de transformação.
* **A cada salvamento** do documento na tela de validação.
* **Após uma alteração de regra**, os documentos existentes **não** são reverificados de uma só vez. Cada documento é reverificado com as novas regras na próxima vez em que for salvo ou reprocessado. Documentos que já foram exportados não são afetados.
* As regras com a severidade Erro são executadas antes das regras com a severidade Aviso; dentro de cada grupo, a ordem é definida pela chave da regra. Não existe configuração de prioridade. Um campo exibe **um** erro: se duas regras falharem no mesmo campo, a primeira prevalece; as regras seguintes não a sobrescrevem.
* Os avisos são coletados separadamente e nunca ocultam um erro: um campo que também falha numa regra bloqueante mostra apenas o erro, e não há nada para reconhecer aí.
* Se uma regra não puder ser avaliada — por exemplo, uma divisão por zero em uma fórmula — ela é ignorada. Uma regra com defeito nunca marca um documento como inválido por engano.

## Confirmar um aviso na tela de validação <a id="acknowledge"></a>

Uma regra com falha e severidade **Aviso** retém o documento da mesma forma que um erro: até o campo ser reconhecido, o documento não pode ser validado. A diferença está no que o usuário precisa fazer.

Na tela de validação, a mensagem da regra aparece por baixo do campo, junto com o botão **Reconhecer**. Um clique confirma todos os avisos desse campo sem alterar o valor. A mensagem é então substituída pela nota **Entendido. Alterar o valor solicita confirmação novamente.**

A confirmação pertence ao valor para o qual foi dada. Se o usuário alterar o valor, voltar a extraí-lo ou o campo for reverificado com um resultado diferente, o aviso reaparece e precisa ser reconhecido novamente. Um campo que mostra um erro bloqueante não pode ser reconhecido — corrija o valor nesse caso.

Em um documento somente de leitura, o botão não é exibido; por isso, um aviso aí precisa ser resolvido por quem possa editar o campo.

O botão **Reconhecer** é oferecido para campos de cabeçalho.

## Registros <a id="logs"></a>

Ative **Log execution** em uma regra para registrar as suas avaliações. A opção vem desativada por padrão. Cada avaliação aparece então em **Tipos de documentos → (tipo de documento) → Registros**, com o resultado (**passed**, **failed** ou **skipped**), o documento e o rastreamento da condição que explica o motivo. A mesma página mostra os registros das regras de transformação e de seleção de layout.

Pesquise por chave da regra, ID da regra ou documento e restrinja a lista por tipo de regra, resultado, se a regra foi executada e um intervalo de datas. Consulte [Registros de execução de regras](rule-execution-logs.md) para ver os filtros, as colunas, os detalhes das entradas e as observações sobre o crescimento da tabela. Desative **Log execution** novamente quando terminar de analisar a regra.

## Receitas

Copie estas regras como ponto de partida. As chaves de campos e colunas são as do tipo de documento **Invoice** padrão; ajuste-as aos seus tipos de documento.

**1. Número de identificação fiscal do fornecedor para faturas alemãs acima de 250 EUR**
Header field · Error · associar a *Supplier Tax ID* · Applies when **Todos**: *Document Origin* is *Deutsch*, *Total Amount* greater than *250* · Verificação **Required** · Mensagem "Supplier tax ID is missing. German invoices over 250 EUR must show it." · Código `REQUIRED_CONDITIONAL`.

**2. Os totais do cabeçalho fecham a soma** (uma variante mais rigorosa da regra padrão do sistema ativa `totals_sum_check_*`)
Header field · Error · associar a *Total Amount* · sempre · **Fórmula** `header.total_amount == header.total_net_amount + header.total_tax_amount`, tolerância `0.01` · Mensagem "Total {actual} does not equal net plus tax ({expected})."

**3. As linhas somam o valor líquido** (semelhante à regra padrão do sistema inativa `lines_sum_matches_net`)
Whole table · Error · associar a *Total Net Amount* · sempre · **Fórmula** `sum(row.NET_AMOUNT) == header.total_net_amount`, tolerância `0.05` · Mensagem "Line net amounts add up to {actual}, but the invoice net amount is {expected}." · Código `LINES_HEADER_MISMATCH`.

**4. A quantidade deve ser positiva nas linhas de artigo**
Table line · Error · tabela `INVOICE_TABLE`, coluna `QUANTITY` · Applies when *row.ITEM_NUMBER* is not empty · **Faixa** mínimo `0.01` · Código `OUT_OF_RANGE`.

**5. Valor da linha = quantidade × preço unitário**
Table line · Warning · coluna `NET_AMOUNT` · sempre · **Fórmula** `row.NET_AMOUNT == row.QUANTITY * row.UNIT_PRICE`, tolerância `0.01`.

**6. Formato do número de fatura de um fornecedor**
Header field · Error · *Invoice Number* · Applies when *Supplier ID* is *20723* · **Default** `^INV-\d{6}$`.

**7. Vencimento não anterior à data da fatura**
Header field · Error · *Due Date* · sempre · **Comparar campos** Due Date *na data ou depois (≥)* de Invoice Date · Código `DATE_ORDER`.

**8. Sem faturas com data futura**
Header field · Error · *Invoice Date* · sempre · **Comparar campos** Invoice Date *na data ou antes (≤)* de hoje.

**9. Somente moedas aprovadas (confirmar em vez de corrigir)**
Header field · **Aviso** · *Currency* · sempre · **Lista de Valores** *approved_currencies* · Código `VALUE_NOT_ALLOWED` · O utilizador tem de confirmar o aviso antes de o documento poder ser validado.

**10. Pedido de compra obrigatório acima de 5.000**
Header field · Error · *Purchase Order* · Applies when *Total Amount* greater than *5000* · **Required**.

## Boas práticas

* **Comece como aviso.** Como salvar ativa a regra imediatamente, escolha a severidade **Aviso** para uma nova regra, acompanhe-a por alguns dias (Test rule, registros) e depois mude-a para **Erro**. Os usuários não precisam corrigir o valor, mas ficam retidos até confirmarem cada ocorrência.
* **Uma regra, uma mensagem.** Várias regras pequenas com mensagens claras são mais fáceis de entender do que uma fórmula grande.
* **Use Applies when em vez de cópias.** Uma regra com uma condição é melhor do que cinco cópias para cinco fornecedores.
* **Seja tolerante com valores monetários.** Sempre defina uma tolerância nas fórmulas de valores.
* **Dê às regras o nome da regra de negócio**, não da técnica ("Vencimento não anterior à data da fatura", e não "Regra de comparação 3").

## Solução de problemas

| Sintoma | O que verificar |
| --- | --- |
| A regra nunca gera um erro | O recurso está ativado para o tipo de documento e a regra está **Active**? Execute **Test rule** no documento: "skipped" significa que *Applies when* era falso. |
| Um campo vazio não é reportado | Somente **Required** reporta valores vazios. Adicione uma regra Required. |
| As verificações de valor das linhas não estão sendo executadas | As regras padrão do sistema `line_total_math*` vêm inativas por padrão. Ative a que se ajusta ou crie uma regra Formula (receita 5). A verificação dos totais é uma regra padrão do sistema ativa. |
| Uma regra alterada não tem efeito em um documento | Os documentos são reverificados no próximo salvamento. Salve ou reprocesse o documento. |
| Um Pattern corresponde a valores que não deveria | Os padrões procuram dentro do valor. Ancore com `^` e `$`. |
| Apenas um de dois erros é exibido em um campo | Um campo exibe somente a primeira regra com falha (erros antes de avisos). Associe uma das regras a outro campo ou una-as em uma única regra. |
| Colunas de tabela ausentes em *Applies when* | Elas só estão disponíveis no nível **Linha da tabela**. |
| A regra padrão do sistema não pode ser alterada | Clique em **Customize** para criar sua própria cópia. |

## Relacionado

* [Condições da Regra (Applies when)](rule-conditions-applies-when.md) — condições em detalhe
* [Transformation Rules](transformation-rules/) — corrija os valores antes de serem validados
* [Layout Selection Rules](layout-manager/layout-selection-rules.md) — escolha o layout que um documento usa
* [Setting Validation and Match Score](fields/setting-validation-and-match-score.md) — configurações de validação por campo

**Como torno obrigatório o número da fatura?** · [Campos e regras](../../../../practice/50-cases.md#set-3)

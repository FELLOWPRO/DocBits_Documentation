# Registos de Execução de Regras

Os **Rule Execution Logs** (registos de execução de regras) mostram o que as suas regras fizeram com um documento. Para cada avaliação de uma regra que regista a sua execução, o registo guarda o resultado, o documento, a regra e o motivo. Utilize-os para descobrir por que razão uma regra de validação disparou ou ficou em silêncio, por que razão uma regra de transformação alterou um valor ou foi ignorada, e por que razão uma regra de seleção de layout escolheu um layout ou não.

A mesma página serve três tipos de regras:

* [Regras de Validação Personalizadas](custom-validation-rules.md)
* [Regras de transformação](transformation-rules/README.md)
* [Regras de Seleção de Layout](layout-manager/layout-selection-rules.md)

## Quando uma regra é registada

Uma regra só escreve entradas de registo se a sua opção **Log execution** estiver ativada. A opção é definida por regra e vem **desativada por predefinição**, pelo que uma regra nova não deixa rasto até a ativar. Depois de ativada, cada avaliação dessa regra é registada, incluindo as avaliações em que a regra não se aplicou. Nas regras que são executadas por linha de tabela, pode ser escrita uma entrada por linha.

{% hint style="warning" %}
Ative **Log execution** enquanto analisa uma regra e desative-a novamente depois. A tabela de registos cresce a cada avaliação. Não encontrámos nenhuma retenção ou limpeza automática para estas entradas, e a página não oferece forma de as eliminar. Uma regra registada permanentemente num tipo de documento com grande volume produz um número elevado de entradas.
{% endhint %}

## Abrir os registos

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento, selecione **Logs**.

A ligação **Logs** só aparece no cartão quando pelo menos uma das funcionalidades de regras está ativa para o tipo de documento: Manage Layouts, Custom Validation Rules ou Transformation Rules. Ative-as em **Mais configurações** do tipo de documento (ícone de engrenagem). Os registos pertencem sempre a um tipo de documento: cada pesquisa fica limitada ao tipo de documento da página.

Os administradores têm uma segunda via de acesso a partir do **Painel**. A ação de linha **Rule Execution Logs** de um documento abre a mesma lista numa caixa de diálogo em ecrã completo. O documento e o seu tipo de documento já vêm preenchidos, a pesquisa está definida para **Document** e o tipo de regra para **Validation**; altere o tipo de regra para ver as outras regras do mesmo documento. A ação só é mostrada quando uma das funcionalidades de regras está ativa para o tipo de documento.

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207-pt.png" alt="A caixa de diálogo Registros de execução de regras aberta a partir de um documento no Painel, com os filtros já preenchidos"><figcaption><p>A mesma lista como caixa de diálogo em ecrã completo, aberta a partir da ação de linha do Painel: documento, tipo de regra Validação e pesquisa por Documento já vêm preenchidos.</p></figcaption></figure>

A página é só de leitura. Não permite exportar, alterar nem eliminar entradas.

## Pesquisar e filtrar

<figure><img src="../../../../.gitbook/assets/core6847-rule-execution-logs-pt.png" alt="A página de registos de execução de regras com os filtros de pesquisa Find by, Rule Type, Outcome, Executed, From Date e To Date acima da tabela de entradas de registo"><figcaption><p>A página de registos de execução de regras: filtros no topo, uma linha por avaliação em baixo. Enquanto não pesquisar, a tabela indica o que deve introduzir.</p></figcaption></figure>

O cabeçalho mostra o título, o tipo de documento e, depois de uma pesquisa válida, o número de entradas de registo. O botão de atualizar recarrega a lista.

O DocBits não lista de uma só vez todas as entradas de um tipo de documento. Primeiro indica o que procurar.

| Filtro | O que faz |
| --- | --- |
| **Find by** | Escolhe como pesquisa: **Rule key**, **Rule ID** ou **Document**. |
| Campo de pesquisa | Introduza o valor. A sua etiqueta acompanha **Find by** (chave da regra, ID da regra ou ID do documento). A pesquisa começa pouco depois de parar de escrever. Um valor é obrigatório. |
| **Rule Type** | **All**, **Validation**, **Transformation** ou **Layout selection**. Ao pesquisar por **Document**, **Rule Type** é obrigatório. |
| **Outcome** | Limita a lista a um resultado, por exemplo **failed**. Consulte a tabela de resultados abaixo. |
| **Executed** | **All**, **Executed** ou **Not executed**. |
| **From Date** / **To Date** | Limita a lista pela hora da avaliação. Ambos os dias são incluídos por inteiro, das 00:00:00 às 23:59:59 UTC. Se **From Date** for posterior a **To Date**, a página mostra um erro. |

Enquanto não introduzir um valor, a tabela mostra o que falta, por exemplo *Search for a rule key, rule ID or document* ou *Choose a rule type*. Se nada corresponder, mostra *No rule execution logs found*.

## Resultados

O **Outcome** depende do tipo de regra. O filtro oferece todos os valores, seja qual for o tipo de regra.

| Tipo de regra | Resultados |
| --- | --- |
| Validação | **passed**, **failed**, **skipped** |
| Transformação | **applied**, **no_change**, **skipped** |
| Seleção de layout | **matched**, **not_matched** |

**Executed** indica se a lógica da regra foi executada. Uma regra cuja condição **Applies when** exclui o documento é registada como não executada.

## A tabela

As entradas mais recentes vêm primeiro. A tabela não é ordenável e não tem filtros por coluna. Pode mostrar 10, 25 (predefinição) ou 50 entradas por página.

| Coluna | Significado |
| --- | --- |
| **Executed At** | Quando a regra foi avaliada. |
| **Outcome** | O resultado, apresentado como uma etiqueta colorida. |
| **Rule** | A chave da regra e o tipo de regra. |
| **Scope** | Onde a regra atua, por exemplo um campo do cabeçalho ou uma coluna de tabela. |
| **Document ID** | O documento e o seu tipo de documento. Oculta ao pesquisar por documento, porque todas as linhas pertencem ao mesmo documento. |
| **Row** | A linha da tabela, para regras executadas por linha. |
| **Severity** | A gravidade da regra, nas regras de validação. |

## Detalhes da entrada

Selecione uma linha para abrir os detalhes à direita da página.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="Os detalhes de uma entrada de registo de uma regra de transformação ignorada, com o rasto das condições nos Log Details"><figcaption><p>Os detalhes de uma entrada. O rasto mostra que a regra esperava <code>abcd</code> e encontrou <code>911892112</code> no documento.</p></figcaption></figure>

Os detalhes listam estes campos: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** e **created_by**. As entradas que o próprio motor de regras escreveu mostram **Rule engine** como autor.

**Log Details** mostra o registo completo em JSON. Se a regra tiver uma condição **Applies when**, o registo contém o **rasto das condições**: um item por linha de condição com o operador, o campo, o valor esperado, o valor real do documento e se a linha passou. A forma de o ler está descrita em [Ler o rastreamento da condição nos logs](rule-conditions-applies-when.md).

## Perguntas típicas

| Pergunta | Como encontrar a resposta |
| --- | --- |
| Por que razão foi mostrado um erro de validação num documento? | Pesquise por **Document**, escolha **Rule Type** **Validation**, filtre **Outcome** para **failed** e abra a entrada. |
| Por que razão uma regra não se aplicou? | Filtre **Executed** para **Not executed** ou **Outcome** para **skipped** e leia o rasto das condições. |
| A minha transformação alterou alguma coisa? | Pesquise por **Rule key** e compare **applied** e **no_change**. |
| Que layout foi escolhido? | Escolha **Rule Type** **Layout selection** e verifique que regra mostra **matched**. |

## Páginas relacionadas

* [Regras de Validação Personalizadas](custom-validation-rules.md)
* [Regras de transformação](transformation-rules/README.md)
* [Condições da Regra (Applies when)](rule-conditions-applies-when.md)
* [Regras de Seleção de Layout](layout-manager/layout-selection-rules.md)

**Que regra assinalou o campo?** · [Diagnóstico](../../../../practice/50-cases.md#set-6) · [Consultoria sênior · verificar uma regra](../../../../practice/50-cases.md#chat-3)

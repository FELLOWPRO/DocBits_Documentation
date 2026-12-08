# Script

<figure><img src="../../../../../.gitbook/assets/scripts-list-20261207-pt.png" alt="Lista de scripts de um tipo de documento com os cartões dos scripts, a ordem de execução, o gatilho, a versão e o interruptor Ativo, além dos controlos de pesquisa, filtro e ordenação e do botão Novo"><figcaption><p>A lista de scripts de um tipo de documento.</p></figcaption></figure>

{% embed url="https://youtu.be/n8NpWWIjmlA" %}
Scripts de documentos do DocBits: automatizar lógica personalizada no fluxo de trabalho dos documentos
{% endembed %}

## Para que servem os scripts

Os scripts automatizam regras específicas da sua organização, para que as pessoas não as tenham de aplicar à mão no ecrã de validação. Utilizações típicas no DocBits:

* **Limpar e padronizar valores**, por exemplo converter símbolos de moeda em códigos ISO ou preencher números de referência (consulte [Formatar e Combinar Campos](scripting-in-docbits/sample-scripts/more-examples.md)).
* **Aplicar regras de negócio**, por exemplo exigir um número de PO apenas para faturas de compra ou criar uma tarefa de aprovação para montantes elevados (consulte [Tarefa para Valor Elevado](scripting-in-docbits/sample-scripts/task-high-amount.md) e [Campos Obrigatórios Dinâmicos](scripting-in-docbits/sample-scripts/dynamic-required-fields.md)).
* **Verificar dados com outros dados**, por exemplo um fornecedor face aos dados mestres ou os totais das linhas face ao valor líquido (consulte [Validação de Fornecedor por Lookup](scripting-in-docbits/sample-scripts/lookup-supplier-validation.md) e [Validação da Soma da Tabela](scripting-in-docbits/sample-scripts/table-sum-validation.md)).
* **Automatizar passos repetidos**, por exemplo iniciar a correspondência de PO ou calcular uma data de vencimento (consulte [Correspondência Automática de OC](scripting-in-docbits/sample-scripts/auto-po-matching.md) e [Cálculo da Data de Vencimento](scripting-in-docbits/sample-scripts/due-date-calculation.md)).

Os scripts são geridos em **Configurações → Tipos de documentos** (grupo **Processamento de documentos**): selecione **Roteiros** num tipo de documento. Comece por [Ativar e gerir scripts](script-activation-and-management.md).

## Visão geral

Os scripts acrescentam a sua própria lógica de negócio ao processamento de documentos: preencher ou corrigir campos, calcular datas e totais, tornar campos obrigatórios ou ocultos, marcar valores como inválidos ou criar tarefas. Os scripts são escritos em Python e são executados automaticamente no ponto do processamento que escolher, para cada documento do tipo de documento selecionado.

Utilize um script quando uma regra não pode ser expressa com as definições de campo ou regras de validação normais, por exemplo "converter o símbolo de moeda num código ISO" ou "definir a data de vencimento 30 dias após a data da fatura".

Abra os scripts em **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Roteiros** no cartão do tipo de documento.

## Pré-requisitos

* O módulo **Document Script** tem de estar ativado para a sua organização. Sem ele, a ligação **Roteiros** não aparece no cartão do tipo de documento.
* Abrir o editor requer um administrador. Se não tiver acesso, o editor mostra um cartão **Sem acesso** em vez do script.
* O editor aceita apenas **Python**; não há seleção de linguagem.

## Funcionalidades e opções principais

1. **Gestão de scripts**:
   * **Nome**: nome único do script.
   * **Tipo de documento** e **Subtipo de documento**: os documentos a que o script se aplica.
   * **Acionar em**: quando o script é executado. Opções disponíveis: **After Extraction**, **Before Transformation**, **After Transformation**, **Before Validation**, **After Validation**, **Before Formatting**, **After Formatting**, **On Field Change**, **On Table Change**, **Before PO Matching**, **On Save**, **Approval** e **All**.
   * **Execution order**: decide a ordem dos scripts que são executados no **mesmo gatilho** (os números mais baixos primeiro). Os scripts com gatilhos diferentes são executados pela ordem dos passos de processamento (por exemplo **After Extraction** antes de **Before Validation**), sejam quais forem os seus números; os scripts com o gatilho **All** são executados em último lugar.
   * **Ativo/Inativo**: ative ou desative um script sem o eliminar. Um script inativo não é executado.
2. **Editor de scripts**: escreva e edite o código Python, com um assistente de IA e um histórico de versões. Consulte [Criando e Editando Scripts](creating-and-editing-scripts.md) e [Assistente de IA no editor de scripts](script-ai-assistant.md).
3. **Funções e exemplos**: [Scripting no DocBits](scripting-in-docbits/README.md) lista as funções, as [variáveis de contexto](scripting-in-docbits/context-variables.md) e [scripts de exemplo](scripting-in-docbits/sample-scripts/README.md) prontos a usar.

## Como os scripts são executados

* Os scripts são executados num ambiente Python restrito. Pode usar as funções do DocBits e operações Python normais, mas não `import`, `open`, `eval` ou funções semelhantes; o script é verificado quando o guarda e novamente quando é executado.
* Se um script falhar, o documento **não** é parado: o DocBits regista a falha desse script (sucesso ou falha, tempo de execução e mensagem de erro) e continua o processamento com o script seguinte. O registo de scripts no ecrã de validação do documento mostra-o.
* Apenas os scripts **ativos** são executados. A ordem de execução só ordena os scripts que partilham um gatilho (ver acima).

## Antes de usar scripts

Um script executado automaticamente pode alterar valores em todos os documentos. O editor não tem um botão **Testar**. Teste-o primeiro processando documentos representativos, de preferência numa organização de teste, e ative-o só quando o resultado estiver correto. Consulte [Testando Scripts](testing-scripts.md) e [Ativar e gerir scripts](script-activation-and-management.md).

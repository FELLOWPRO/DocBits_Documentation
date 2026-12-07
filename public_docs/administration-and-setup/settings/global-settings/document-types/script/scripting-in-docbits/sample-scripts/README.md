# Scripts de Exemplo

Estes exemplos mostram tarefas típicas de scripts no processamento de documentos. Cada um tem uma breve descrição, o gatilho a que se destina, o script completo, uma explicação e as funções que utiliza.

{% hint style="warning" %}
**Adapte antes de usar.** Os exemplos são pontos de partida, não soluções acabadas. Os nomes de campos (por exemplo `supplier_id`, `purchase_order`, `net_amount`), os nomes de tabelas e colunas, as tabelas de lookup, os grupos de utilizadores, os limiares, as moedas e os códigos fiscais são marcadores de posição que tem de ajustar ao seu próprio tipo de documento e organização. Teste todos os scripts numa organização de teste com documentos representativos antes de os ativar para documentos reais.
{% endhint %}

## Onde os scripts são criados

Os scripts pertencem a um tipo de documento. Abra **Configurações → Tipos de documentos** (grupo **Processamento de documentos**), selecione **Roteiros** no tipo de documento e use **Novo**. O **gatilho** que escolher aí decide quando o script é executado. Consulte [Ativar e gerir scripts](../../script-activation-and-management.md) e [Testando Scripts](../../testing-scripts.md).

## Gatilhos

Os nomes de gatilho abaixo são os que o editor de scripts oferece, com uma exceção: `ON_AUTO_LOOKUP_POPULATION` é iniciado pelo sistema quando um lookup preenche campos e **não pode ser selecionado** no editor. Os exemplos usam principalmente `AFTER_FORMATTING` e `ON_FIELD_CHANGE`.

| Gatilho | Quando o script é executado |
| --- | --- |
| `AFTER_EXTRACTION` | Depois de os valores terem sido extraídos do documento. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Antes ou depois do passo de transformação. |
| `BEFORE_PO_MATCHING` | Antes da correspondência de PO. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Antes ou depois do passo de validação. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Antes ou depois de os valores serem formatados (datas, montantes). `AFTER_FORMATTING` é a escolha habitual para verificações e cálculos em documentos acabados de processar; é executado uma vez por execução de processamento. |
| `ON_FIELD_CHANGE` | Sempre que um utilizador altera um campo no ecrã de validação, para que regras como "obrigatório se" se mantenham atualizadas enquanto as pessoas trabalham. |
| `ON_TABLE_CHANGE` | Sempre que um utilizador altera uma tabela. |
| `ON_AUTO_LOOKUP_POPULATION` | Quando um lookup preenche campos automaticamente. Não selecionável no editor. |
| `ON_SAVE` | Quando um utilizador guarda o documento. |
| `APPROVAL` | No passo de aprovação. |
| `ALL` | Na maioria dos pontos de gatilho, e sempre depois dos scripts do gatilho específico. Use com cuidado, porque o script é então executado com muita frequência. |

## Exemplos por caso de uso

### Validação de dados
- [Validação de Fornecedor por Lookup](lookup-supplier-validation.md) — Validar o fornecedor face aos dados mestre
- [Validação da Soma da Tabela](table-sum-validation.md) — Verificar se os totais das linhas correspondem ao valor líquido

### Automação
- [Correspondência Automática de OC](auto-po-matching.md) — Iniciar a correspondência automática de PO
- [Auto-Exportação por Condições](status-auto-export.md) — Saltar a validação para faturas de baixo risco (use com cuidado)
- [Cálculo da Data de Vencimento](due-date-calculation.md) — Calcular condições de pagamento e saltar fins de semana

### Regras de negócio
- [Detecção de Código Fiscal](tax-code-detection.md) — Determinar um código fiscal a partir do texto do documento e dos montantes
- [Tarefa para Valor Elevado](task-high-amount.md) — Criar uma tarefa de aprovação para faturas grandes
- [Campos Obrigatórios Dinâmicos](dynamic-required-fields.md) — Alterar os campos obrigatórios consoante a moeda

### Pesquisa fulltext e vetorial
Estes exemplos precisam de que a pesquisa fulltext esteja ativada para a sua organização (consulte [Funções de Pesquisa Fulltext e Vetorial](../fulltext-search-functions.md)).
- [Detecção de Faturas Duplicadas](duplicate-invoice-detection.md) — Encontrar possíveis faturas duplicadas
- [Detecção de Documentos Semelhantes](similar-document-detection.md) — Mostrar um aviso para documentos muito semelhantes
- [Pesquisa de Texto de Conformidade](compliance-text-search.md) — Usar o arquivo para encontrar fornecedores que já usaram uma expressão de conformidade
- [Validação de Fornecedor ERP](erp-vendor-validation.md) — Validar o fornecedor face aos dados mestre do ERP
- [Preencher Campos Ausentes do Histórico](fill-missing-fields-from-history.md) — Sugerir um nome de fornecedor a partir de documentos anteriores

### Mais exemplos
- [Cálculo de Encargos Totais](calculating-total-charges-script-for-docbits-1.md) — Somar valores de frete e embalagem
- [Eliminar Linhas Vazias](delete-lines-with-empty-quantity-and-amount.md) — Remover linhas vazias e verificar o valor líquido
- [Formatar e Combinar Campos](more-examples.md) — Preencher números de referência, construir números de fatura estendidos
- [USD como Moeda Padrão](usd-as-default-currency.md) — Definir e verificar uma moeda padrão

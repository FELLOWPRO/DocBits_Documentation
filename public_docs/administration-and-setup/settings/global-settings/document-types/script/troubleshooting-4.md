# Resolução de problemas

Motivos comuns pelos quais um script não faz o que espera e o que verificar. O editor mostra o script; a lista de scripts mostra o seu gatilho, a ordem de execução, a versão e o estado (consulte [Ativar e gerir scripts](script-activation-and-management.md)).

## O script não é executado de todo

| Verificação | Explicação |
| --- | --- |
| O script está **Ativo**? | Um script inativo não é executado durante o processamento de documentos. Verifique o interruptor no cartão do script. |
| A versão certa está ativa? | Guardar um rascunho não o ativa. No **Histórico de Versões**, a versão marcada como **ATIVO** é a que é executada. |
| Está atribuído ao tipo de documento certo? | Um script só é executado para documentos do tipo de documento selecionado no script. |
| O gatilho está correto? | Um script com `AFTER_FORMATTING` é executado uma vez por execução de processamento e não reage a edições posteriores de um utilizador; para isso, o gatilho é `ON_FIELD_CHANGE`. Consulte [Scripts de Exemplo](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Outro script sobrescreve o resultado? | Os scripts com o mesmo gatilho são executados pela ordem de execução, e um script com um número mais alto pode alterar de novo um valor. Os scripts com gatilhos diferentes são executados pela ordem dos passos de processamento (por exemplo **After Extraction** antes de **Before Validation**), sejam quais forem os seus números; **All** é executado em último lugar. Verifique as etiquetas de gatilho e de **Execution order** nos cartões. |

## O script é executado, mas o resultado está errado ou em falta

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| Um campo fica vazio ou inalterado | O nome do campo no script difere do nome do campo do seu tipo de documento | Compare o nome com a lista de campos do tipo de documento. |
| `ValueError` ao calcular | O valor está vazio ou não é um número simples, por exemplo `1.234,56` ou uma cadeia vazia | Converta com `try` / `except ValueError` e use um valor predefinido, como nos [exemplos](scripting-in-docbits/sample-scripts/README.md). |
| Uma tabela não é encontrada | O nome da tabela em `tables_dict.get("...")` não é o nome da sua tabela | Verifique o nome da tabela do tipo de documento. Um script que trabalha em `INVOICE_TABLE` não encontra nada noutra tabela. |
| Uma data ou montante tem um aspeto diferente do esperado | Os valores são formatados com o formato de data e de montante do documento | Use `set_date_value()` e `set_amount_value()`, que aplicam o formato, consulte [Funções de Campo](scripting-in-docbits/field-functions.md). |
| Uma função de pesquisa gera `Fulltext search license is missing` | A pesquisa fulltext não está ativada para a organização | Consulte [Funções de Pesquisa Fulltext e Vetorial](scripting-in-docbits/fulltext-search-functions.md) ou contacte o seu contacto no DocBits. |

## Como encontrar a causa

1. Reproduza o problema com um único documento de teste numa organização de teste.
2. Torne os valores intermédios visíveis: use `set_field_as_invalid()` ou `set_field_as_valid()` com uma mensagem que contenha o valor, por exemplo `f"net={net}"`. A saída de `print()` vai para o log do servidor, não para o editor. Remova depois essas mensagens de teste.
3. Desative temporariamente outros scripts do tipo de documento, ou compare a sua ordem de execução, para descobrir que script altera o valor.
4. Altere uma coisa de cada vez num rascunho, teste-a e só depois torne o rascunho a versão ativa.
5. Se usar o [Assistente de IA no editor de scripts](script-ai-assistant.md), dê-lhe o sintoma e um valor de exemplo; verifique a sua sugestão com esta página antes de a ativar.

Se a causa continuar pouco clara, contacte o suporte com o nome do script, a versão, o tipo de documento, o gatilho e um documento de exemplo.

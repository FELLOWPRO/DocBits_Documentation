# Boas práticas

Recomendações para scripts executados no processamento de documentos do DocBits. Para a mecânica, consulte [Ativar e gerir scripts](script-activation-and-management.md) e [Scripting no DocBits](scripting-in-docbits/README.md).

## Mantenha cada script pequeno e com um único propósito

* Um script por tarefa, por exemplo "calcular data de vencimento" ou "verificar fornecedor". Scripts pequenos são mais fáceis de testar, desativar e explicar.
* Vários scripts num tipo de documento são executados um após o outro. Defina a **Execution order** quando um script depende do resultado de outro script com o mesmo gatilho (os números mais baixos são executados primeiro). Os scripts com gatilhos diferentes são executados pela ordem dos passos de processamento.
* Dê a cada script um nome que diga o que ele faz.

## Escolha o gatilho com critério

* Use `AFTER_FORMATTING` para verificações e cálculos em documentos acabados de processar; é executado uma vez por execução de processamento.
* Use `ON_FIELD_CHANGE` apenas para regras que têm de reagir enquanto uma pessoa edita um documento, como "obrigatório se". É executado sempre que um campo muda, por isso mantenha estes scripts curtos.
* A lista de gatilhos está em [Scripts de Exemplo](scripting-in-docbits/sample-scripts/README.md#triggers).

## Use as funções que o DocBits fornece

* Leia e escreva valores com `get_field_value()` e `set_field_value()` e verifique o resultado com `set_field_as_invalid()` e `set_field_as_valid()`, para que os utilizadores vejam uma mensagem clara no campo.
* Proteja os cálculos: um campo pode estar vazio e `float("abc")` gera um erro. Envolva as conversões em `try` / `except ValueError` e use valores predefinidos.
* Não conte com `print()`; a sua saída vai para o log do servidor e não é visível no editor.

## Teste antes de ativar

* Teste cada script novo ou alterado numa organização de teste com documentos representativos, incluindo documentos com campos vazios e com valores invulgares.
* Uma versão publicada é só de leitura. Altere-a criando um rascunho a partir do **Histórico de versões**, teste o rascunho e depois torne-o a versão ativa. Mantenha a versão anterior disponível para poder voltar atrás.
* Os scripts que alteram status, criam tarefas ou exportam documentos têm efeitos a jusante. Teste-os com especial cuidado.

## Mantenha os scripts seguros e rastreáveis

* Não coloque palavras-passe, tokens ou outros segredos num script.
* Desative um script de que já não precisa (**Inativo**) em vez de o deixar ativo com um propósito pouco claro.
* Acrescente comentários curtos que expliquem a razão de negócio ("O fornecedor X envia sempre o valor líquido sem frete"), e não apenas o que o código faz.

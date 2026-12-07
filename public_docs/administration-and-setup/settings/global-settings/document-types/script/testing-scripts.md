# Testando Scripts

Um script altera dados de documentos automaticamente. Um script com falhas pode escrever valores errados em todos os documentos de um tipo de documento, por isso teste todos os scripts antes de serem executados em documentos reais. Isto é especialmente importante em ambientes de clientes, como sandbox, demo e produção.

O editor de scripts não tem um botão **Testar**. Testa-se um script processando documentos reais ou de teste, como descrito abaixo.

## Como testar um script

1. **Trabalhe primeiro numa organização de teste ou num ambiente de desenvolvimento.** Não experimente um script novo em produção.
2. **Mantenha o script inativo enquanto testa.** Crie o script ou um rascunho da versão alterada e deixe-o inativo, ou desative-o. Consulte [Ativar e gerir scripts](script-activation-and-management.md): uma versão publicada é só de leitura, pelo que as alterações são feitas num rascunho e só ficam ativas quando estiverem prontas.
3. **Escolha documentos representativos.** Inclua um documento normal, documentos com valores em falta e um documento com valores invulgares, como outras moedas ou datas.
4. **Ative o script e processe os documentos.** Carregue-os ou reinicie documentos de teste existentes para que o script seja executado no seu gatilho.
5. **Verifique o resultado.** Compare os valores dos campos com o que espera. No ecrã de validação de um documento, o registo de scripts lista os scripts que foram executados (nome, gatilho, estado, última execução e tempo gasto), para que possa ver se o seu script foi executado e se falhou.
6. **Corrija e repita.** Edite o rascunho, guarde-o e execute os mesmos documentos de novo até o resultado estar correto.
7. **Implemente.** Torne ativa a versão testada no ambiente de destino e verifique os primeiros documentos reais.

## Erros típicos

* Um **Acionar em** ou **Execution order** errado: o script é executado demasiado cedo ou demasiado tarde, ou depois de outro script que sobrescreve o seu resultado. A ordem de execução só ordena scripts com o mesmo gatilho.
* Um nome de campo mal escrito: `get_field_value` devolve então o valor predefinido, e `set_field_value` cria um campo novo em vez de preencher o existente. Verifique os nomes técnicos dos campos na página [Campos](../fields/README.md).
* Um script que funciona num documento mas falha em documentos com um valor vazio: teste sempre com valores vazios.

Se o script falhar ou não mostrar efeito, verifique primeiro o estado no registo de scripts e depois o código. O [Assistente de IA](script-ai-assistant.md) pode ajudar a explicar um erro.

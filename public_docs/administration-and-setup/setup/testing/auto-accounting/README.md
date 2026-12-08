# Contabilidade automática — teste

Auto Accounting precisa de um módulo ativado, dados mestres contábeis e uma fatura com valores ou itens de linha utilizáveis. Este guia separa as configurações que você pode verificar antes de abrir uma fatura das verificações que exigem uma conexão LN ou M3 configurada.

## Verificar as configurações do módulo

1. Abra **Configurações → Módulo → Ordem e Finanças** (grupo **Processamento de documentos** da barra lateral) e expanda o cartão **Contabilidade automática**. Cada alteração nesta página é salva imediatamente.
2. Escolha o **Tipo** do seu sistema conectado (**LN** ou **M3**). Ative a **Contabilidade automática** somente quando os dados mestres necessários e a conexão estiverem prontos.
3. Quando ativado, selecione a lista **Contas** e as listas de dimensões apropriadas ao seu sistema. Para LN, os campos visíveis são **Menu suspenso de intervalo de dimensões** e **Nome da lista de dimensões**. Para M3, são **Menu suspenso de intervalo de dimensões**, **Menu suspenso geral** e **Nome da lista de contas PO**. Use **Limpar linhas contábeis quando os dados fiscais forem editados** apenas se os usuários devem ser solicitados a remover as linhas contábeis existentes sempre que o valor líquido, o código de imposto ou o país do imposto de uma linha de imposto mudar.

<figure><img src="../../../../.gitbook/assets/dbdc-624-auto-accounting-off-pt.png" alt="Configurações do módulo Ordem e Finanças em português com a Contabilidade automática desativada e o Tipo definido como LN"><figcaption><p>A Contabilidade automática está desativada na organização de teste do Sandbox em português.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-pt.png" alt="O cartão Contabilidade automática com o interruptor ligado e Tipo M3, que mostra as listas Contas, Menu suspenso de intervalo de dimensões, Menu suspenso geral e Nome da lista de contas PO e o interruptor Limpar linhas contábeis quando os dados fiscais forem editados."><figcaption><p>Os campos exibidos quando a Contabilidade automática está ligada e o tipo é M3.</p></figcaption></figure>

## Testar com uma fatura configurada

Use uma fatura cujos itens de linha e dados mestres contábeis estejam disponíveis. Abra-a na tela de validação e selecione **Contabilidade automática**. Se a ação estiver ausente, verifique a configuração do módulo e se esta fatura é elegível. Valide a fatura antes de navegar; a aplicação salva e valida quando a ação é selecionada.

Na tela de contabilidade, verifique o seguinte com seus próprios dados LN ou M3:

1. Execute **Validate Setup** onde disponível e resolva a configuração ausente de contas ou dimensões antes de prosseguir. Um resultado verde descreve apenas as verificações do seu ambiente.
2. Verifique se a fatura deve ser atribuída pelo **total** ou por **itens de linha individuais**. Compare os valores contábeis com a fatura original.
3. Se você dividir um valor, selecione a conta pretendida para cada linha da divisão. Insira valores ou porcentagens e verifique se os valores alocados somam o valor principal. Adicione ou remova uma linha apenas quando necessário.
4. Revise qualquer **Unsettled amount** ou aviso de validação e corrija-o antes de salvar ou exportar. Confirme o resultado no sistema conectado separadamente.

A organização de teste do Sandbox usada para as capturas de tela acima não tem listas de contas e dimensões configuradas nem itens de linha de fatura para este fluxo. A tela de contabilidade, a divisão e a exportação, portanto, **não foram testadas ou mostradas aqui**. Não use as capturas de tela de configurações como prova de que a contabilização ou a exportação foi bem-sucedida.

Para a configuração específica do sistema, continue com o [guia LN](ln.md) ou o [guia M3](m3.md).

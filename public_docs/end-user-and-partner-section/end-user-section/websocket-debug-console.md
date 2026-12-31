# Verificar a ligação WebSocket

Os novos documentos só aparecem no [painel](dashboard/README.md) depois de recarregar a página? Se as listas ou os contadores deixarem de ser atualizados, os administradores podem usar a **WebSocket Debug Console** antes de abrir um ticket ou por indicação da equipa de suporte.

## Abrir a consola

Inicie sessão como administrador. Procure **WebSocket Debug Console** na pesquisa rápida ou abra `/debug-websocket` no seu ambiente, por exemplo `https://sandbox.docbits.com/debug-websocket`. Para outros problemas de ligação, o [Debug Collector](debug-collector.md) regista pedidos de rede, erros e informações sobre o ambiente da sessão.

<figure><img src="../../.gitbook/assets/diagnostic-socket-pt-20261231.png" alt="WebSocket Diagnostics com o estado da ligação, a autenticação, a origem dos dados e os testes manuais"><figcaption><p>Os comandos continuam em inglês com o perfil em português. Alguns dados da ligação e da sessão estão ocultos.</p></figcaption></figure>

## Confirmar a receção de dados

Compare três indicadores em **WebSocket Diagnostics**.

1. **Connection Status** apresenta o endereço e o estado da ligação. **Connecting...** indica uma tentativa em curso, **Connected** uma ligação aberta e **Error** um erro.
2. **Authentication** indica se a sessão está autenticada e apresenta o comprimento do token. Se vir **Connected** e **Not authenticated** em simultâneo, a ligação está aberta mas a sessão não está autenticada. Isto pode explicar a falta de atualizações.
3. **Dashboard Data Flow** mostra a origem dos dados, a última atualização, o número de documentos e o estado do indicador interno. **HTTPS API** indica que o painel usa pedidos individuais. **WebSocket** indica que usa a ligação em tempo real.

**Real-time Logs (Last 10)** apresenta até dez mensagens, a começar pela mais recente. O azul indica informação, o verde sucesso, o laranja um aviso e o vermelho um erro. Guarde as mensagens relevantes antes de limpar a lista com **Clear Logs** e reproduzir o problema.

## Executar os testes

| Comando em Manual Testing | Resultado |
| --- | --- |
| **Test WebSocket Connection** | Restabelece a ligação e regista o resultado. Volte a verificar a autenticação. |
| **Request Dashboard Data** | Pede os dados do painel através da ligação em tempo real. Compare a resposta com os documentos esperados. |
| **Export Diagnostics** | Transfere um ficheiro JSON com o estado da ligação, as mensagens recentes e o fluxo de dados. |

Em **Live Testing** pode verificar cada etapa em separado.

- **WebSocket Endpoint** apresenta o endereço utilizado. **Test Endpoint Accessibility** envia um pedido web normal. Uma resposta do servidor não garante a receção de atualizações.
- Em **Dashboard Data Request** introduza os filtros opcionais em JSON. Use `{}` para testar sem filtros adicionais. Se a resposta indicar zero documentos, verifique a organização, as permissões e os filtros.
- Em **Channel Subscription**, **Subscribe** ativa a subscrição do canal e **Unsubscribe** cancela-a. O canal predefinido é `dashboard`. Sem subscrição, não recebe as atualizações desse canal.
- **Last Response** apresenta a última resposta em JSON com data, hora e eventuais erros.

## Preparar um pedido de suporte

Após o teste de ligação e o pedido de dados, verifique as mensagens recentes. Retire os dados confidenciais do ficheiro exportado e das respostas copiadas. Ao [criar um pedido](technical-support-in-docbits/create-a-ticket.md), indique a hora, o resultado esperado e o resultado observado. Anexe os dados relevantes.

# Resolução de problemas

Se um e-mail esperado não chegar, percorra a tabela seguinte. Verifique primeiro a regra, depois o documento e, por fim, o destinatário.

| Sintoma | Causa provável | O que fazer |
| --- | --- | --- |
| Nenhum e-mail | A regra não está ativa. | Em **Configurações → Comunicação e Notificações → Notificação por e-mail**, abra o menu **Ações** da regra e selecione **Ativar**. |
| Nenhum e-mail para um documento | O documento nunca atingiu o estado da regra, ou o seu tipo difere do tipo da regra. | Compare o estado e o tipo do documento com a regra. |
| O e-mail chega mais tarde do que o esperado | O atraso da regra ainda não decorreu. O atraso mínimo é de cinco minutos. | Verifique **Unidade de tempo** e **Atraso** da regra. |
| Nenhum e-mail apesar de o atraso ter decorrido | O estado do documento mudou antes de o atraso terminar. O e-mail só é enviado se o estado não tiver mudado após o atraso. | Abra os **Registros** da regra para ver que notificações foram acionadas. |
| O modelo não pode ser selecionado na regra | Não existe modelo de e-mail para o tipo de documento. | Crie um modelo para o tipo de documento em **Configurações → Comunicação e Notificações → Modelos de e-mail** e volte à regra. Consulte [Modelos de e-mail](../e-mail-templates.md). |
| O destinatário não recebe o e-mail | **Enviar e-mail para usuário/grupo atribuído** está ativo, mas ninguém está atribuído ao documento, ou o endereço de e-mail fixo está errado. | Verifique a atribuição do documento ou o **Endereço de email** da regra. Peça também ao destinatário que verifique a pasta de spam. |
| E-mails em excesso | **Repita** está ativo com um atraso curto. | Mude para **Não repita** ou aumente o atraso. |

## Verificar os registos

Abra o menu **Ações** da regra e selecione **Registros**. O registo lista o nome do documento, a hora de acionamento, o destinatário e o estado de cada notificação. Se o documento não aparecer no registo, a regra não foi acionada para ele. Se aparecer, o e-mail foi acionado e o passo seguinte é verificar o endereço do destinatário e a pasta de spam.

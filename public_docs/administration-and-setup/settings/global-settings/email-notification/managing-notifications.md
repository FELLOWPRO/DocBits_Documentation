# Gerir notificações

Abra **Configurações → Comunicação e Notificações → Notificação por e-mail** para ver as regras da sua organização. Uma regra liga um estado de documento a um modelo de e-mail e a um destinatário. O exemplo abaixo mostra uma regra para faturas.

## Exemplo: uma fatura está pronta para validação

Antes de criar uma regra, prepare um modelo de e-mail para **Fatura** em **Configurações → Comunicação e Notificações → Modelos de e-mail**. O modelo fornece o assunto e a mensagem do e-mail.

1. Selecione **+ Novo** na página **Notificação por e-mail**.
2. Introduza um nome como **Fatura pronta para validação**, selecione **Fatura** como tipo de documento e escolha o modelo de e-mail preparado.
3. Escolha **Pronto para validação** como estado e **Médio** como prioridade. Defina **Unidade de tempo** como **MINUTOS** e **Atraso** como **10**. O atraso mínimo para minutos é cinco.
4. Selecione **Enviar e-mail para usuário/grupo atribuído**. Ative **Não repita** se a mensagem deve ser enviada apenas uma vez. Reveja o destinatário e a temporização e, depois, selecione **Salvar**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-form-en-20260930.png" alt="Regra de notificação preenchida para Fatura, Pronto para validação, atraso de dez minutos e o utilizador ou grupo atribuído"><figcaption><p><em>Imagem · inglês</em> — A regra de exemplo aberta para edição. Os seus valores mostram quando e a quem a notificação é enviada.</p></figcaption></figure>

A regra aparece agora na lista. Verifique o nome, o tipo de documento, o estado, o atraso e o destinatário antes de ativar uma regra. Uma regra que não está ativa mostra **Ativar** no menu **Ações**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-list-en-20260930.png" alt="Lista de notificações por e-mail com a regra de exemplo para Fatura"><figcaption><p><em>Imagem · inglês</em> — A regra aparece na lista.</p></figcaption></figure>

## Editar, ativar ou eliminar uma regra

Abra o menu **Ações** da linha. **Editar** abre a regra e os seus valores atuais. **Ativar** ativa uma regra inativa; uma regra ativa oferece **Desativar**. **Registros** abre o histórico de notificações da regra: para cada notificação, lista o nome do documento, a hora em que foi acionada, o destinatário e o estado, para que possa verificar se e quando foi enviado um e-mail para um documento. **Excluir** remove a regra após confirmação. Verifique os destinatários e a temporização antes de ativar ou alterar uma regra: um atraso curto combinado com **Repita** pode levar a muitos e-mails para o mesmo documento.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-actions-en-20260930.png" alt="Menu Ações de uma regra de notificação inativa com Editar, Ativar, Registros e Excluir"><figcaption><p><em>Imagem · inglês</em> — As ações disponíveis dependem de a regra estar ativa ou não.</p></figcaption></figure>

Se a lista indicar **Nenhum registro encontrado!**, crie primeiro uma regra. Se a lista de **Tipo de documento** ou de modelos de e-mail estiver vazia, configure um tipo de documento ativo e um modelo correspondente antes de voltar a este formulário.

Para mais informações sobre a configuração inicial, consulte [Configurar notificações](configuring-notifications.md). Se os e-mails não chegarem como esperado, consulte [Resolução de problemas](troubleshooting.md).

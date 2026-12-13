# Configurar notificações por e-mail

As notificações por e-mail podem avisar os destinatários quando um documento atinge um estado selecionado. Antes de criar uma notificação, certifique-se de que existe um [modelo de e-mail](../e-mail-templates.md) para o tipo de documento que pretende utilizar.

## Abrir a lista de notificações

Em **Configurações**, escolha **Comunicação e Notificações → Notificação por e-mail**. A lista mostra as regras existentes com o respetivo tipo de documento, estado, prioridade, atraso, destinatário e última alteração. Selecione **Novo** para criar uma regra.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-list-en.png" alt="Lista de configurações de notificação por e-mail com o botão Novo acima da tabela de regras"><figcaption><p><em>Imagem · inglês</em> — Selecione Novo para configurar uma notificação por e-mail.</p></figcaption></figure>

## Configurar uma regra

A caixa de diálogo **Novo** contém os seguintes controlos:

| Controlo | O que introduzir |
| --- | --- |
| **Nome** | Um nome que reconheça na lista de notificações. Use letras, números e espaços. |
| **Tipo de documento** | O tipo de documento a que esta regra se aplica. Escolha-o antes de selecionar um modelo. |
| **Selecione o modelo de e-mail** | Um modelo para o tipo de documento escolhido. O seletor fica indisponível até os modelos correspondentes serem carregados. |
| **Status** | O estado do documento que aciona a notificação. |
| **Prioridade** | **Baixo**, **Médio** ou **Alto**. O valor é guardado com a regra e apresentado na coluna **Prioridade** da lista de notificações, para distinguir regras urgentes das de rotina. |
| **Unidade de tempo** e **Atraso** | Quanto tempo esperar antes de enviar. A unidade de tempo é minutos, horas ou dias. O e-mail só é enviado se o estado do documento continuar inalterado após o atraso. Para minutos, o atraso tem de ser, no mínimo, cinco; introduza um número inteiro. |
| **Não repita / Repita** | Ative **Repita** se a notificação deve ser enviada novamente enquanto a condição se mantiver, por exemplo como lembrete de um documento que permanece no estado. |
| **Enviar e-mail para usuário/grupo atribuído** | Envia para o destinatário atribuído ao documento em vez de um endereço fixo. Isto oculta **Endereço de email**. |
| **Endereço de email** | Introduza um endereço válido quando a opção de destinatário atribuído estiver desativada. |
| **Reenviar notificação sobre reatribuição** | Envia novamente se o documento for atribuído a outra pessoa, para que o novo responsável também seja informado. |

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-create-en.png" alt="Formulário de nova notificação por e-mail com nome, tipo de documento, modelo, estado, prioridade, temporização, destinatário e Salvar"><figcaption><p><em>Imagem · inglês</em> — Escolha um tipo de documento e o respetivo modelo de e-mail e, depois, defina o acionador e o destinatário.</p></figcaption></figure>

Quando **Enviar e-mail para usuário/grupo atribuído** está selecionado, o campo fixo **Endereço de email** desaparece. O interruptor de repetição muda a etiqueta de **Não repita** para **Repita**.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-recipient-repeat-en.png" alt="Formulário de notificação com Repita ativado e Enviar e-mail para usuário/grupo atribuído selecionado"><figcaption><p><em>Imagem · inglês</em> — Use a opção de destinatário atribuído quando o responsável pelo documento deve receber o e-mail.</p></figcaption></figure>

Selecione **Salvar** para adicionar a regra à lista, ou **Cancelar** para descartar o rascunho. Se **Selecione o modelo de e-mail** não tiver opções, crie primeiro um modelo para o tipo de documento selecionado e volte depois a esta caixa de diálogo.

## Sugestões para boas regras de notificação

* **Escolha os acionadores com cuidado.** Crie regras apenas para estados em que alguém tem de agir, para que os destinatários não fiquem inundados de e-mails.
* **Use atraso e repetição com moderação.** Um atraso curto combinado com **Repita** pode enviar muitos e-mails para o mesmo documento. Comece com um atraso maior e reduza-o se necessário.
* **Prefira o utilizador ou grupo atribuído** a um endereço de e-mail fixo, para que mudanças de responsabilidade não exijam alterar a regra.
* **Mantenha os endereços fixos atualizados** quando usar **Endereço de email**, por exemplo após mudanças de pessoal.
* **Teste cada nova regra** com um documento de teste no estado selecionado e verifique o resultado nos [registos da regra](managing-notifications.md).

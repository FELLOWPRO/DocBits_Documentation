# Automações

Uma automação executa uma tarefa de acordo com um calendário, em seu nome. Descreve o que fazer e quando, e o assistente DocBits executa-a. O resultado e qualquer aprovação pendente chegam-lhe como notificações no canto superior direito.

Usos típicos: um relatório semanal sobre certificados a caducar, uma lista de segunda-feira com os contratos que terminam nos próximos 90 dias, um resumo dos novos documentos de uma base de conhecimento.

## A lista de automações

Abra **Company Brain** → **Automações**. Cada cartão mostra o nome, o calendário, por exemplo «Todo seg. em 07:00», e o estado:

| Estado | Significado |
| --- | --- |
| **Em pausa** | A automação não é executada sozinha. |
| **Next** com uma hora | A próxima execução agendada. |
| **Ended** | Um calendário único que já foi executado. Execute-o agora ou altere a hora de execução antes de o retomar. |

<figure><img src="../../.gitbook/assets/cb-automations-pt.png" alt="Separador Automações com cartões de calendários semanais, cada um Todo seg. em 07:00 e marcado Em pausa, e um cartão Nova automação"><figcaption><p>A lista de automações. Os calendários semanais dos modelos setoriais começam em pausa.</p></figcaption></figure>

Cada cartão tem três ícones: **executar agora** (reproduzir), **editar** (lápis) e **eliminar** (caixote do lixo). **Executar agora** pede confirmação e inicia uma execução adicional sem alterar o calendário.

## Criar uma automação a partir de uma frase

1. Escolha **Nova automação**.
2. Escreva o que fazer e quando, por exemplo: todas as sextas-feiras às 17h, resumir as atualizações da semana na base de conhecimento do produto.
3. Escolha **Continue com o assistente**. O assistente transforma o texto numa automação. Escolha **Configurar manualmente** para preencher os campos manualmente.

<figure><img src="../../.gitbook/assets/cb-automation-describe-pt.png" alt="Caixa de diálogo Criar uma tarefa com o assistente com o campo Descrição da tarefa e os botões Configurar manualmente e Continue com o assistente"><figcaption><p>A caixa de diálogo «Criar uma tarefa com o assistente».</p></figcaption></figure>

## Os campos de uma automação

| Campo | O que faz |
| --- | --- |
| **Name** | Aparece na lista e nas notificações. |
| **Task** | Diga o que fazer, que fontes usar e como apresentar o resultado. Nomeie os agentes que devem executar partes da tarefa e as respetivas atribuições. Ninguém acompanha uma execução, por isso o assistente não lhe pode fazer perguntas. |
| **Schedule** | **Hourly**, **Daily**, **Weekdays**, **Weekly**, **Monthly**, **Once** ou um **Custom cron** com cinco campos. As execuções distam pelo menos 5 minutos. As próximas execuções são pré-visualizadas. |
| **Timezone** | O calendário segue o relógio deste fuso horário, incluindo a hora de verão. |
| **Access** | **Read only**, **Ask first** ou **Auto**. Consulte [Aprovações e níveis de acesso](approvals.md). |
| **Conversation** | Cada execução inicia uma nova conversa, ou todas as execuções partilham uma conversa para que o assistente veja as anteriores. |
| **Include the last successful result** | Inicia cada nova conversa com o último resultado, para resumos incrementais. |
| **If the last run is still going** | O que acontece quando a execução seguinte está para começar e a anterior ainda não terminou. |
| **Missed runs** | O que fazer com as execuções perdidas enquanto o serviço esteve parado. |
| **Approval wait** | Uma execução que espere por uma aprovação mais do que este tempo falha. |
| **Max run time** | Uma execução que dure mais do que isto é interrompida. |
| **Enabled** | Liga ou desliga o calendário. |
| **Notify on success** | Notificar também quando uma execução tem êxito. Falhas, aprovações pendentes e pausas automáticas notificam-no sempre. |
| **Run model** | O assistente DocBits integrado executa todas as automações. Pode escolher outro modelo de chat ou manter o predefinido. |

## Automações dos modelos setoriais

Cada modelo setorial traz uma automação semanal, por exemplo um relatório de prazos, com o calendário «Todo seg. em 07:00». Começa em **Em pausa**. Ativa-a com o campo **Enabled** no editor. O resultado aparece no histórico do assistente. Não há envio por e-mail.

## Eliminar uma automação

O caixote do lixo interrompe uma execução em curso e elimina as execuções, as conversas e as aprovações permanentes da automação. Não é possível anular esta ação.

## Limites

* Uma automação não faz perguntas a ninguém enquanto é executada. As alterações que exigem aprovação interrompem-na e notificam-no.
* Os relatórios semanais dos modelos são uma pré-seleção automática, não uma lista completa de prazos. Verifique as fontes.
* Nos nossos testes, o resumo semanal foi executado com sucesso no arranque manual em oito dos nove modelos setoriais. Verificámos o resultado quanto ao êxito e à forma, não cada linha quanto à correção.

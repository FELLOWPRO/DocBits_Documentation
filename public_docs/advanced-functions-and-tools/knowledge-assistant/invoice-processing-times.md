# Pedir no chat a explicação dos tempos de processamento de faturas

Se uma fatura foi paga com atraso, o Company Brain pode dizer-lhe **para onde foi o tempo**. Pergunta por uma única fatura e o assistente explica o tempo de processamento passo a passo, com os dias de cada passo. Constrói a resposta a partir do histórico do documento, dos dados da fatura e do momento da importação.

{% hint style="info" %}
Esta função é opcional e está **desativada por predefinição**. Um administrador ativa-a por organização (consulte [Configurar os tempos de processamento de faturas](invoice-processing-times-setup.md)). Se o assistente não lhe der uma cronologia, pergunte ao seu administrador se **Invoice processing times** está ativado.
{% endhint %}

{% hint style="info" %}
Os exemplos desta página utilizam **faturas de demonstração inventadas**. Medimos o comportamento aqui descrito na nossa instalação de teste DocBits Local em 28 de novembro de 2026. O comportamento da função com as suas faturas e no seu ambiente não é abrangido por esta página.
{% endhint %}

## O que obtém

Para uma fatura, o assistente explica o tempo de processamento nestes passos, cada um com o número de dias:

1. **Receção**: a origem e o carimbo de data/hora em que a fatura chegou.
2. **Criação no sistema**
3. **Extração**
4. **Validação**
5. **Aprovação**
6. **Exportação**
7. **Pagamento**

Se um contrato contiver um prazo de pagamento (por exemplo num contrato-quadro), o assistente compara-o com a data de vencimento do seu ERP e indica uma contradição, se existir. Consulte [Termos contratuais](#termos-contratuais).

## Como perguntar

1. Abra **Company Brain** → **Chat**.
2. Escolha o agente **Smart Reasoning** por baixo do campo de introdução. Consulte [Escolher o agente certo](choose-the-right-agent.md).
3. Pergunte por uma fatura e indique o **número da fatura** ou o **ID do documento**.

Exemplos de perguntas (as faturas de demonstração têm números em inglês):

* «Why was invoice DEMO-UC1-R09 paid late?»
* «Where did the time go with invoice DEMO-UC1-R09?»
* «How many days did the approval of invoice DEMO-UC1-R09 take?»
* «Was the discount period missed for invoice DEMO-UC1-R09?»

O assistente precisa de **uma fatura**. Uma pergunta sobre muitas faturas ao mesmo tempo («Que faturas foram pagas com atraso este mês?») não é respondida por esta função. Consulte [Limites](#limites).

## Exemplo de resposta

Os valores provêm da fatura de demonstração inventada DEMO-UC1-R09. A formulação de uma resposta varia de caso para caso; o que pode contar é que cada passo traz os seus dias.

> **A fatura DEMO-UC1-R09 foi paga com 6 dias de atraso.**
>
> * Da receção ao pagamento: **20 dias** no total, para um prazo de pagamento de 14 dias líquidos.
> * Receção: 10 dias.
> * Aprovação: 9 dias.
> * Pagamento: 1 dia.

Como ler: as partes mais longas foram os primeiros 10 dias e os 9 dias de aprovação. Estes dois passos explicam a maior parte do atraso. Abra a fatura no DocBits para ver o histórico por detrás de cada passo.

## Termos contratuais

Os termos de um contrato, por exemplo o prazo de pagamento de um contrato-quadro, são **lidos pelo assistente a partir dos contratos numa base de conhecimento**. Não estão guardados como campos estruturados.

* Se o contrato e a data de vencimento do ERP **se contradisserem**, o assistente indica ambos os valores.
* Para uma fatura **sem contrato**, vê «no structured contract». O assistente trabalha então apenas com os dados da fatura.

## O que significa «not recorded»

Alguns passos não são registados no sistema para todas as faturas, por exemplo a aprovação, a exportação ou o pagamento. O assistente não adivinha um valor para esse passo. Escreve **«not recorded»**. Isto significa: o DocBits não tem carimbo de data/hora para este passo, não que o passo não demorou tempo.

## Porque aparece «no invoice found»

Só vê faturas da **sua própria vista**. Se o seu utilizador trabalha numa suborganização, as faturas de outras suborganizações **não são encontradas**. O assistente responde então «no invoice found» e não diz se a fatura existe noutro local. Se esperava que a fatura existisse, verifique o número da fatura e pergunte ao seu administrador em que organização está a trabalhar.

## Limites

* **Sem montantes.** O assistente explica tempos, não somas. Por exemplo, falta o montante de um desconto de pronto pagamento. Um prazo de desconto ultrapassado só pode ser reconhecido através dos dias.
* **Uma fatura por pergunta.** Ainda não existe uma avaliação sobre muitas faturas (por exemplo, tempo médio de processamento por fornecedor). Está planeada, mas não disponível.
* **O aprovador como pessoa não é avaliado.** Vê quanto tempo demorou a aprovação, não quem aprovou.
* **Dias de calendário.** Todos os dias são dias de calendário, incluindo fins de semana e feriados.
* **Valores arredondados.** O assistente arredonda. Por exemplo, uma aprovação de 8,83 dias é indicada como 9 dias.

## Mensagens que pode ver

| Mensagem | O que significa | O que fazer |
| --- | --- | --- |
| no invoice found | Não existe nenhuma fatura com este número ou ID na sua vista, ou pertence a outra suborganização. | Verifique o número ou o ID. Pergunte ao seu administrador em que organização está a trabalhar. |
| not recorded (num passo) | O DocBits não tem carimbo de data/hora para este passo. | Abra a fatura e verifique o respetivo histórico. |
| no structured contract | Não está disponível nenhum termo contratual para esta fatura. | Nada a fazer; o assistente trabalha apenas com os dados da fatura. |

Consulte também: [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md), [Escolher o agente certo](choose-the-right-agent.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

# Configurar os tempos de processamento de faturas

Com **Invoice processing times**, o Company Brain pode explicar, para uma única fatura, para onde foi o tempo de processamento: receção, criação no sistema, extração, validação, aprovação, exportação e pagamento, cada um com os dias. Esta página destina-se a **administradores**. Os seus utilizadores encontram os exemplos de perguntas em [Pedir no chat a explicação dos tempos de processamento de faturas](invoice-processing-times.md).

A função é um interruptor **por organização** e está **desativada por predefinição**.

{% hint style="info" %}
Medimos o comportamento aqui descrito na nossa instalação de teste DocBits Local em 28 de novembro de 2026. O comportamento da função com as suas faturas e no seu ambiente não é abrangido por esta página.
{% endhint %}

## Ativar

1. Abra **Company Brain** → **Settings** e escolha o separador **Organisation**. Apenas os administradores veem este separador.
2. Desloque-se até **Functions**.
3. Ative **Invoice processing times**.

A definição aplica-se a toda a organização. Na interface em alemão, o interruptor chama-se **Rechnungs-Durchlaufzeiten**.

## Pré-requisitos

* **Existem dados e histórico de faturas no DocBits.** O assistente calcula os tempos a partir do histórico do documento, dos dados da fatura e do momento da importação. Os passos para os quais o DocBits não tem registo são mostrados como «not recorded». Isto pode afetar a aprovação, a exportação e o pagamento de algumas faturas.
* **Para termos contratuais: contratos numa base de conhecimento.** Um termo como o prazo de pagamento de um contrato-quadro é **lido pelo assistente a partir dos contratos** numa base de conhecimento. Não está guardado como campo estruturado. Para faturas sem contrato, o assistente responde «no structured contract» e trabalha apenas com os dados da fatura. Se os seus utilizadores quiserem comparar datas de vencimento do ERP com termos contratuais, carregue primeiro os contratos para uma base de conhecimento. Consulte [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md).

## Quem vê que faturas

A função segue a **vista de suborganização do utilizador que pergunta**. As faturas de outras suborganizações não são encontradas: o assistente responde «no invoice found» e não dá qualquer indicação sobre se a fatura existe. Um utilizador que comunica «no invoice found» para uma fatura que existe está, por isso, muitas vezes a trabalhar numa suborganização diferente.

## O que verificar depois de ativar

1. Pergunte por **uma fatura conhecida** pelo número da fatura ou pelo ID do documento no **Chat** com o agente **Smart Reasoning**.
2. Compare cada passo e os respetivos dias com o histórico da fatura no DocBits.
3. Verifique uma fatura sem contrato: deve ver «no structured contract».
4. Verifique uma fatura com contrato: se o termo contratual e a data de vencimento do ERP diferirem, o assistente indica a contradição.
5. Verifique, como utilizador de **outra suborganização**, que a fatura não é encontrada.

## Proteção de dados

* O assistente trabalha com os dados e o histórico das faturas da **sua organização** e apenas para as faturas que o utilizador que pergunta pode ver.
* Os termos contratuais são lidos de contratos numa base de conhecimento. Verifique quem pode abrir essa base de conhecimento antes de lá colocar contratos.

## Limites desta fase

* **Sem montantes.** A função explica tempos, não somas. Falta o montante de um desconto de pronto pagamento; um prazo de desconto ultrapassado só pode ser reconhecido através dos dias.
* **Uma fatura por pergunta.** Uma avaliação sobre muitas faturas está planeada e **não disponível**.
* **Os passos não registados** aparecem como «not recorded».
* **O aprovador como pessoa não é avaliado.**
* **Dias de calendário**, arredondados: 8,83 dias de aprovação são indicados como 9 dias.

Consulte também: [Pedir no chat a explicação dos tempos de processamento de faturas](invoice-processing-times.md), [Tarefas e onde encontrá-las](tasks-and-where-to-find-them.md) e [O que pode e não pode fazer](what-it-can-and-cannot-do.md).

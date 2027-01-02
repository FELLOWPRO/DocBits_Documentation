# Detecção de duplicatas

## Detecte duplicatas e tome uma decisão informada

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-pt-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-pt-light-20261029.png" alt="Detecte duplicatas e tome uma decisão informada"></picture><figcaption><p>Detecte duplicatas e tome uma decisão informada</p></figcaption></figure>

A detecção de duplicatas protege-o de pagar ou lançar duas vezes o mesmo documento, por exemplo quando um fornecedor envia uma fatura por e-mail e novamente pelo correio. O DocBits compara os campos que escolher com outros documentos do mesmo tipo de documento dentro de uma janela de tempo e marca as correspondências. Um documento marcado não é arquivado nem bloqueado automaticamente: um utilizador compara os documentos e decide. O bloqueio da exportação de duplicatas é um interruptor separado.

## Abrir as configurações

1. Abra **Configurações → Processamento de documentos → Tipos de documentos**.
2. No cartão do tipo de documento que deseja configurar, selecione o **ícone de engrenagem** para abrir **Mais configurações**.
3. Expanda **Detecção de duplicatas**.

<figure><img src="../../../../../.gitbook/assets/dbdc666-duplicate-settings-off-pt-20261011.png" alt="Mais configurações da fatura com a secção Detecção de duplicatas aberta e as opções de deteção desativadas"><figcaption><p>As configurações da fatura apresentam quatro interruptores separados. Os seletores de campos e de intervalo aparecem quando a deteção está ativada.</p></figcaption></figure>

## Escolher o que conta como duplicata

1. Ative **Detecção de documentos duplicados**. Os seletores **Campos de detecção duplicados** e **Intervalo de detecção de duplicatas** aparecem.
2. Selecione os campos que devem coincidir. Para uma fatura, pode escolher **ID do fornecedor** e **Número da fatura**. Escolha os campos que identificam o mesmo documento no seu próprio processo. Poucos campos (por exemplo apenas **ID do fornecedor**) marcam como duplicatas muitos documentos legítimos; campos em excesso (por exemplo incluindo a data) deixam passar duplicatas reais quando um valor é lido de forma diferente.
3. Escolha um intervalo: **1 mês**, **3 meses (recomendado)**, **6 meses** ou **1 ano**. Um intervalo mais longo verifica um período maior e pode demorar mais a carregar.

O DocBits guarda cada alteração de imediato. Nas faturas, os menus de seleção dos campos e do intervalo ficam visíveis enquanto pelo menos uma das opções «Detecção de documentos duplicados» ou «Detecção de faturas duplicadas» estiver ativa. Os menus só desaparecem quando desativar as duas opções.

<figure><img src="../../../../../.gitbook/assets/dbdc666-duplicate-settings-on-pt-20261011.png" alt="Detecção de documentos duplicados ativada, com os seletores de campos e de intervalo visíveis"><figcaption><p>Ative a deteção antes de selecionar os campos de comparação e o intervalo de tempo.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-pt.png" alt="Lista de campos de comparação com o número da fatura selecionado e opções como a data de entrega e a data do pedido" width="350"><figcaption><p>O número da fatura já está selecionado. Adicione outro campo apenas se o valor tiver de ser igual nos dois documentos.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc666-duplicate-interval-options-pt-20261011.png" alt="Menu do intervalo de deteção de duplicatas com um mês, três meses, seis meses e um ano"><figcaption><p>O intervalo de três meses está assinalado como recomendado no menu.</p></figcaption></figure>

## Interruptores adicionais para faturas

Para **Fatura**, a secção oferece também três interruptores separados, cada um assinalado como **Recomendado**. Não aparecem para os outros tipos de documento. Ative apenas o comportamento de que o seu processo de faturas necessita.

| Interruptor | O que acontece | Quando utilizar |
| --- | --- | --- |
| **Detecção de faturas duplicadas** | Para faturas que ainda estão em curso (prontas para validação, a aguardar aprovação ou a aguardar exportação), são procuradas faturas relacionadas do mesmo fornecedor, que ficam disponíveis para comparação. | Quando os utilizadores devem ver faturas anteriores do mesmo fornecedor enquanto verificam uma fatura nova. |
| **Exportação de documentos duplicados em bloco** | Um documento marcado como duplicata não pode ser exportado. Apenas o documento mais recente é bloqueado, não o anterior. A exportação falha com a mensagem de que o documento está marcado como duplicata e de que as configurações da organização não permitem exportar duplicatas. | Quando um lançamento duplicado no ERP seria dispendioso. Os utilizadores têm então de resolver a duplicata (por exemplo, arquivá-la) antes da exportação, pelo que um documento marcado por engano fica retido até alguém decidir. |
| **Ignorar linha livre de impostos** (ativado por predefinição) | As linhas de fatura isentas de imposto são omitidas na construção das linhas de imposto para a exportação. | Quando o seu ERP espera linhas de imposto apenas para os montantes tributados. Verifique uma exportação de teste, pois uma linha de imposto em falta altera o que é lançado. |

## Rever um documento marcado

Quando o DocBits encontra uma correspondência, a linha do documento no **Painel** mostra um ícone de duplicata. Selecione o ícone para comparar os registos correspondentes no painel lateral. O ícone aparece apenas quando existe uma correspondência.

Ao abrir um documento marcado, o aviso de duplicata oferece **Ver duplicata**, **Continuar mesmo assim** e, se o documento ainda não tiver sido arquivado, **Arquivar**. Reveja os registos correspondentes antes de escolher uma ação. Consulte [o guia do Painel](../../dashboard/README.md) para a lista de documentos.

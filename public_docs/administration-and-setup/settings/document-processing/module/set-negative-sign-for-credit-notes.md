# Definir sinal negativo para notas de crédito

### Visão geral

A configuração **Definir sinal negativo para notas de crédito** (Set Negative Sign for Credit Notes) garante que as **notas de crédito** sejam armazenadas com **valores negativos**. Uma nota de crédito estorna ou reembolsa parte de uma fatura, portanto, na contabilidade, seus valores devem reduzir os totais — ou seja, ser negativos. Quando esta configuração está ativada, o DocBits aplica esse sinal negativo automaticamente.

Se a configuração nunca foi salva para a sua organização, o processamento do DocBits a trata como **ligada**. O interruptor na página ainda pode ser exibido como desligado até que você mesmo o defina. Se o tratamento do sinal for importante para a sua contabilidade, defina o interruptor explicitamente.

### O que faz?

Quando um documento é reconhecido como uma **nota de crédito**, o DocBits converte automaticamente os seus valores em valores negativos durante o processamento. Isso afeta os campos monetários, incluindo os valores líquidos, os valores de impostos e os totais (por exemplo, valor líquido, valor do imposto, valor total do imposto, valor líquido total e valor total).

* **Ativada** — Quando o tipo de fatura de um documento é **credit note**, os seus valores são tornados negativos (por exemplo, `150,00` torna-se `-150,00`). Quando o tipo de fatura é alterado de volta para **invoice**, o DocBits restaura os valores positivos, de modo que um documento classificado incorretamente não mantém sinais de menos desatualizados.
* **Desativada** — Os valores são mantidos exatamente como foram lidos do documento, sem alteração de sinal.

{% hint style="info" %}
A regra se aplica a documentos do tipo de documento Invoice e depende do valor do campo de tipo de fatura (valor **credit note** ou **invoice**). Documentos sem um tipo de fatura reconhecido permanecem inalterados.
{% endhint %}

### Benefícios

* **Contabilidade correta**: As notas de crédito reduzem os saldos, portanto os valores negativos são o que os seus sistemas contábeis e ERP esperam.
* **Sem edição manual**: A sua equipe não precisa inverter o sinal manualmente em cada nota de crédito.
* **Consistência**: Cada nota de crédito é tratada da mesma forma em toda a sua organização.

### Como usar

1. Vá para **Configurações**.
2. Selecione **Processamento de Documentos**.
3. Selecione **Módulo** e abra **Integração de documentos**.
4. Abra a seção **Tipo de Documento**.
5. Encontre **Definir sinal negativo para notas de crédito** e ligue ou desligue o botão.

### Quando usar este recurso

* **Mantenha ativado** se o seu sistema contábil ou ERP espera que as notas de crédito cheguem com valores negativos. Risco: a configuração altera os valores lançados; por isso, verifique o tipo de fatura dos seus documentos antes de alterá-la.
* **Desative** apenas se o seu sistema posterior já tratar o sinal por conta própria ou esperar que os valores das notas de crédito permaneçam positivos.

## Tipo de documento incorreto?

Esta definição depende de uma classificação correta das notas de crédito. Se um eDoc for guardado como Invoice, verifique primeiro a transformação, os Extraction Paths e os scripts posteriores. Siga o [guia de resolução de problemas de classificação](../../global-settings/document-types/edi/credit-note-recognized-as-invoice.md) antes de alterar sinais ou reiniciar documentos existentes.

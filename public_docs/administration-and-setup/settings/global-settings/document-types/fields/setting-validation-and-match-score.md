# Definir validação e pontuação de correspondência

**Force Validation**, **OCR** e **Match Score** decidem quando o valor de um campo precisa da atenção de uma pessoa. São configurações separadas e podem ser definidas para cada campo de um tipo de documento.

Abra **Settings → Document Processing → Document Types**, selecione **Fields** no cartão do tipo de documento e use **Search by Name** para encontrar um campo, por exemplo `invoice_id` (exibido como **Invoice number**). Clique em **Save Settings** após cada alteração.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-pt.png" alt="Linha do campo invoice_id com as colunas separadas Forçar validação, OCR e Pontuação"><figcaption><p>Forçar validação, OCR e Pontuação de correspondência são colunas separadas na linha do campo.</p></figcaption></figure>

## Forçar validação

Quando **Force Validation** está ativado, um usuário precisa confirmar o valor do campo na tela de validação. Até lá, o campo é indicado como "requer validação" e o documento não está pronto. Use-o para valores em que um erro é caro, como montantes ou dados bancários.

* É separado de **Required**. **Required** apenas verifica se o campo tem um valor; marcar um campo como obrigatório não ativa Forçar validação.
* A caixa de seleção é bloqueada para campos **Hidden**; ativar **Hidden** também desativa Forçar validação.
* Não cria uma regra de comparação nem uma expressão regular. As verificações personalizadas são configuradas separadamente; veja [Regras de validação personalizadas](../custom-validation-rules.md).

## Limite de OCR

O valor de **OCR** é a confiança mínima de reconhecimento (0 a 100) de que um valor precisa. Se a confiança de um valor extraído for menor e ninguém ainda tiver confirmado o campo, o DocBits marca o campo com uma mensagem de "baixa confiança" para que um usuário o verifique.

## Limite de pontuação de correspondência

O valor de **Match Score** é a pontuação mínima de correspondência (0 a 100) de que um valor precisa. Se a pontuação de um valor extraído for menor e ninguém ainda tiver confirmado o campo, o DocBits marca o campo com uma mensagem de "baixa pontuação de correspondência".

## Valores padrão e valores por campo

* Cada linha de campo tem o seu próprio valor de **OCR** e de **MATCH SCORE**, definido como 50 salvo alteração. Os controles deslizantes no topo gravam o seu valor em todas as linhas de uma só vez e substituem os valores por campo.
* Um valor em uma linha de campo vale apenas para esse campo; não há herança a partir dos controles deslizantes.
* Um limite mais alto produz mais avisos e mais verificações manuais; um limite mais baixo produz menos. Comece com os valores padrão e altere um limite apenas para campos que causam regularmente valores errados ou avisos desnecessários.
* **Restore defaults** redefine todas as configurações de campos do tipo de documento (não apenas os limites), imediatamente e sem confirmação. Use-o somente se quiser descartar todas as suas configurações.

Um campo é verificado nesta ordem: **Required** (valor ausente), depois **Force Validation** e, por fim, os limites de OCR e de Match Score.

Para as outras colunas, veja [Campos](README.md) e [Configurar as propriedades dos campos](configuring-field-properties-1.md).

**Quando é fiável uma correspondência?** · [Diagnóstico](../../../../../practice/50-cases.md#set-6)

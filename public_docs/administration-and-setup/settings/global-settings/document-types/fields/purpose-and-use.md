# Propósito e uso

As **Configurações de campos** controlam, por tipo de documento, como cada campo é tratado durante o processamento e a validação: se deve ser preenchido, se os usuários podem vê-lo ou editá-lo, se uma pessoa precisa confirmá-lo e qual a confiança que o reconhecimento deve ter para que um valor seja aceito sem aviso.

Abra a página em **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Campos** no cartão do tipo de documento.

<figure><img src="../../../../../.gitbook/assets/fields-page-20261207-pt.png" alt="Página Configurações de campo do tipo de documento Fatura com os controles deslizantes de reconhecimento no topo e o grupo Detalhes da fatura com uma linha por campo"><figcaption><p>Configurações de campo do tipo de documento Fatura: controles deslizantes de reconhecimento no topo, uma linha por campo abaixo.</p></figcaption></figure>

## Quando alterar as configurações de campos

* Um valor está regularmente ausente ou errado e os usuários não podem concluir um documento sem ele: marque o campo como **Obrigatório**.
* Um valor deve sempre ser verificado por uma pessoa, por exemplo um montante que será pago: use **Forçar validação**.
* Um valor é exibido apenas para informação ou é preenchido por um script: use **Somente leitura** ou **Escondido**.
* Campos demais são sinalizados com aviso de baixa confiança ou baixa correspondência, ou campos de menos: ajuste os limites de **OCR** e **PONTUAÇÃO DE CORRESPONDÊNCIA**.

## O que ter em mente

* Uma alteração vale apenas para o tipo de documento selecionado. Os outros tipos de documentos mantêm as suas próprias configurações.
* As alterações nas linhas de campos são aplicadas quando você clica em **Salvar configurações**. **Restaurar padrões**, **Criar campo** e **Criar novo grupo** agem imediatamente.
* Configurações como **Obrigatório** e **Forçar validação** mudam o que os usuários precisam fazer antes que um documento possa ser validado. Verifique alguns documentos reais após cada alteração, de preferência antes em uma organização de teste.

Os detalhes de cada coluna estão descritos em [Campos](README.md) e [Configurar as propriedades dos campos](configuring-field-properties-1.md).

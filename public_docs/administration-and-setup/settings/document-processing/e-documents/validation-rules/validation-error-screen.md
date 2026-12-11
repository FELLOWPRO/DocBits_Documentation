# O ecrã de erro de uma fatura eletrónica rejeitada

Procure o código no relatório e abra a linha indicada no XML. Resolva primeiro os erros de leitura, que podem impedir outras verificações. [Códigos do relatório de validação](validation-findings.md)

Uma e-invoice rejeitada pelo validador tem o seu próprio estado de validação de e-invoice em vez de um simples **Error**. O badge de estado no dashboard acrescenta um tooltip que indica porque é que o documento parou, para poder distinguir uma fatura rejeitada dos outros erros ao filtrar a lista de documentos. O ecrã de erro e o relatório abaixo são iguais nos dois casos.

## Exemplo 1: o ficheiro XML está danificado

Um fornecedor envia um ficheiro XML em que uma etiqueta de fecho não corresponde à etiqueta de abertura. O ficheiro não pode ser lido, por isso o DocBits para na primeira verificação, **L1 · Well-formedness**.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-xml-malformed-pt.png" alt="O ecrã de erro de um ficheiro XML danificado. A linha com erro está assinalada no XML."><figcaption><p>O ecrã de erro de um ficheiro XML danificado. A linha com erro está assinalada no XML.</p></figcaption></figure>

O ecrã tem dois lados:

* **Esquerda: o ficheiro XML.** O DocBits mostra o ficheiro com números de linha. A linha com o problema está marcada a vermelho. Use os botões acima do ficheiro para copiar o XML ou abri-lo num novo separador.
* `XML-PARSE`. Verifique a linha e a coluna indicadas. Peça a correção de etiquetas XML inválidas.

Selecione **View validation details** para abrir o [relatório de validação](validation-report.md) completo.

<figure><img src="../../../../../.gitbook/assets/einvoice-report-xml-malformed-pt.png" alt="O relatório do ficheiro danificado: um erro no nível 1 Sintaxe, com a mensagem técnica e a posição"><figcaption><p>Relatório do ficheiro danificado: um erro no nível 1 Sintaxe, com a mensagem técnica e a posição</p></figcaption></figure>

O relatório indica a posição exata (aqui a linha 5, a coluna 4081) e dá a mensagem técnica do analisador de XML. Selecione **Show in XML** para saltar para essa linha. A dica **How to fix** diz-lhe para pedir ao remetente um ficheiro corrigido.

## Exemplo 2: a fatura viola uma regra de negócio

O XML está correto, mas falta um campo obrigatório. Por exemplo, o vendedor não pode ser identificado porque a fatura não contém identificador do vendedor, identificador de registo nem número de IVA (regra `BR-CO-26`). A correção é pedir ao fornecedor uma fatura que inclua pelo menos um deles.

<figure><img src="../../../../../.gitbook/assets/einvoice-error-view-pt.png" alt="O ecrã de erro de um erro de regra de negócio: a camada L3 · Business Rules, o código da regra e um passo seguinte"><figcaption><p>O ecrã de erro de um erro de regra de negócio: a camada L3 · Business Rules, o código da regra e um passo seguinte</p></figcaption></figure>

O cartão indica a camada **L3 · Business Rules** e o código `BR-CO-26`. O relatório enumera todos os resultados da fatura, consulte [Relatório de validação](validation-report.md).

## Quando o DocBits não conseguiu verificar o documento

Nem todo o erro é uma rejeição. Se o validador não conseguir ler o ficheiro, a mensagem começa por _could not check this document_ e indica a verificação que o parou, por exemplo `XML-PARSE` para um ficheiro XML danificado ou `PDF-UNREADABLE` para um PDF que não abre. O DocBits mostra o mesmo cartão de explicação de uma fatura rejeitada, com o nome da verificação, o código e a mensagem técnica.

Trata-se de uma falha técnica, não de um veredicto sobre a fatura:

* O DocBits não marca o documento como rejeitado.
* Reinicie o processamento se suspeitar de uma falha temporária. Um ficheiro danificado exige uma cópia corrigida.

## A caixa Next step e os botões

Numa fatura eletrónica inválida a página começa com uma caixa **Next step** com a ação que ajuda neste caso. **Reject**, as transferências e a impressão estão descritos em [Próximo passo e rejeitar um documento](validation-next-step-and-reject.md).

Por baixo da caixa estão estes botões:

| Botão | O que faz |
| --- | --- |
| **Restart Processing** | Executa de novo o processamento do documento, por exemplo depois de alterar uma definição; a verificação usa as definições atuais. Um reinício de um ficheiro inalterado falha da mesma forma. |
| **View DocFlow** | Mostra o fluxo de trabalho do documento. |
| **Copy Details** | Copia os detalhes do erro, por exemplo para uma mensagem ao seu administrador. |
| **Create ticket** | Abre um pedido de suporte com os detalhes do erro. |

Selecione **Show technical details** no cartão para ver a informação técnica em bruto.

## O que fazer a seguir

* Se alterou uma definição, reinicie o processamento. Se o fornecedor corrigiu a fatura, processe o novo ficheiro como um documento separado.
* Se a verificação ficou incompleta, consulte o código antes de pedir uma correção. Um aviso pode indicar que faltam regras.

## Páginas relacionadas

* [Relatório de validação](validation-report.md): todos os resultados, nível a nível.
* [Próximo passo e rejeitar um documento](validation-next-step-and-reject.md)
* [Validação para cada tipo de documento](validation-per-document-type.md): ative a validação e defina o bloqueio.

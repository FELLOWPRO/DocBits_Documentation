# Configuração do XRechnung

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutorial de e-fatura do DocBits: processar XRechnung / ZUGFeRD (Factur-X), validar dados e automatizar fluxos de trabalho
{% endembed %}

O XRechnung é configurado como os outros formatos de documentos eletrônicos. Altere estes arquivos apenas se você mantém formatos de documentos eletrônicos para a sua organização; é necessário acesso de administrador.

## Onde encontrar

**Configurações → Processamento de documentos → Tipos de documentos**, abra **E-Doc** no tipo de documento (normalmente Fatura) e expanda o formato XRechnung. O formato lista os seus arquivos de configuração com Status (Default ou Custom), Tipo, Versão e data da última modificação. A forma de abrir, editar e testar os arquivos é a mesma que no EDI; veja as [configurações de EDI](../edi/README.md).

## Os três arquivos

| Arquivo | Tipo | O que faz |
| :--- | :--- | :--- |
| Transformation | XSLT | Converte o XML do XRechnung recebido no XML estruturado com que o DocBits trabalha. Lê valores com expressões como `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Veja o [guia de Transformation](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | Expressões XPath que mapeiam valores desse XML para campos e colunas de tabela do DocBits, por exemplo `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Para adicionar um campo, adicione um caminho para ele. Veja o [guia de Extraction Paths](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Controla a apresentação legível do documento. Veja o [guia de Preview](../edi/edi-preview-file-guide.md) e a [visualização padrão](standard-preview.md). |

Um valor deve primeiro ser fornecido pela Transformation antes que um Extraction Path possa captá-lo: para extrair um valor adicional, como uma referência do cliente, adicione-o na Transformation e depois adicione o seu caminho nos Extraction Paths.

## Alterar e testar

As versões ativas não podem ser editadas diretamente. Crie um rascunho com o ícone de lápis, altere-o, teste-o com **Documento de exemplo** e **Executar todos os passos** usando um XRechnung enviado e, em seguida, ative-o com a marca de verificação. Ativar uma versão substitui a versão ativa anterior, e as versões anteriores permanecem na lista de versões.

## Tipo de documento e notas de crédito

Um arquivo específico da organização (Custom) tem prioridade sobre o Default do formato detectado. Verifique qual nó do XML transformado fornece o tipo de documento (`invoice_type`). Para notas de crédito (códigos 381/261) exibidas como faturas, veja [Nota de crédito eletrônica reconhecida como fatura](../credit-note-recognized-as-invoice.md). O mapeamento de campos está descrito na página de [mapeamento de campos CII](versions/xrechnung-3-0.md).

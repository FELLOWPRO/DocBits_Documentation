# Mapeamentos EDI

As páginas de mapeamento EDI são tabelas de referência. Cada linha nomeia um campo do DocBits, o elemento EDI (segmento e posição, por exemplo `BIG02`) que normalmente fornece o seu valor e uma breve descrição. As linhas marcadas como "ainda não mapeado" não têm elemento de origem na referência. Use as tabelas ao preparar ou revisar a transformação e os caminhos de extração de um tipo de documento EDI; consulte as [configurações de EDI](../README.md) para saber como o EDI é configurado.

Para encontrar a hierarquia de mapeamento no aplicativo atual:

1. Abra **Configurações → Tipos de documentos** e encontre o tipo de documento que você usa para o documento eletrônico, como **Fatura**.
2. Na parte inferior do cartão **Fatura**, selecione **E-Doc** para ver os mapeamentos por formato.
3. Encontre **EDI** na lista de formatos e expanda o grupo. A hierarquia ilustrada contém **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** e **EXTRACTION PATHS**. As colunas mostram o nome, o status, o tipo, a versão e a data da última modificação de cada parte.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-pt.png" alt="Cartão “Fatura” com o link “E-Doc” na parte inferior" width="800"><figcaption><p>Para ver os mapeamentos EDI, selecione “E-Doc” no cartão do tipo de documento correspondente.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-pt.png" alt="Grupo EDI com descrição da estrutura, transformação, visualização e caminhos de extração" width="800"><figcaption><p>A coluna “Status” indica se a organização usa o arquivo padrão ou uma versão personalizada.</p></figcaption></figure>

Abra a página do tipo de mensagem com o qual você trabalha:

* [Mapeamento EDI 810 (Fatura)](edi-810-invoice-mapping.md)
* [Mapeamento EDI 850 (Pedido de compra)](edi-850-purchase-order-mapping.md)
* [Mapeamento EDI 855 (Confirmação de pedido de compra)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapeamento EDI 856 (Aviso de expedição)](edi-856-advance-shipment-notice-mapping.md)

As tabelas são ilustrativas. Confira cada mapeamento com o guia de implementação do seu parceiro e teste com um arquivo representativo antes de confiar nele.

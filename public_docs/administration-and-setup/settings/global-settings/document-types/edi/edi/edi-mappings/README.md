# Mapeamentos EDI

As páginas de mapeamento EDI são tabelas de referência. Cada linha nomeia um campo do DocBits, o elemento EDI (segmento e posição, por exemplo `BIG02`) que normalmente fornece o seu valor e uma breve descrição. As linhas marcadas como "ainda não mapeado" não têm elemento de origem na referência. Use as tabelas ao preparar ou revisar a transformação e os caminhos de extração de um tipo de documento EDI; consulte as [configurações de EDI](../README.md) para saber como o EDI é configurado.

Para encontrar a hierarquia de mapeamento no aplicativo atual:

1. Abra **Configurações → Tipos de documentos** e encontre o tipo de documento que você usa para o documento eletrônico, como **Fatura**.
2. Selecione **E-Doc** no cartão desse tipo de documento. A próxima visualização agrupa as partes de mapeamento disponíveis por formato de documento eletrônico.
3. Encontre **EDI** na lista de formatos e expanda o grupo. A hierarquia ilustrada contém **Structure Descriptor**, **Transformação**, **Pré-visualização** e **Caminhos de extração**. As colunas mostram o nome, o status, o tipo, a versão e a data da última modificação de cada parte.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Cartão do tipo de documento Fatura com o link E-Doc no rodapé"><figcaption><em>Imagem · inglês</em> — Selecione E-Doc no cartão do tipo de documento relevante. Este exemplo usa Fatura.</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Grupo de mapeamento EDI expandido com Structure Descriptor, Transformação, Pré-visualização e Caminhos de extração, mostrando os tipos JSON e XSLT"><figcaption><em>Imagem · inglês</em> — O grupo EDI expandido. A coluna Status mostra se um arquivo é a versão padrão (Default) ou uma versão personalizada (Custom) da sua organização.</figcaption></figure>

Abra a página do tipo de mensagem com o qual você trabalha:

* [Mapeamento EDI 810 (Fatura)](edi-810-invoice-mapping.md)
* [Mapeamento EDI 850 (Pedido de compra)](edi-850-purchase-order-mapping.md)
* [Mapeamento EDI 855 (Confirmação de pedido de compra)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mapeamento EDI 856 (Aviso de expedição)](edi-856-advance-shipment-notice-mapping.md)

As tabelas são ilustrativas. Confira cada mapeamento com o guia de implementação do seu parceiro e teste com um arquivo representativo antes de confiar nele.

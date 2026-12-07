# Configurações de EDI

A troca eletrônica de dados (EDI, Electronic Data Interchange) é a troca automatizada de documentos comerciais, como pedidos, confirmações de pedido, avisos de expedição e faturas, entre empresas. No DocBits, as configurações de EDI controlam como uma mensagem EDI recebida (por exemplo, uma fatura X12 810 ou um pedido de compra 850) é lida, transformada em XML e mapeada para os campos do DocBits, de modo que seja processada como qualquer outro documento.

## Onde encontrar

**Configurações → Processamento de documentos → Tipos de documentos** e, em seguida, abra **E-Doc** no tipo de documento que deseja configurar (por exemplo, Fatura ou Pedido de compra) e expanda o formato **EDI**. Normalmente, os administradores mantêm esses arquivos. Altere esses arquivos somente se você mantém os formatos de documentos eletrônicos da sua organização.

## Os quatro arquivos de configuração

Um modelo EDI consiste em até quatro arquivos por tipo de documento. O DocBits os aplica nesta ordem:

| Etapa | Arquivo | Tipo | O que faz | Guia |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Structure Descriptor | JSON | Agrupa segmentos EDI repetidos (por exemplo, `N1` a `N4`) para que os segmentos relacionados sejam lidos como uma unidade. | [Guia do Structure Descriptor](edi-structure-descriptor-file-guide/README.md) |
| 2 | Transformação | XSLT | Converte a mensagem EDI analisada no XML estruturado que o DocBits usa. | [Guia da Transformação](edi-transformation-file-guide.md) |
| 3 | Caminhos de extração | JSON | Mapeia expressões XPath nesse XML para campos e colunas de tabela do DocBits. | [Guia dos Caminhos de extração](edi-extraction-paths-file-guide.md) |
| 4 | Pré-visualização | XSLT | Controla a exibição legível do documento estruturado. | [Guia da Pré-visualização](edi-preview-file-guide.md) |

Para tabelas de referência no nível de campo por tipo de mensagem, consulte os [Mapeamentos EDI](edi-mappings/README.md). Passo a passos curtos estão na página [Vídeos de EDI](edi-videos.md). Lembre-se de que uma [nota de crédito pode ser reconhecida como fatura](../credit-note-recognized-as-invoice.md) se o código de tipo não for mapeado corretamente.

## Como funcionam as versões

Cada arquivo tem uma lista suspensa de versões no cabeçalho da sua página de detalhes, com o status de cada versão (**Ativo**, **Aprovado** ou **Rascunho**). A versão ativa não pode ser editada diretamente: escolha **Editar** para criar um rascunho, altere e teste o rascunho e, em seguida, ative-o com a marca de seleção na lista suspensa. Ativar uma versão substitui a versão ativa anterior para novos documentos, portanto teste antes de ativar.

## Recomendações

* Teste cada rascunho com **Executar todas as etapas** e um documento EDI representativo escolhido em **Documento de exemplo** antes de ativá-lo.
* Mantenha, sempre que possível, apenas uma alteração por rascunho, para saber qual alteração causou uma diferença.
* As versões anteriores permanecem na lista suspensa de versões para consulta. Um arquivo redefinido para o padrão, ou excluído, perde todas as suas versões personalizadas.
* Registre o motivo de uma alteração, por exemplo no seu próprio registro de alterações.

Se algo não funcionar como esperado, consulte [Solução de problemas](troubleshooting-5.md).

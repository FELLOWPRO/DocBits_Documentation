---
hidden: true
---

# Solução de problemas

O DocBits recebe e lê mensagens EDI; ele não as envia. Os problemas, portanto, vêm de um dos quatro arquivos de configuração das [configurações de EDI](README.md) ou da própria mensagem. Teste com **Documento de exemplo** e **Executar todas as etapas** usando o documento afetado.

| Sintoma | Causa provável | O que verificar |
| :--- | :--- | :--- |
| Segmentos relacionados (por exemplo, linhas de nome e endereço) não são agrupados | O [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) não lista o segmento ou o loop | Abra o Structure Descriptor, selecione o documento afetado como **Documento de exemplo** e clique em **Executar todas as etapas**. |
| O XML transformado está vazio ou falta um valor | A [Transformação](edi-transformation-file-guide.md) não seleciona o segmento que contém o valor | Compare as expressões `select` do XSLT com os segmentos da sua mensagem. |
| Um campo ou uma tabela do DocBits está vazio, embora o XML contenha o valor | O XPath nos [Caminhos de extração](edi-extraction-paths-file-guide.md) não corresponde à estrutura do XML | Copie o caminho do XML transformado do seu próprio documento. |
| A visualização legível parece errada, mas os valores dos campos estão corretos | A folha de estilos da [Pré-visualização](edi-preview-file-guide.md) | Corrija o arquivo PRÉ-VISUALIZAÇÃO. Uma pré-visualização correta não comprova o tipo de documento armazenado. |
| Uma alteração não tem efeito | A alteração ainda é um rascunho, ou uma versão personalizada (Custom) tem precedência sobre a padrão (Default) | Verifique qual versão está marcada como **Ativo** e o seu Status (Default ou Custom). |
| Uma nota de crédito é exibida como fatura | O código de tipo não está mapeado para o tipo nota de crédito | Consulte [Nota de crédito eletrônica reconhecida como fatura](../credit-note-recognized-as-invoice.md). |

Se um campo estiver listado como "ainda não mapeado" nos [mapeamentos EDI](edi-mappings/README.md), a referência não tem um elemento de origem para ele; adicione um na Transformação e nos Caminhos de extração se o seu parceiro o enviar.

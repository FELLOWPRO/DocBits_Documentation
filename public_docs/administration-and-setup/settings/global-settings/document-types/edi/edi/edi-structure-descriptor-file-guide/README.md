# Guia do arquivo Structure Descriptor de EDI

## 1. Visão geral

O **Structure Descriptor File** é um arquivo **JSON** que define como segmentos EDI repetidos (por exemplo, `N1`–`N4`) são agrupados em uma saída estruturada. Ele é a primeira etapa do processamento de EDI:

* **Interpretação precisa** de segmentos relacionados como unidades únicas.
* **Saída consistente** para a [Transformation](../edi-transformation-file-guide.md) e os sistemas downstream.

_Para um exemplo completo com os detalhes dos segmentos, consulte_ [_Structure Descriptor Example_](edi-structure-descriptor.md)_._

## 2. Acesso e edição básica

#### **Acessando o arquivo**

1. Nas definições, abra a lista de tipos de documentos. Localize a pedido de compra (`PURCHASE_ORDER`) e abra **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-pt.png" alt="Configuração EDI de uma pedido de compra com o cartão JSON por baixo das três etapas"><figcaption><p>O descritor encontra-se no canto inferior esquerdo, por baixo da transformação.</p></figcaption></figure>

2. Expanda **Internacional e outros** e depois **EDI**.
3. Por baixo das três etapas de processamento, abra o cartão JSON **Descritor de estrutura**. No editor, corresponde ao quarto separador.

#### **Gerenciamento de rascunhos**

Abra a lista de versões na parte superior da página. Neste exemplo, clique em **v1**. O DocBits utiliza a versão com o estado **Ativo**.

* Selecione **Editar** para criar um rascunho. A versão ativa mantém-se inalterada.
* **Excluir rascunhos**: use o ícone de lixeira 🗑️ para remover os rascunhos inativos que não estão em uso.
* **Ativar alterações**: clique no ícone de confirmação ✅ em um rascunho para aprovar e publicar suas alterações.
  * <mark style="color:red;">**Nota**</mark>: ao ativar uma nova versão, a anterior é **desativada automaticamente**.
* **Salvar** fica desativado enquanto o JSON for inválido.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-pt.png" alt="Editor JSON com a versão ativa v1 e os campos do grupo N1"><figcaption><p>Neste exemplo, N1, N2, N3, N4 e PER pertencem ao mesmo grupo.</p></figcaption></figure>

## 3. Testar com um documento de exemplo (saída interpretada)

Antes de ativar as alterações, verifique como o DocBits agrupa os segmentos da pedido de compra.

#### Uso

1. Em **Documento de exemplo**, escolha a pedido de compra de exemplo `Beispielbestellung EDI` (`edi_purchase_order.edi`). Para testar os seus dados, carregue um documento EDI do mesmo tipo e selecione-o aqui.
2. Clique em **Executar todos os passos** e aguarde a conclusão do processamento.
3. Abra **Fluxo** e selecione **XML de origem** na extremidade esquerda.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-pt.png" alt="Fluxo com o nó XML de origem selecionado e as primeiras linhas do documento EDI processado por baixo do diagrama"><figcaption><p>O XML de origem mostra os grupos antes da transformação. O XML do DocBits mostra o resultado da transformação.</p></figcaption></figure>

Procure `N1` no XML de origem. Se houver vários endereços, verifique se os segmentos `N2`, `N3` e `N4` correspondem ao endereço correto.

## 4. Passo a passo em vídeo

Um guia em vídeo para este tipo de arquivo está disponível na [página de vídeos.](../edi-videos.md)\
Use-o para acompanhar a configuração, a edição e a visualização.

**Risco:** ativar um rascunho substitui imediatamente a versão ativa para novos documentos EDI. Valide as alterações em um rascunho com **Executar todos os passos** antes de ativar.

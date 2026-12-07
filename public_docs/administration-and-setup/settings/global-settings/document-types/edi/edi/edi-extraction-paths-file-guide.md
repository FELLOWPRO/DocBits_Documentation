# Guia do arquivo de caminhos de extração EDI

A configuração **Caminhos de extração** informa ao DocBits onde encontrar os valores do documento em um documento EDI/XML estruturado. Ela mapeia campos e colunas de tabela do documento para expressões XPath. Altere essa configuração somente se você mantém os formatos de documentos eletrônicos da sua organização.

## Abrir os caminhos de extração

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos**.
2. Abra **E-Doc** no tipo de documento que deseja configurar. As capturas de tela abaixo mostram um **Pedido de compra**; os passos são os mesmos para outros tipos de documento.
3. Expanda o formato **EDI** e selecione o cartão **Caminhos de extração** (tipo JSON).

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-format-en.png" alt="Visualização antiga da lista EDI com Caminhos de extração marcados como JSON"><figcaption>O EDI tem etapas separadas de Transformação, Pré-visualização e Caminhos de extração (visualização antiga).</figcaption></figure>

Se precisar alterar outro componente EDI, use o guia correspondente de [Transformação](edi-transformation-file-guide.md) ou de [Pré-visualização](edi-preview-file-guide.md).

## Ler o mapeamento

O cabeçalho da página de detalhes mostra o formato e uma lista suspensa de versões; o selo **Ativo** identifica a versão em uso no momento. O mapeamento JSON está no editor. **Formatar** organiza o JSON para leitura; não ativa uma versão.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-path-detail-en.png" alt="Detalhes dos Caminhos de extração mostrando a versão Ativa, o editor JSON e o botão Formatar"><figcaption>O mapeamento EDI ativo de um pedido de compra.</figcaption></figure>

O JSON tem duas partes principais:

* `fields` mapeia um campo do DocBits, como `invoice_id`, para o XPath do valor no XML.
* `tables` identifica uma linha repetida com `row_path` e mapeia cada coluna da tabela com seu `name` e `path`.

Por exemplo, o mapeamento de pedido de compra mostrado inclui `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. Sua tabela `order_table` usa `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, e o caminho de cada coluna (por exemplo, `ITEM_NUMBER/text()`) é relativo a uma linha. A estrutura do seu XML e os nomes dos campos do DocBits podem ser diferentes; copie os caminhos do seu próprio documento de exemplo, e não deste exemplo.

## Criar e verificar uma alteração

**Editar** (ou o lápis na lista suspensa de versões) cria um **rascunho**. Faça as alterações no JSON nesse rascunho. **Salvar** fica desativado enquanto o JSON for inválido. Confira os nomes dos campos e os caminhos com o seu XML antes de ativá-lo. A marca de seleção do rascunho na lista suspensa ativa essa versão; ativar uma nova versão substitui a versão ativa anterior. Use o ícone de lixeira somente para excluir um rascunho indesejado.

Selecione um **Documento de exemplo** e clique em **Executar todas as etapas**. Compare os valores retornados com o documento de origem.

<figure><img src="../../../../../../.gitbook/assets/dbdc-137-edi-preview-en.png" alt="Visualização antiga do painel de teste dos Caminhos de extração com um campo ID do documento e o botão Testar"><figcaption>Teste o mapeamento selecionado com um documento de exemplo EDI real antes de ativar um rascunho (visualização antiga).</figcaption></figure>

Seu próprio documento não está na lista de exemplos? Cole o ID ou a URL do documento em **Documento de exemplo**; abra o documento enviado no DocBits para copiar o ID. Para contexto sobre esses arquivos, consulte as [configurações de EDI](README.md) e o [guia em vídeo de EDI](edi-videos.md).

## Regras efetivas e ativação

Se uma nota de crédito eletrônica aparecer como Fatura, siga o [guia de solução de problemas de classificação](../credit-note-recognized-as-invoice.md). Ele cobre a origem efetiva padrão ou personalizada, os códigos de tipo, os Caminhos de extração e a ativação segura.

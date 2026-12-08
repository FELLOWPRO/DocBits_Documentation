# Guia do arquivo de pré-visualização EDI

O arquivo **PRÉ-VISUALIZAÇÃO** controla como um documento EDI estruturado é exibido para leitura por uma pessoa. No DocBits, ele é uma configuração **XSLT**, separada do mapeamento JSON dos **CAMINHOS DE EXTRAÇÃO**. Use este guia se você mantém os formatos de documentos eletrônicos da sua organização.

## Encontrar o arquivo de pré-visualização

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos** e abra **E-Doc** no tipo de documento relevante.
2. Expanda o formato eletrônico, como **EDI**.
3. Selecione o cartão **Pré-visualização** (tipo XSLT). Esse cartão é o arquivo de folha de estilos; para testá-lo, use **Documento de exemplo** e **Executar todas as etapas** na página de detalhes (veja abaixo).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-pt.png" alt="O formato EDI expandido na administração de E-Doc com os cartões Transformação, Caminhos de extração e Pré-visualização ligados por setas e o Descritor de estrutura por baixo, cada um com Padrão e o seu tipo"><figcaption><p>Os três passos do formato EDI e o descritor de estrutura.</p></figcaption></figure>

## Entender o editor e as versões

O cabeçalho da página de detalhes mostra o formato e uma lista suspensa de versões. **Ativo** marca a versão em uso no momento. O editor contém uma folha de estilos XSLT. O HTML e o CSS dela controlam o layout e a aparência; o XSLT insere valores do documento estruturado. **Formatar** organiza o código-fonte para leitura e não ativa uma versão.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-preview-code-20261207-pt.png" alt="Passo Pré-visualização do formato EDI no separador Código com o menu pendente de versões a mostrar v1 Ativo, o botão Editar, um aviso que oferece converter o passo num modelo do construtor, o botão Formatar e a folha de estilos XSLT"><figcaption><p>A folha de estilos da PRÉ-VISUALIZAÇÃO e a sua versão.</p></figcaption></figure>

**Editar** (ou o lápis na lista suspensa de versões) cria um **rascunho** para as edições. Depois de verificar as alterações, ative o rascunho com a marca de seleção na lista suspensa. Uma versão ativada substitui a versão ativa anterior. Exclua somente um rascunho indesejado com o ícone de lixeira. **Salvar** fica desativado enquanto a folha de estilos não for um XML bem formado.

## Testar uma pré-visualização

Selecione um **Documento de exemplo** e clique em **Executar todas as etapas**. Inspecione o documento exibido para verificar se os rótulos, os valores e as linhas da tabela estão legíveis.

Para o mapeamento de campos para XML, use o [guia dos Caminhos de extração](edi-extraction-paths-file-guide.md). Para a etapa de conversão da origem, consulte o [guia da Transformação](edi-transformation-file-guide.md). O [guia em vídeo de EDI](edi-videos.md) oferece um passo a passo.

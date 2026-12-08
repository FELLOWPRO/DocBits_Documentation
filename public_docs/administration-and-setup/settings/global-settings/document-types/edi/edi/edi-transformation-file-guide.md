# Guia do arquivo de transformação EDI

A configuração **TRANSFORMAÇÃO** converte a entrada EDI no XML estruturado usado pelo DocBits. Ela é uma folha de estilos **XSLT**. Este guia é destinado às pessoas que mantêm um formato de documento eletrônico; você precisa de um documento EDI representativo para verificar uma alteração.

## Abrir a transformação

1. Acesse **Configurações → Processamento de documentos → Tipos de documentos** e abra **E-Doc** no tipo de documento que deseja configurar.
2. Expanda o formato **EDI**. Suas etapas são exibidas como cartões de pipeline. Selecione o cartão **Transformação** (tipo XSLT). As capturas de tela mostram um tipo de documento **Pedido de compra**; os passos são os mesmos para outros tipos de documento.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-pt.png" alt="O formato EDI expandido na administração de E-Doc com os cartões Transformação, Caminhos de extração e Pré-visualização ligados por setas e o Descritor de estrutura por baixo, cada um com Padrão e o seu tipo"><figcaption><p>Os três passos do formato EDI e o descritor de estrutura.</p></figcaption></figure>

## Ler a folha de estilos e a versão

O cabeçalho mostra o formato e uma lista suspensa com as suas versões; **Ativo** marca a versão em uso no momento. A folha de estilos aparece no editor. O exemplo mostrado usa `xsl:value-of` para copiar valores como o número do pedido (`//BEG/BEG03`) e a data do pedido da entrada EDI para uma estrutura XML `PURCHASE_ORDER`, com um `ORDER_LINE` para cada item de linha `PO1`. Uma transformação de fatura funciona da mesma forma, mas produz uma estrutura de fatura. O seu documento pode usar caminhos EDI diferentes. **Formatar** organiza o código-fonte para leitura; não ativa uma versão. Se você editar uma etapa padrão (Default), o DocBits primeiro cria a cópia própria da sua organização.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-pt.png" alt="Passo Transformação do formato EDI no separador Código com o menu pendente de versões a mostrar v4 Ativo, o botão Editar, o campo Documento de exemplo e a folha de estilos XSLT"><figcaption><p>A transformação EDI ativa de um pedido de compra no separador Código.</p></figcaption></figure>

**Editar** (ou o lápis na lista suspensa de versões) cria um **rascunho** para as alterações. Revise e teste o rascunho antes de ativá-lo com a marca de seleção na lista suspensa. Uma versão ativada substitui a versão ativa anterior. O ícone de lixeira exclui um rascunho indesejado; ele só é oferecido para rascunhos inativos quando existe mais de uma versão.

## Testar antes da ativação

Selecione um **Documento de exemplo**, um dos documentos mais recentes deste formato ou um ID ou URL de documento colado, e clique em **Executar todas as etapas**. Compare a saída retornada com o documento original e com os campos XML esperados.

Depois da transformação, o DocBits usa os [Caminhos de extração](edi-extraction-paths-file-guide.md) para mapear os valores XML para os campos. O [arquivo de Pré-visualização](edi-preview-file-guide.md) controla a exibição legível. Consulte o [guia em vídeo de EDI](edi-videos.md) para um passo a passo.

## Tipo de documento e ativação

* Um arquivo específico da organização (Custom) tem precedência sobre o padrão (Default) para o formato de documento eletrônico detectado.
* Verifique qual nó do XML transformado fornece o tipo de documento (`invoice_type`); o caminho depende do formato. Uma Pré-visualização renderizada não comprova o tipo de documento armazenado.
* **Salvar** armazena um rascunho; ative-o com a marca de seleção depois de testar. Salvar fica desativado enquanto o XSLT não for um XML bem formado.

Para notas de crédito exibidas como faturas (códigos de tipo 381/261), consulte o [guia de solução de problemas de classificação](../credit-note-recognized-as-invoice.md).

# Importar documentos de exemplo para o treinamento do modelo

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-pt-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-pt-light-20261029.png" alt="Diagrama das etapas de importação: preparar documentos PDF, escolher o formato, importá-los para a lista de treinamento"></picture><figcaption><p>Preparar, importar e verificar documentos de exemplo</p></figcaption></figure>

A importação adiciona documentos de exemplo à lista de treinamento de um tipo de documento. Os exemplos importados são usados por **Treinar modelo** juntamente com os exemplos de treinamento que o DocBits coleta automaticamente dos seus documentos processados.

## Preparar os documentos

* Use arquivos PDF. Outros tipos de arquivo são recusados com a mensagem de que só é possível carregar arquivos PDF.
* Escolha documentos que representem os layouts, idiomas e fornecedores que você processa. Vários exemplos diferentes são melhores do que muitas cópias do mesmo layout.
* Remova duplicados. Um documento que já está na lista é recusado como "já carregado".
* Mantenha os documentos de teste separados dos documentos de treinamento. Veja [Testando o modelo](testing-the-model.md).

## Importar os documentos

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Treinamento de modelo** no cartão do tipo de documento.
2. Clique em **Importar**. A caixa de diálogo **Carregador de documentos** é aberta.
3. Escolha o **Formato de valor e data** que corresponde aos arquivos. Ele é guardado como a origem da amostra, que é o que o DocBits aprende para a origem dos seus documentos. Por exemplo, `1.234,56` e `1,234.56` usam separadores diferentes, e `05/06/2026` é lido de acordo com o formato selecionado.
4. Arraste os arquivos PDF para a caixa de diálogo ou selecione-os com o campo de carregamento.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-pt.png" alt="Caixa de diálogo Carregador de documentos aberta a partir de Treinar modelo, com United States selecionado em Formato de valor e data, a área Arraste e solte os arquivos aqui e o campo Carregar; nenhum arquivo selecionado"><figcaption><p>A caixa de diálogo <strong>Carregador de documentos</strong> com um formato escolhido: selecione depois os arquivos.</p></figcaption></figure>

Após o carregamento, os documentos aparecem na lista de treinamento. Se o carregamento for recusado, a mensagem indica o motivo (tipo de arquivo errado ou já carregado).

<figure><img src="../../../../../.gitbook/assets/dbdc652-format-menu-pt-20261011.png" alt="Menu Formato de valor e data com opções de países e regiões, incluindo Germany e United Kingdom"><figcaption><p>Escolha o formato usado no documento, não o seu idioma de interface preferido.</p></figcaption></figure>

## Próximo passo

Quando a lista contiver documentos variados em número suficiente, clique em **Treinar modelo** na página [Treinamento de modelo](README.md). Não há um número mínimo fixo de documentos. O treinamento aplica-se a toda a sua organização, não apenas a este tipo de documento.

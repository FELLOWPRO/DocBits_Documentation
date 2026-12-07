# Gerenciar dados de treinamento

A lista de treinamento na página [Treinamento de modelo](README.md) mostra, pelo nome do arquivo, os documentos de exemplo que foram importados para o tipo de documento. Os exemplos de treinamento que o DocBits coleta automaticamente dos documentos processados não são listados aqui; são apenas contados em **Exportado** e **Company Σ**. Você pode adicionar documentos e removê-los novamente.

## Adicionar documentos

Use **Importar** para adicionar documentos PDF, veja [Importar documentos de exemplo para o treinamento do modelo](import-data-model-training.md). Um documento que já está na lista não pode ser adicionado duas vezes.

## Remover documentos

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Treinamento de modelo** no cartão do tipo de documento.
2. Na linha do documento, abra o menu de três pontos em **Ações** e escolha **Excluir**.

Remova os documentos que não são representativos, que pertencem a outro tipo de documento ou que foram importados por engano. **Excluir** entra em vigor imediatamente, não pede confirmação e não pode ser desfeito.

Não é possível editar um documento de treinamento, os seus rótulos ou os seus metadados. Para corrigir uma amostra, exclua-a e importe o arquivo corrigido.

## Depois das alterações

Clique novamente em **Treinar modelo** para que o modelo use a lista alterada e verifique o resultado com [Testar classificação](testing-the-model.md).

# Treinamento de modelo

A página em si chama-se **Treinar modelo**. Somente administradores podem abri-la.

<figure><img src="../../../../../.gitbook/assets/dbdc652-model-training-pt-20261011.png" alt="Página de treinamento de modelo do tipo de documento Fatura com as métricas de amostra, Importar, Treinar modelo, Testar classificação e a lista de documentos de treinamento"><figcaption><p>A página mostra as métricas de amostra, as ações Importar, Treinar modelo e Testar classificação e a lista de documentos de treinamento.</p></figcaption></figure>

## Visão geral

O treinamento de modelo ensina ao DocBits como reconhecer os seus documentos. Os administradores importam PDFs de exemplo, iniciam o treinamento e verificam, com novos documentos, se o DocBits atribui o tipo de documento e a origem corretos. Veja [Objetivo e uso](purpose-and-use-model-training.md) para saber quando vale a pena treinar.

A página é única: não tem abas, histórico de treinamento nem painel de estado.

Abra a página em **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Treinamento de modelo** no cartão do tipo de documento.

## Principais funções e opções

1. **Visão geral das métricas** (acima da lista):
   * **Amostra**: número de documentos de exemplo importados na lista abaixo.
   * **Exportado**: número de documentos que a sua organização processou e que o DocBits coletou automaticamente como exemplos de treinamento (por exemplo, documentos exportados ou corrigidos manualmente deste tipo). Exibido apenas quando o valor é superior a zero.
   * **Company Σ**: todos os exemplos de treinamento deste tipo de documento na sua organização: os exemplos importados mais os coletados automaticamente. Exibido apenas quando o valor é superior a zero.
   * **Overall Σ**: a mesma contagem para este tipo de documento em todas as organizações da plataforma. É um contador de toda a plataforma, não uma contagem dos seus próprios documentos. Exibido apenas quando o valor é superior a zero.
2. **Opções de treinamento e teste**:
   * **Importar**: adiciona documentos de exemplo à lista de treinamento. Só são aceitos arquivos PDF. Veja [Importar documentos de exemplo para o treinamento do modelo](import-data-model-training.md).
   * **Treinar modelo**: inicia o treinamento do modelo de classificação de toda a sua organização, não apenas deste tipo de documento. Usa os exemplos importados e os exemplos de treinamento que o DocBits coletou automaticamente. O treinamento corre em segundo plano e pode demorar vários minutos. O DocBits mostra uma mensagem quando ele começa e verifica o progresso aproximadamente a cada 10 segundos; após 30 minutos a página informa que o treinamento ainda está em curso, mas ele continua no servidor. Uma mensagem de erro aparece se o treinamento falhar.
   * **Testar classificação**: verifica qual tipo de documento e origem o DocBits atribui a um documento PDF que você carrega. Veja [Testando o modelo](testing-the-model.md).
3. **Lista de documentos de treinamento**:
   * **Nome**: nome do arquivo de cada documento de treinamento importado.
   * **Ações** (o menu de três pontos em cada linha): **Excluir** remove esse documento da lista imediatamente, sem confirmação, e não pode ser desfeito. Veja [Gerenciar dados de treinamento](manage-training-data.md).

## Requisitos e limites

* Somente administradores podem abrir a página.
* **Treinar modelo** e **Testar classificação** estão sempre disponíveis; não há um número mínimo de documentos importados. Os resultados só são significativos com amostras suficientes e variadas.
* Um documento que já está na lista não pode ser importado de novo.
* O treinamento afeta toda a organização e aplica-se apenas a documentos **novos**. Documentos já classificados não são classificados novamente.
* Não há reversão: um novo treinamento substitui o modelo anterior, e não existem versões do modelo às quais voltar. Se os resultados piorarem, corrija a lista de treinamento e treine de novo.
* O DocBits também treina novamente de hora em hora, inclusive a partir de documentos exportados e corrigidos manualmente, de modo que o modelo muda mesmo que você não clique em **Treinar modelo**. Clicar no botão apenas faz a alteração entrar em vigor mais cedo.
* Importar e treinar mudam a forma como o DocBits reconhece novos documentos. Verifique o efeito com **Testar classificação** e alguns documentos reais após cada treinamento.

## Problemas comuns

| Problema | O que fazer |
| --- | --- |
| A importação é recusada como "tipo de arquivo inválido" | Só é possível importar arquivos PDF. Converta antes os outros formatos. |
| A importação é recusada como "já carregado" | O documento já está na lista de treinamento. Escolha outros documentos. |
| A mensagem diz que o treinamento ainda está em curso | O treinamento continua em segundo plano. Aguarde alguns minutos e execute **Testar classificação**. |
| Testar classificação mostra **Fracassado** | O tipo de documento encontrado não corresponde a este tipo de documento. O resultado mostra apenas o selo **Fracassado**, sem o tipo encontrado nem pontuações. Importe mais amostras, e mais variadas, deste tipo, treine de novo e repita o teste. Veja [Boas práticas](best-practices.md). |

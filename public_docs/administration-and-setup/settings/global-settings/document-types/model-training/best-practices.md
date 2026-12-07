# Boas práticas

* **Use amostras representativas.** Importe vários documentos por layout e fornecedor que você processa, não muitas cópias do mesmo. Certifique-se de que cada amostra pertence realmente ao tipo de documento que você treina.
* **Importe apenas arquivos PDF** e selecione o **Formato de valor e data** correspondente no carregador. Veja [Importar documentos de exemplo](import-data-model-training.md).
* **Mantenha os documentos de teste separados.** Nunca teste com documentos que você usou no treinamento. Veja [Testando o modelo](testing-the-model.md).
* **Verifique após cada treinamento.** Execute **Testar classificação** com documentos dos seus principais tipos de documentos, não apenas daquele para o qual treinou.
* **Limpe a lista.** Exclua as amostras erradas ou que já não são representativas (Excluir não pode ser desfeito) e treine de novo. Veja [Gerenciar dados de treinamento](manage-training-data.md).
* **Treine primeiro numa organização de teste** quando trabalhar para um ambiente de cliente e treine em produção só depois de os resultados estarem bons.

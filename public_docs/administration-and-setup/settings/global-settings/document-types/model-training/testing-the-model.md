# Testando o modelo

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-pt-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-pt-light-20261029.png" alt="Diagrama do teste: carregar um documento de teste independente e ler o resultado"></picture><figcaption><p>Avalie com documentos de teste independentes</p></figcaption></figure>

**Testar classificação** verifica qual tipo de documento e origem o DocBits atribui a um documento. Use-o após cada treinamento para ver se o modelo reconhece corretamente os seus documentos.

Teste com documentos que **não** foram usados no treinamento; caso contrário, o resultado diz pouco sobre novos documentos.

## Executar um teste

1. Abra **Configurações → Processamento de documentos → Tipos de documentos** e selecione **Treinamento de modelo** no cartão do tipo de documento que quer testar.
2. Clique em **Testar classificação**.
3. Arraste um PDF para a caixa de diálogo ou selecione-o com o campo de carregamento.
4. Aguarde o resultado.

<figure><img src="../../../../../.gitbook/assets/site-extra-model-training-overview-pt.png" alt="Página de treinamento de modelo com os botões Importar, Treinar modelo e Testar classificação acima da lista de documentos de treinamento"><figcaption><p>O botão Testar classificação fica ao lado de Treinar modelo.</p></figcaption></figure>

## Ler o resultado

| Resultado | Significado |
| --- | --- |
| **Status** | **Success** se o tipo de documento encontrado for igual ao tipo de documento que você está testando; caso contrário, **Failed**. |
| **Doc Type** e **Doc Type Score** | O tipo de documento que o DocBits encontrou e o grau de confiança, em percentagem. Exibido apenas para **Success**. |
| **Doc Locale** e **Doc Locale Score** | A origem (país ou idioma) que o DocBits encontrou e o grau de confiança, em percentagem. Exibido apenas para **Success**. |

Para **Failed**, o DocBits mostra apenas o selo. Não mostra qual tipo de documento foi encontrado nem qualquer pontuação. O teste usa a classificação atual da sua organização, incluindo as suas regras de classificação, e não apenas o modelo treinado.

Um único teste bem-sucedido não garante o mesmo resultado para todos os documentos futuros. Teste vários documentos, incluindo diferentes fornecedores e layouts, e anote quais falham.

## Se os testes falharem

Importe mais amostras, e mais variadas, do tipo de documento que falhou, treine de novo e repita o teste com os mesmos documentos. Veja [Boas práticas](best-practices.md).

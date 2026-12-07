# Objetivo e uso: treinamento de modelo

O treinamento de modelo melhora a forma como o DocBits reconhece os seus documentos. Você fornece documentos PDF de exemplo de um tipo de documento, inicia o treinamento e o DocBits usa-os para decidir, nos novos documentos, a que tipo de documento e origem pertencem.

## Quando treinar

* Novos fornecedores ou layouts são classificados com o tipo de documento errado.
* Você adicionou um tipo de documento e quer que o DocBits o reconheça automaticamente.
* Muitos documentos de um tipo de documento precisam de correção manual do tipo.

Nem toda alteração exige treinamento. Valores de campo em falta ou errados são tratados pelas [configurações de campos](../fields/README.md), pelos [scripts](../script/README.md) ou pela configuração de tabelas e de extração, não pelo treinamento de modelo.

## O que muda e a que prestar atenção

* O DocBits também treina novamente de hora em hora, inclusive a partir de documentos exportados e corrigidos manualmente. Clicar em **Treinar modelo** apenas faz uma alteração entrar em vigor mais cedo.
* O treinamento altera o modelo de toda a sua organização, não só de um tipo de documento, e aplica-se apenas a documentos novos. Os documentos já classificados não são alterados. Não há reversão nem histórico de versões do modelo.
* Após o treinamento, os novos documentos são classificados com o modelo atualizado. Verifique depois alguns documentos dos seus principais tipos de documentos, porque um modelo alterado também pode mudar a forma como outros documentos são reconhecidos.
* Num ambiente de cliente, faça e teste as alterações numa organização de teste antes de treinar em produção.

Próximos passos: [Importar documentos de exemplo](import-data-model-training.md), [Gerenciar dados de treinamento](manage-training-data.md), [Testando o modelo](testing-the-model.md).

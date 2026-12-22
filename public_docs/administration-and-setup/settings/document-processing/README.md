# Processamento de Documentos

As configurações de **Processamento de Documentos** determinam como o DocBits lê, classifica, enriquece, valida e exporta documentos, e durante quanto tempo os conserva. Encontra-as em **Configurações**, no grupo **Processamento de Documentos**.

A maioria das áreas altera o comportamento para **todos os novos documentos** da organização. Verifique uma alteração primeiro com um documento de teste e altere uma área de cada vez, para saber que alteração teve que efeito.

| Área | Para que serve | Quando alterar |
| --- | --- | --- |
| [Tipos de documento](../global-settings/document-types/README.md) | Campos, tabelas e opções por tipo de documento. | Quando um tipo de documento precisa de outros campos ou de outro comportamento. |
| [Importar](import/README.md) | Importação automática por FTP/SFTP e e-mail. | Quando os documentos devem chegar automaticamente. |
| [Configurações OCR](ocr-settings.md) | Como o texto dos documentos é lido. | Quando falta texto ou este é lido incorretamente. |
| [Classificação e extração](classification-and-extraction/README.md) | Como o tipo de documento é reconhecido e os valores são extraídos. | Quando os documentos são atribuídos ao tipo errado ou faltam valores. |
| [Pesquisar Dados Mestres](master-data-lookup.md) | Compara os valores extraídos com os seus dados mestres. | Quando os valores devem ser completados ou verificados com dados de referência. |
| [Listas de valores](list-of-values.md) | Listas de valores permitidos para campos. | Quando um campo só deve aceitar valores definidos. |
| [Gestão de regras](rule-manager/README.md) | Regras para resolver diferenças entre os dados da fatura e da encomenda. | Quando a correspondência de PO ou a exportação precisa de regras de resolução próprias. |
| [Árvores de decisão](decision-trees/README.md) | Encaminhamento e decisões baseados em regras. | Quando os documentos devem ser encaminhados ou valorizados segundo condições. |
| [Documentos eletrónicos](e-documents/README.md) | Validação de faturas eletrónicas (por exemplo, XRechnung, ZUGFeRD). | Quando as faturas eletrónicas recebidas devem ser verificadas face às normas. |
| [Cálculo da data de vencimento](due-date-calculation.md) | Como as datas de vencimento e de desconto são derivadas das condições de pagamento. | Quando as datas de vencimento diferem das suas condições de pagamento. |
| [Exportação](export/README.md) | Para onde e como são exportados os documentos processados. | Quando os documentos devem sair do DocBits de outra forma. |
| [Módulos](module/README.md) | Interruptores para módulos opcionais, por exemplo encomendas e finanças. | Quando um módulo deve ser ativado ou desativado. |
| [Expiração de documentos](documents-expiry.md) | Durante quanto tempo os documentos são conservados antes de serem eliminados. | Quando as regras de retenção mudam. |

## Por onde começar quando algo está errado

| O que quer verificar | Guia |
| --- | --- |
| Falta texto ou este é lido incorretamente | [Configurações OCR](ocr-settings.md) |
| Um valor deve ser comparado com dados de referência | [Pesquisar Dados Mestres](master-data-lookup.md) ou [Listas de valores](list-of-values.md) |
| Uma data de vencimento é inesperada | [Cálculo da data de vencimento](due-date-calculation.md) |
| Um documento deve sair do DocBits | [Exportação](export/README.md) |
| Uma regra deve encaminhar ou alterar um documento | [Árvores de decisão](decision-trees/README.md) |

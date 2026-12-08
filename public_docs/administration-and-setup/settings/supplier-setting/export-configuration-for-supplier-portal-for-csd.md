# Portal de fornecedores e Infor CSD

A [integração de faturas Infor CSD](../../../infor-integration-and-configuration/exporting-to-infor/csd/README.md) usa fornecedores existentes. Importar os seus dados para o DocBits ou enviar uma fatura não cria nem altera o registo do fornecedor no ERP a partir do portal.

## Âmbito do modelo padrão

O [modelo M3](export-configuration-for-supplier-portal-for-m3.md) usa programas MI como `CRS620MI` e operações M3. Não é um mapeamento pronto para criar ou atualizar fornecedores no CSD. Outro URL ou um mapeamento de faturas não substitui a interface de fornecedores.

## Definir a gravação no ERP

Documente e aprove:

1. Empresa de destino, transporte e operações suportadas de criação/atualização.
2. Estado de aprovação do portal que inicia a gravação e tratamento das alterações posteriores.
3. Mapeamento de identificadores, nome, endereços, contactos, impostos e pagamentos exigidos.
4. Sistema que atribui o identificador, regras de duplicados e distinção entre criar e atualizar.
5. Resposta ERP, armazenamento do identificador e conciliação com a importação habitual.
6. Erros, responsável pela resolução e efeito de uma falha sobre a aprovação.

Teste criação, alteração posterior e rejeição fora de produção. Compare o registo ERP com o fornecedor DocBits. Enquanto a interface não for acordada e validada, mantenha o fornecedor no ERP e importe-o para o DocBits.

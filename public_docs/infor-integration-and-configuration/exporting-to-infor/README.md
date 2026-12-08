# Exportação para Infor

O DocBits troca dados com Infor M3, LN e CSD. Escolha primeiro o ERP e o sentido do fluxo.

| ERP | Faturas | Fornecedores |
| --- | --- | --- |
| M3 | API M3 ou fluxo ION/BOD aprovado. | O [modelo de portal M3](../../administration-and-setup/settings/supplier-setting/export-configuration-for-supplier-portal-for-m3.md) usa programas MI do M3. |
| [Infor LN](ln/README.md) | API de faturas LN ou fluxo ION/BOD aprovado. | Importar fornecedores existentes; acordar separadamente a gravação a partir do portal. |
| [Infor CSD](csd/README.md) | ION/BOD com transformação e destino acordados. | Importar vendors existentes; acordar separadamente a gravação a partir do portal. |

**ERP → DocBits** importa fornecedores, pedidos e recebimentos necessários à identificação e correspondência. **DocBits → ERP** envia faturas de fornecedores existentes. **Portal → ERP** cria ou altera dados mestre através de uma interface própria.

O IDM armazena documentos; o ION transporta mensagens. Nenhum deles comprova, por si só, a aceitação de uma fatura no ERP. Use a [lista de verificação LN e CSD](integration-checklist.md).

# Infor LN · Configuração e aceitação

Confirme as empresas financeira e logística e o ID do fornecedor. Escolha a API de faturas LN ou ION/BOD e verifique o número no LN.

[Integração com Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md)

1. **Âmbito** — Defina organização de teste, funções e critérios mensuráveis. Verifique também um acesso negado com uma conta normal. [Configuração e aceitação](implementation.md)
2. **Dados mestre** — Compare fornecedor e linha da encomenda com os dados mestre. Mapeie número, moeda e imposto nos campos de destino. [LN](../infor-integration-and-configuration/importing-customer-master-data/ln/README.md)
3. **Mapeamento** — `inv-4711` → `PO-45001234` → 3.075,00 EUR · [Integração com Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md) · [Verificar uma fatura em 5 minutos](invoice-check.md)
4. **Teste** — Teste uma correspondência e uma divergência. Registe valores esperados, reais e ID externo. Em caso de falha, pare e restaure a última configuração verificada. [Teste de Automação de Faturas com DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Lista de verificação das integrações LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Compare destino, hora e ID externo antes de reenviar. [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

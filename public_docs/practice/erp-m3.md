# Infor M3 · Configuração e aceitação

Para ION, verifique o ponto de ligação e a divisão de destino. Na API, compare a primeira linha rejeitada com o mapeamento e a resposta do M3.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Âmbito** — Defina organização de teste, funções e critérios mensuráveis. Verifique também um acesso negado com uma conta normal. [Configuração e aceitação](implementation.md)
2. **Dados mestre** — Compare fornecedor e linha da encomenda com os dados mestre. Mapeie número, moeda e imposto nos campos de destino. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Mapeamento** — `inv-4711` → `PO-45001234` → 3.075,00 EUR · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Verificar uma fatura em 5 minutos](invoice-check.md)
4. **Teste** — Teste uma correspondência e uma divergência. Registe valores esperados, reais e ID externo. Em caso de falha, pare e restaure a última configuração verificada. [Teste de Automação de Faturas com DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Guia de Diagnóstico de Exportação da API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Compare destino, hora e ID externo antes de reenviar. [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

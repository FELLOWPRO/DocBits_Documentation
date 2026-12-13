# SAP · Configuração e aceitação

Defina empresa, fornecedor, código fiscal e referência externa. Peça à equipa SAP para confirmar a referência no ambiente de teste.

Confirme a interface e os campos obrigatórios com a equipa SAP. Este teste não pressupõe um conector específico.

1. **Âmbito** — Defina organização de teste, funções e critérios mensuráveis. Verifique também um acesso negado com uma conta normal. [Configuração e aceitação](implementation.md)
2. **Dados mestre** — Compare fornecedor e linha da encomenda com os dados mestre. Mapeie número, moeda e imposto nos campos de destino. [Planear a integração com a API do DocBits](../advanced-functions-and-tools/api-integration/README.md)
3. **Mapeamento** — `inv-4711` → `PO-45001234` → 3.075,00 EUR · [Planear a integração com a API do DocBits](../advanced-functions-and-tools/api-integration/README.md) · [Verificar uma fatura em 5 minutos](invoice-check.md)
4. **Teste** — Teste uma correspondência e uma divergência. Registe valores esperados, reais e ID externo. Em caso de falha, pare e restaure a última configuração verificada. [Importar e exportar dados com a API do DocBits](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Diagnóstico por sintoma](diagnosis.md)

Compare destino, hora e ID externo antes de reenviar. [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

# A primeira fatura em 15 minutos

Use um ambiente de teste sem aprovações automáticas, envios ou exportações para produção. Sem permissão de carregamento, pode verificar o ficheiro e os resultados guardados offline.

## 0–3 min · Pacote de formação de workflows

Transfira o pacote de formação e abra a fatura de exemplo. Verifique o número e a moeda. A fatura é fictícia e não deve ser paga.

**WF-TRAINING-001** · EUR · `training-invoice.pdf` · [Pacote de formação de workflows](../administration-and-setup/workflow/workflow-training-kit.md)

[Cliente · faltam faturas](50-cases.md#chat-1)

## 3–6 min · Importação Manual

Importe o PDF uma única vez na organização de teste. Anote o ID. Se o processo demorar, consulte o histórico e procure pelo número antes de considerar novo carregamento.

[Importação Manual](../end-user-and-partner-section/end-user-section/how-to-import-documents/manual-import.md) · [Estado dos documentos](../end-user-and-partner-section/end-user-section/dashboard/document-status.md) · [Fluxo do documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)

[Consultoria júnior · configurar notas de crédito](50-cases.md#chat-2)

## 6–10 min · Ecrã de validação

Compare as duas linhas com o original. Se houver divergências, verifique por ordem o texto OCR, o mapeamento do campo e a regra de validação.

| Linhas | Líquido | Imposto | Total |
| --- | --- | --- | --- |
| 10 × 100 + 5 × 100 | 1 500 EUR | 285 EUR | 1 785 EUR |

[Verificação de campos de cabeçalho: de onde vêm os dados](../end-user-and-partner-section/end-user-section/validation-screen/header-field-check.md) · [Verificações Automáticas na Tela de Validação](../end-user-and-partner-section/end-user-section/validation-screen/automatic-checks-on-the-validation-screen.md) · [Texto Ausente na Extração de OCR](../end-user-and-partner-section/end-user-section/validation-screen/troubleshooting/missing-text-in-ocr-extraction.md)

[Consultoria sênior · verificar uma regra](50-cases.md#chat-3)

## 10–15 min · Caso Advanced: encaminhamento de faturas

Consulte as respostas guardadas. No exercício, os montantes superiores a 1 000 EUR seguem para revisão, incluindo esta fatura. As ações simuladas não comprovam a aprovação nem o lançamento no ERP.

[Administração da organização · alterar a extração de códigos QR](50-cases.md#chat-5)

[Caso Advanced: encaminhamento de faturas](../administration-and-setup/workflow/advanced-workflow-case-study.md) · [Configurar e testar aprovações de faturas](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/README.md) · [Histórico de Aprovação](../administration-and-setup/settings/global-settings/document-types/more-settings/approval/approval-history.md)

## Testes de aceitação

Valide a estrutura antes de testar a lógica. Cada caso JSON varia os dados de entrada em separado. Verifique os sete resultados guardados com o script fornecido.

| JSON | EUR | Resultado esperado |
| --- | --- | --- |
| `above` | 1 785 | `REVIEW` |
| `below` | < 1 000 | `STANDARD` |
| `boundary` | 1 000 | `STANDARD` |
| `just-above` | 1 000.01 | `REVIEW` |
| `missing` · `invalid-number` | — | `DATA_ERROR` |
| `other-invoice` | — | `failed_condition` |

[Pacote de formação de workflows](../administration-and-setup/workflow/workflow-training-kit.md) · `python3 verify_results.py` · `acceptance-record-template.json`

Vídeo curto · [Validar um Workflow](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pt/4a66f115ff05dbc3/index.html?v=short-workflow-validate) · [Legendas](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-validate/v1/pt.vtt)

* `00:00` · Validar verifica a montagem
* `00:16` · Clique na mensagem para achar o cartão
* `00:26` · Sem mensagens: o Workflow é válido
* `00:32` · Primeiro validar, depois testar

## Verificar o destino após a aprovação

**M3** · Compare a empresa, o número da fatura, o montante e a resposta da transação. [Guia de Diagnóstico de Exportação da API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

**LN** · Verifique o mapeamento de impostos e linhas e o número externo. [Configuração LN](../infor-integration-and-configuration/exporting-to-infor/ln/ln-configuration.md)

**IDM** · Procure no arquivo pelo tipo e pela chave. A presença do documento não comprova o lançamento contabilístico. [Exportar para o IDM](../infor-integration-and-configuration/exporting-to-infor/exporting-to-idm.md)

[Lista de verificação das integrações LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md) · [Mapeamento de Exportação de Documentos](../infor-integration-and-configuration/exporting-to-infor/document-export-mapping.md)

Passo seguinte · [50 casos práticos por tarefa](50-cases.md) · [O que pretende fazer no DocBits?](README.md)

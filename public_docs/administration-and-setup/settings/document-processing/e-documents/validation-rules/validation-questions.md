# As doze perguntas do assistente de validação

Em **Configuração de Validação**, selecione **Editar respostas** e depois **Personalizado**. O assistente parte do perfil B2B nacional. As perguntas abaixo resumem as opções.

[Configuração da validação e versões aceites](validation-setup.md)

## Formatos aceites

| Pergunta | Efeito da escolha |
| --- | --- |
| 1. Que versões de XRechnung aceita? | Selecione as versões usadas pelos fornecedores. Uma versão excluída interrompe a validação antes da verificação do esquema. |
| 2. Que perfis aceita? | MINIMUM e BASIC WL não incluem linhas de fatura. Confirme se o ERP precisa delas. |
| 3. Aceita PDF/A-1 e PDF/A-2? | O DocBits espera PDF/A-3. Se aceitar versões anteriores, `PDFA-NOT-A3` passa a aviso e a verificação do XML prossegue. |

## Dados bancários

| Pergunta | Efeito da escolha |
| --- | --- |
| 4. Aceita faturas sem IBAN? | A falta de certos dados de pagamento (`BR-50`) gera um aviso. Se houver IBAN, o DocBits verifica os dígitos de controlo. |
| 5. Aceita apenas IBAN alemães? | Com esta restrição, qualquer prefixo diferente de DE gera um erro. |
| 6. O BIC é obrigatório nas transferências? | Se for obrigatório, um BIC em falta ou inválido gera um erro. Se for opcional, um formato inválido gera um aviso. |

## IVA e arredondamentos

| Pergunta | Efeito da escolha |
| --- | --- |
| 7. Aceita a autoliquidação do IVA? | Se não aceitar, a categoria `AE` gera um erro. |
| 8. Aceita transmissões intracomunitárias? | Se não aceitar, a categoria `K` gera um erro. O código do ERP é atribuído na exportação. |
| 9. Que diferença de arredondamento admite? | Com 0,00 € aplicam-se as regras habituais. Com 0,01 € ou 0,05 € o DocBits aplica a tolerância aos montantes que consegue recalcular para o IVA, o total com IVA e o saldo a pagar. |

Para um total calculado de 119,00 € com uma tolerância de 0,01 €, 119,01 € ainda está dentro do limite. Com 119,02 € surge `VAL-AMOUNT-SUM-MISMATCH`. As regras `BR-CO-14`, `BR-CO-15` e `BR-CO-16` só passam a avisos para os totais que o DocBits conseguiu recalcular.

[Associar categorias de IVA de faturas eletrónicas a códigos ERP](../tax-code-mapping.md)

## Referência e tratamento de erros

| Pergunta | Efeito da escolha |
| --- | --- |
| 10. Quando exige a referência do comprador (BT-10)? | Se for opcional, `BR-DE-15` passa a aviso. Por predefinição é obrigatória em XRechnung. Pode exigi-la em todos os formatos verificados. Os organismos públicos alemães usam frequentemente a Leitweg-ID. |
| 11. O que acontece se houver erros? | A rejeição ativa o bloqueio. Se prosseguir, o relatório mantém os erros. O modo de registo apenas converte erros em avisos, exceto quando a verificação teve de parar. Nesse modo não há bloqueio nem notificação ao fornecedor. |
| 12. Pretende avisar o fornecedor? | Reveja esta opção mesmo com o bloqueio desativado. Em **Ações**, escolha o agente para cada ocorrência. |

O assistente mantém os níveis de gravidade ajustados manualmente. Antes de guardar, confirme as versões, os perfis, o bloqueio e as notificações. Os relatórios anteriores permanecem inalterados.

[Gravidade das regras](validation-rule-severities.md) · [Encaminhamento de notificações](../notification-routing.md)

# Resolução de problemas

Problemas típicos com campos e como encontrar a configuração por trás deles. Todas as configurações estão na página **Configurações de campos**: **Configurações → Processamento de documentos → Tipos de documentos** e, em seguida, **Campos** no cartão do tipo de documento.

| Sintoma | O que verificar |
| --- | --- |
| Um campo permanece vazio após a extração | Na linha do campo, verifique **Usar IA**. **Não** significa que a extração por IA não preenche o campo; **Padrão** mantém o comportamento integrado do campo. |
| Um documento não pode ser validado e um campo está marcado como obrigatório | O campo é **Obrigatório** e não tem valor. Preencha o campo ou desative **Obrigatório** para o tipo de documento se o valor nem sempre estiver presente. |
| Um campo mostra "requer validação" | **Forçar validação** está ativado para o campo. Um usuário precisa confirmar o valor na tela de validação. Desative-o somente se o valor não precisar de verificação manual. |
| Um campo mostra uma mensagem de baixa confiança ou baixa pontuação de correspondência | A confiança de reconhecimento está abaixo do limite de **OCR**, ou a correspondência está abaixo do limite de **Pontuação de correspondência** do campo (ou dos controles deslizantes padrão no topo). Verifique o valor; reduza o limite somente se os avisos não forem úteis. |
| Um campo não pode ser editado | **Somente leitura** está ativado para o campo. |
| Um campo não é exibido | **Escondido** está ativado para o campo. Ativar Escondido também desativa Obrigatório e Forçar validação. |
| Uma alteração não tem efeito | **Salvar configurações** não foi clicado, ou você alterou outro tipo de documento. As configurações são salvas por tipo de documento. |
| Muitos campos mudaram de uma vez | A caixa de seleção no cabeçalho de uma coluna ativa ou desativa essa coluna para todos os campos do tipo de documento. Revise as linhas antes de salvar, ou observe que **Restaurar padrões** redefine todas as configurações de campos do tipo de documento imediatamente, sem confirmação. Os controles deslizantes de OCR e de pontuação de correspondência sobrescrevem o valor de todas as linhas. |

Para o significado de cada coluna, veja [Campos](README.md) e [Definir validação e pontuação de correspondência](setting-validation-and-match-score.md).

# Solução de problemas

## Solução de problemas comuns

### Os campos não correspondem aos documentos digitalizados:

* Compare o layout com o documento de exemplo: abra o layout no **Layout Builder** e use **Document**, acima do canvas, para mostrar o documento digitalizado ao lado dos campos.
* Verifique se o campo que você vê no canvas é o campo que você pretende. Selecione-o e leia o **Field Name** em cinza no painel **Properties** — dois campos podem ter rótulos parecidos, e o nome técnico é o que é capturado.
* Verifique se o campo está onde as pessoas esperam. **Structure** mostra o layout em árvore na ordem em que aparece no documento; selecione uma linha ali para selecionar o mesmo elemento no canvas e arraste grupos e campos no canvas para reordená-los.
* Se um campo estiver faltando no ecrã, abra **Fields**, mude o filtro para **Unused** e arraste o campo para o grupo a que ele pertence.

### Um campo não pode ser preenchido ou não está visível no documento:

* Selecione o campo e verifique as **Properties** dele: **Readonly** mantém o campo visível mas não editável, **Hidden** mantém-no fora do layout. Ambos são definidos por layout, de modo que o mesmo campo pode se comportar de forma diferente nos ecrãs de validação, aprovação, rejeição e revisão.
* **Element width** decide quanto da linha um campo ocupa — 25, 33, 50, 66, 75 ou 100 por cento da largura.

### Os dados não são extraídos corretamente:

* O Layout Builder decide apenas quais campos são exibidos e em que ordem. A extração, o OCR e a correspondência são configurados no próprio campo: acesse **Settings → Document Processing → Document Types**, encontre o tipo de documento e selecione **Fields**.
* Verifique a qualidade da captura no documento de exemplo, na pré-visualização **Document**, antes de alterar o layout — um campo capturado incorretamente ali é um problema de configurações de campos ou de modelo, não de layout.

### Validação de dados com falhas:

* As regras de validação não fazem parte do layout. Verifique-as nas configurações **Validation Rules** do tipo de documento e nas configurações **Fields** do campo afetado.
* No layout, **Readonly**, **Hidden** e um **Label** apenas mudam o que o usuário vê; não podem tornar um valor válido ou inválido.

### O layout não pode ser salvo:

* Uma caixa de diálogo lista o que está errado: o layout não tem nome, um campo é usado duas vezes, um grupo está vazio ou um campo já não existe nas configurações de campos do tipo de documento. Selecione uma entrada para saltar para o elemento e corrigi-lo. Para campos em falta, **Remove missing fields (and save)** remove os elementos afetados e salva; depois coloque o campo de novo com o novo nome. Veja [Salvar e aplicar alterações](save-and-apply-changes.md).
* **Salvar** fica esmaecido enquanto nada tiver mudado. Um layout **System default** não tem botão **Salvar** — clone-o primeiro.

### Uma alteração de layout não chega aos documentos:

* Selecione **Salvar** no cabeçalho do Layout Builder — um layout só é guardado quando você o salva.
* Cada ecrã tem os seus próprios layouts e as suas próprias regras: as abas **Field Validation**, **Approval**, **Reject** e **Review** contêm layouts separados, portanto uma regra do ecrã de aprovação nunca altera o ecrã de validação.
* Verifique se o documento realmente recebe este layout. Abra **Selection rules** do ecrã e veja a regra que corresponde à origem do documento — as regras são avaliadas por prioridade e a primeira correspondência vence. A linha **FALLBACK** é o layout usado quando nenhuma regra corresponde.
* O layout **System default** pode ser visualizado, mas não alterado. Selecione **Clone** no cartão dele, edite a cópia e aponte uma regra de seleção para ela.

### Os layouts de documentos são confusos ou ineficientes:

* Agrupe campos relacionados em vez de listar tudo em um único bloco e coloque no início de cada grupo os campos de que as pessoas precisam primeiro.
* Mantenha lado a lado os campos que andam juntos com **Element width** e use **Tab index** para definir a ordem em que o teclado percorre os campos.
* Use a vista **Table** do canvas para itens de linha — uma tabela longa de itens de linha é mais fácil de ler quando as colunas importantes vêm primeiro.

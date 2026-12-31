# Configurar uma nova versão de um formulário

Quando um formulário que o DocBits já processa muda de um ano para outro, alguns campos podem ser adicionados ou mudar de posição. Para processar as duas versões, copie o subtipo anterior e configure a cópia como um novo subtipo do mesmo tipo de documento. Mantenha o subtipo anterior enquanto ainda receber formulários antigos. Faça essa configuração em cada organização, sem precisar escrever código.

## Procedimento

Execute as etapas de 2 a 9 na **organização de teste**. Altere a **organização de produção** apenas na etapa 10, após a aprovação nos testes.

1. **Compare os formulários.** Verifique os campos, suas posições e o número de páginas. Anote cada diferença para ajustar a configuração. Guarde um exemplo de cada versão para os testes da etapa 9.
2. **Copie o subtipo anterior.** Em **Subtipos de documentos**, abra o menu **Ações** do subtipo anterior e selecione **Copiar**. Inclua o ano da nova versão no nome. Não será possível alterar esse nome depois. Em seguida, abra **Editar** e defina o título. Consulte [Usando ações](using-actions.md).
3. **Verifique os campos e o layout.** A cópia inclui os layouts e os campos dos grupos que pertencem ao próprio subtipo. Adicione novamente os campos inseridos em um grupo do tipo de documento. Algumas configurações, como a lista de valores e o rótulo do campo, também podem faltar. Compare cada campo com o correspondente no subtipo anterior. Além da lista de configurações, examine um documento de teste processado com o novo subtipo. Adicione, remova ou mova os campos conforme a nova versão. Para a etapa 8, anote todos os campos adicionados, renomeados ou removidos. Consulte [Configurar subtipos](configure-subtypes.md).
4. **Vincule novamente os scripts.** Os scripts restritos ao subtipo anterior não são copiados. Na [seção de scripts](configure-subtypes.md#roteiros), vincule ao novo subtipo os scripts necessários e ative-os.
5. **Defina como atribuir o novo subtipo.** A cópia não altera as regras existentes. As regras que especificam o subtipo anterior continuam a atribuí-lo mesmo aos novos formulários.
   * Verifique todas as [regras de classificação](../../document-processing/classification-and-extraction/README.md#classification-rules) que indicam o subtipo anterior. Crie uma regra para o novo subtipo com um padrão exclusivo da nova versão, como o código de barras dela. A caixa de diálogo não aceita um padrão já utilizado por outra regra. Se você alterar a regra anterior, os formulários antigos que atenderem a essa regra também receberão o novo subtipo.
   * Se a sua organização usa [modelos de IA](../../document-processing/classification-and-extraction/README.md#ai-models), verifique o subtipo de documento dos rótulos. A janela de edição de um rótulo não permite selecionar o subtipo. Peça ao seu consultor DocBits que altere a atribuição.
6. **Revise as demais referências ao subtipo anterior.** Essas configurações não se aplicam automaticamente à cópia. Adicione o novo subtipo sempre que o comportamento deva ser o mesmo e mantenha o anterior enquanto receber formulários antigos.
   * Confira as [condições](rule-conditions-applies-when.md) relativas ao subtipo nas regras de validação, transformação e seleção de layout.
   * Revise as [regras de seleção de layout](layout-manager/layout-selection-rules.md) que apontam para um layout do subtipo anterior. A cópia tem layouts próprios.
   * Verifique os [fluxos de trabalho](../../../workflow/README.md) com condições baseadas no subtipo.
   * Examine os scripts de todo o tipo de documento que verificam o subtipo no código.
7. **Importe exemplos e treine o modelo.** [Importe arquivos PDF de exemplo](model-training/import-data-model-training.md) da nova versão e inicie o treinamento. Ele afeta toda a organização e se aplica apenas a documentos novos. [Teste a classificação](model-training/testing-the-model.md) antes de usar o resultado. O treinamento registra o tipo de documento e a origem da amostra, mas não o subtipo. Por isso, a etapa 5 continua sendo necessária.
8. **Atualize a exportação.** O DocBits seleciona a configuração de exportação pelo tipo de documento. Assim, as duas versões usam a mesma configuração.
   * Inclua no arquivo de mapeamento ou de exportação, por exemplo, na saída XML, todos os campos adicionados na etapa 3 que o sistema de destino exige. Revise as entradas dos campos renomeados ou removidos e mantenha as que a versão anterior ainda utiliza. Consulte [Exportação](../../document-processing/export/README.md).
   * A configuração para exportar linhas de pedidos de compra sem correspondência é armazenada por subtipo e não é copiada. A página de configurações de pedidos de compra não permite escolher o subtipo. Se o anterior tiver um valor específico, peça ao consultor DocBits que o configure para o novo subtipo.
9. **Teste com documentos reais.** Na organização de teste, processe vários formulários da nova versão e pelo menos um da anterior. Confira o subtipo, os valores dos campos, o layout, o fluxo de trabalho e o resultado da exportação. Se o subtipo estiver incorreto, volte à etapa 5.
10. **Repita a configuração em produção.** Execute as etapas de 2 a 8 na organização de produção e confira os primeiros documentos processados. A chave interna do subtipo inclui a organização. Selecione ou digite novamente o subtipo nas regras, sem copiar o valor da organização de teste. Exclua o subtipo anterior somente quando não receber mais formulários antigos e não restar nenhum documento dessa versão.

Só é preciso implantar software se um script, uma exportação ou uma integração exigir código novo.

## Responsabilidades e comprovação

| Etapa | Pré-requisito | Responsável | Evidência |
| --- | --- | --- | --- |
| 1. Comparar formulários | Novo formulário e subtipo anterior | Consultor | Anotações e arquivos de exemplo |
| 2. Copiar o subtipo | Etapa 1 | Administrador | Novo subtipo na lista com nome e título |
| 3. Conferir campos e layout | Etapas 1 e 2 | Administrador | Comparação das configurações, prévia do layout e lista de alterações |
| 4. Vincular scripts | Etapas 2 e 3 | Administrador | Lista de scripts ativos |
| 5. Definir a atribuição | Etapa 2 | Administrador | Regra de classificação com o novo subtipo |
| 6. Revisar referências | Etapas 2 e 3 | Administrador | Lista de regras e fluxos verificados |
| 7. Importar e treinar | Etapa 1 e exemplos | Administrador | Lista de treinamento e resultado do teste de classificação |
| 8. Atualizar a exportação | Lista de campos da etapa 3 | Responsável pelo ERP | Arquivo de mapeamento com os campos novos |
| 9. Testar documentos | Etapas de 3 a 8 | Consultor | Documentos processados das duas versões |
| 10. Configurar em produção | Teste da etapa 9 aprovado | Administrador | Subtipo em produção e primeiros documentos processados |

## Páginas relacionadas

* [Subtipos de documentos](document-sub-types.md)
* [Configurar subtipos](configure-subtypes.md)
* [Usando Ações](using-actions.md)
* [Treino de modelos](model-training/README.md)
* [Classificação e extração](../../document-processing/classification-and-extraction/README.md)
* [Condições da Regra (Applies when)](rule-conditions-applies-when.md)
* [Exportação](../../document-processing/export/README.md)

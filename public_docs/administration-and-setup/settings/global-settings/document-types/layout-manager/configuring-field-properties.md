# Configurar propriedades dos campos

O **Layout Builder** controla como um campo aparece num layout de documento: o seu rótulo, a sua largura e o seu comportamento enquanto alguém edita um documento. É independente das [Configurações de Campos](../fields/configuring-field-properties-1.md) do tipo de documento, onde configura os valores obrigatórios, a validação, o OCR e a correspondência.

O painel **Properties**, à direita do construtor, está sempre aberto e acompanha o que selecionar, pelo que pode percorrer o layout e ajustar um campo a seguir ao outro sem sair do ecrã.

## Selecionar o campo que pretende alterar

1. Aceda a **Settings → Document Processing → Document Types** e selecione **Layouts** no cartão de um tipo de documento.
2. Selecione **Edit** no layout que pretende alterar. O Layout Builder abre no separador **Fields**.
3. Selecione o campo na área de edição, ou uma linha no separador **Structure** ou **Fields**. O campo fica realçado e o painel **Properties** apresenta-o: o rótulo e, logo abaixo do título, o nome técnico do campo com um ícone de copiar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder com o campo Invoice number selecionado na área de edição da fatura; o painel Properties à direita mostra o rótulo Invoice number, o nome técnico invoice_id com um ícone de copiar e a secção Display com Element Width in Percentage 50 e as predefinições 25, 33, 50, 66, 75 e 100"><figcaption><p>O painel Properties mostra o campo selecionado, aqui <strong>Invoice number</strong> com o nome técnico <code>invoice_id</code> (captura de ecrã com a interface em inglês).</p></figcaption></figure>

Leia o nome técnico do campo antes de alterar uma opção. Dois campos podem ter o mesmo rótulo, por exemplo dois campos chamados **Delivery date**, e só o nome técnico os distingue.

## As secções do painel Properties

O painel agrupa as suas opções em secções expansíveis. Só são apresentadas as secções que se aplicam ao elemento selecionado — um elemento de texto, por exemplo, não tem a secção **Behaviour**. Selecione o título de uma secção para a abrir ou fechar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Painel Properties do campo Invoice number com a secção Display aberta, a mostrar Label, Field Name, Display Label On Left, Element Width in Percentage com as predefinições 25 a 100 e Is Textarea, e a secção Behaviour aberta, a mostrar Readonly, Hidden e Tab index"><figcaption><p><strong>Display</strong> e <strong>Behaviour</strong> do campo selecionado (interface em inglês).</p></figcaption></figure>

| Secção | Opções | O que altera |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | O texto apresentado para o campo, o nome com que a aplicação o guarda, a posição do rótulo, a largura dentro da sua linha e se o campo de entrada aceita várias linhas. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Se o campo pode ser editado, se está oculto neste layout e a sua posição quando alguém percorre o formulário com a tecla Tab. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Que modelo de IA e que lista de valores o campo pode usar, o número máximo de carateres e as palavras que o campo não pode aceitar. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Inicia um fluxo de trabalho ou um script assim que o valor do campo muda. Configure primeiro o fluxo de trabalho ou o script. |

**Element Width in Percentage** aceita um número; as predefinições **25**, **33**, **50**, **66**, **75** e **100** ao lado definem-no com um clique. Um campo a **50** ocupa metade da sua linha; dois campos a **50** cabem lado a lado.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Painel Properties deslocado para as secções Behaviour, Values & lists e Automation: Readonly, Hidden e Tab index, depois Select AI modeltype, Select list of values, Field length e Banned keywords, e depois Run workflow on change e Run script on Change"><figcaption><p><strong>Values & lists</strong> e <strong>Automation</strong> do mesmo campo (interface em inglês).</p></figcaption></figure>

**Banned keywords** aceita uma lista separada por vírgulas, por exemplo `_, *`. **Field length** limita o número de carateres que o campo aceita.

### Opções que dependem do elemento

Algumas opções só aparecem para determinados elementos:

| Elemento | Opção | O que faz |
| --- | --- | --- |
| Campo com **Display Label On Left** ligado | **Label Width in Percentage** | Parte da linha ocupada pelo rótulo, de 3 a 100. |
| Campo de texto | **Enforce list of values** (depois de selecionar uma lista de valores) | Só são aceites valores da lista selecionada. |
| Check Box | **Field group**, **Field threshold** | Grupo e limiar a que a caixa de seleção pertence. |
| Button | **Select Button Type** | O que o botão faz. Os botões nos layouts de aprovação têm também **Select Button Appearance**. |
| Botão Save and go back to Dashboard | **Enforce validation** | Valida o documento antes de o botão o guardar. |
| Horizontal Separator | **Color**, **Size** | Cor e espessura (1 a 10) da linha. |
| Extracted Tables | **Column Header Prefix** | Texto colocado antes dos cabeçalhos das colunas. |
| Group | **Is Sticky Group**, **Is Hidden Group**, atalho do grupo | Um grupo fixo é marcado como área fixa do ecrã de validação. Um grupo oculto é omitido, ver abaixo. Com o atalho define uma combinação de teclas para o grupo; se já estiver em uso, o construtor indica-o e **Shift+K** mostra os atalhos existentes. |
| Group | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Que contornos do grupo são desenhados. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | O espaço acima e abaixo da linha. |
| Table Of Checkboxes, Extracted Table | Secção **Table** | Definições da tabela, linha ou coluna selecionada. |
| Button | **Translation Key** | Tradução do rótulo, ver [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Se um campo estiver marcado como oculto nas [Configurações de Campos](../fields/configuring-field-properties-1.md), os utilizadores não o veem mesmo que faça parte do layout; o painel **Properties** informa-o disso e oferece um botão **Make visible**.

## Ocultar um grupo

Um grupo inteiro, por exemplo **Invoice Details**, pode ser ocultado no ecrã de validação. Selecione o grupo na área de edição ou no separador **Structure** e ligue **Is Hidden Group** no painel **Properties**. Os grupos novos começam visíveis.

Um grupo oculto é apenas omitido do ecrã de validação. Os seus campos mantêm os valores e continuam a ser validados e exportados.

Para ocultar ou mostrar um grupo por documento, use a função de script [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Uma definição por script sobrepõe-se ao interruptor para esse documento: um script pode mostrar um grupo que o layout oculta, ou ocultar um grupo que o layout mostra.

## Guardar a alteração

Cada alteração aparece de imediato na área de edição e permanece por guardar até selecionar **Save** no cabeçalho do construtor. Consulte [Guardar e aplicar alterações](save-and-apply-changes.md) para as outras ações do cabeçalho, incluindo a geração de modelos e os modelos padrão.

A validação, o OCR, a correspondência e os valores obrigatórios não fazem parte deste painel. Configure-os nas Configurações de Campos do tipo de documento, descritas em [Configurar as propriedades dos campos](../fields/configuring-field-properties-1.md). Para uma visita a todo o ecrã, consulte [Navegar no Layout Builder](navigating-the-layout-manager.md).

Os nomes técnicos dos campos e os nomes das origens configuradas não são traduzidos automaticamente. Guarde apenas as alterações pretendidas e teste o ecrã de validação resultante com documentos representativos. Para os limiares de validação e de reconhecimento do tipo de documento, consulte [Definir validação e pontuação de correspondência](../fields/setting-validation-and-match-score.md).
